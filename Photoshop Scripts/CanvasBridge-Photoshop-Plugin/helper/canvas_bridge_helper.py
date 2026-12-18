#!/usr/bin/env python3
"""
Canvas Bridge helper
Passes images between the Canvas Bridge Chrome extension and the Canvas Bridge
Photoshop panel. Runs on this Mac only (listens on 127.0.0.1), standard
library only, no internet access.

Endpoints (every request must carry the header  X-Canvas-Bridge: 1  so that
ordinary web pages cannot talk to it):

  GET  /status                -> JSON: helper version, panel connected?
  GET  /panel/events?wait=25  -> (panel) long-poll; JSON event or 204
  POST /panel/canvas?req=ID   -> (panel) PNG bytes of the current canvas
  POST /panel/error?req=ID    -> (panel) text: why an export failed
  GET  /panel/image/ID        -> (panel) bytes of an image sent from Chrome
  GET  /canvas?wait=30        -> (Chrome) asks the panel for a fresh canvas,
                                 returns the PNG when it arrives
  POST /image                 -> (Chrome) image bytes to place in Photoshop;
                                 headers X-Source-Url, X-Page-Title (url-encoded)
"""

import json
import os
import sys
import threading
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, unquote

VERSION = "1.0.0"
PORT = int(os.environ.get("CANVAS_BRIDGE_PORT", "47652"))
MAX_UPLOAD = 120 * 1024 * 1024          # 120 MB per image
IMAGE_TTL = 15 * 60                      # forget unplaced images after 15 min
PANEL_ALIVE_SECS = 40                    # panel counts as connected if it polled this recently

ALLOWED_HOSTS = {f"localhost:{PORT}", f"127.0.0.1:{PORT}", f"[::1]:{PORT}"}

lock = threading.Condition()
events = []            # queued events for the panel
images = {}            # id -> {"bytes", "type", "name", "t"}
canvas_requests = {}   # req id -> {"done": bool, "bytes": b, "error": str}
last_panel_poll = 0.0


def log(*a):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


def ext_for(ctype):
    c = (ctype or "").lower()
    if "png" in c:
        return "png"
    if "jpeg" in c or "jpg" in c:
        return "jpg"
    if "webp" in c:
        return "webp"
    if "gif" in c:
        return "gif"
    if "tiff" in c:
        return "tif"
    if "avif" in c:
        return "avif"
    return "png"


def sniff_type(b):
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    if b[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        return "image/webp"
    if b[:6] in (b"GIF87a", b"GIF89a"):
        return "image/gif"
    if b[4:12] in (b"ftypavif", b"ftypavis"):
        return "image/avif"
    return None


def prune():
    now = time.time()
    for k in [k for k, v in images.items() if now - v["t"] > IMAGE_TTL]:
        images.pop(k, None)
    for k in [k for k, v in canvas_requests.items() if now - v.get("t", now) > 120]:
        canvas_requests.pop(k, None)


class Handler(BaseHTTPRequestHandler):
    server_version = "CanvasBridge/" + VERSION
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        pass  # keep the log quiet; we log meaningful events ourselves

    # ---------------------------------------------------------- helpers --
    def reply(self, code, body=b"", ctype="application/json", extra=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body).encode()
        elif isinstance(body, str):
            body = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if body and self.command != "HEAD":
            self.wfile.write(body)

    def guard(self):
        host = (self.headers.get("Host") or "").lower()
        if host not in ALLOWED_HOSTS:
            self.reply(403, {"error": "bad host"})
            return False
        if self.headers.get("X-Canvas-Bridge") != "1":
            self.reply(403, {"error": "missing X-Canvas-Bridge header"})
            return False
        return True

    def read_body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n <= 0 or n > MAX_UPLOAD:
            return None
        chunks, left = [], n
        while left > 0:
            c = self.rfile.read(min(left, 1 << 20))
            if not c:
                break
            chunks.append(c)
            left -= len(c)
        return b"".join(chunks)

    # ----------------------------------------------------------- routes --
    def do_OPTIONS(self):
        # No CORS: web pages are not meant to reach this helper.
        self.reply(403, {"error": "no"})

    def do_GET(self):
        if not self.guard():
            return
        u = urlparse(self.path)
        q = parse_qs(u.query)
        if u.path == "/status":
            return self.reply(200, {
                "ok": True, "version": VERSION,
                "panelConnected": (time.time() - last_panel_poll) < PANEL_ALIVE_SECS,
            })
        if u.path == "/panel/events":
            return self.panel_events(float((q.get("wait") or ["25"])[0]))
        if u.path.startswith("/panel/image/"):
            iid = u.path.rsplit("/", 1)[-1]
            with lock:
                img = images.pop(iid, None)
            if not img:
                return self.reply(404, {"error": "unknown image"})
            return self.reply(200, img["bytes"], img["type"])
        if u.path == "/canvas":
            return self.get_canvas(float((q.get("wait") or ["30"])[0]))
        self.reply(404, {"error": "not found"})

    def do_POST(self):
        if not self.guard():
            return
        u = urlparse(self.path)
        q = parse_qs(u.query)
        if u.path == "/image":
            return self.post_image()
        if u.path in ("/panel/canvas", "/panel/error"):
            rid = (q.get("req") or [""])[0]
            body = self.read_body() or b""
            with lock:
                r = canvas_requests.get(rid)
                if r is None:
                    return self.reply(404, {"error": "unknown request"})
                if u.path == "/panel/canvas":
                    r["bytes"] = body
                else:
                    r["error"] = body.decode("utf-8", "replace")[:500] or "Export failed"
                r["done"] = True
                lock.notify_all()
            return self.reply(200, {"ok": True})
        self.reply(404, {"error": "not found"})

    # ------------------------------------------------------------ logic --
    def panel_events(self, wait):
        global last_panel_poll
        wait = max(0.0, min(wait, 30.0))
        deadline = time.time() + wait
        with lock:
            last_panel_poll = time.time()
            while not events:
                left = deadline - time.time()
                if left <= 0:
                    break
                lock.wait(left)
                last_panel_poll = time.time()
            ev = events.pop(0) if events else None
            prune()
        if ev is None:
            return self.reply(204)
        return self.reply(200, ev)

    def get_canvas(self, wait):
        wait = max(1.0, min(wait, 90.0))
        if time.time() - last_panel_poll > PANEL_ALIVE_SECS:
            return self.reply(503, {"error": "Photoshop panel not connected. Open Window > Plugins > Canvas Bridge in Photoshop Beta."})
        rid = uuid.uuid4().hex[:12]
        with lock:
            canvas_requests[rid] = {"done": False, "t": time.time()}
            events.append({"type": "export", "req": rid})
            lock.notify_all()
            deadline = time.time() + wait
            while not canvas_requests[rid]["done"]:
                left = deadline - time.time()
                if left <= 0:
                    break
                lock.wait(left)
            r = canvas_requests.pop(rid, {})
        if not r.get("done"):
            return self.reply(504, {"error": "Photoshop did not answer in time. Is a modal dialog open?"})
        if r.get("error"):
            return self.reply(500, {"error": r["error"]})
        log(f"canvas sent to Chrome ({len(r.get('bytes', b''))} bytes)")
        return self.reply(200, r.get("bytes", b""), "image/png")

    def post_image(self):
        body = self.read_body()
        if not body:
            return self.reply(400, {"error": "empty or too large"})
        ctype = sniff_type(body) or (self.headers.get("Content-Type") or "")
        if not ctype.startswith("image/"):
            return self.reply(415, {"error": "not an image"})
        src = unquote(self.headers.get("X-Source-Url") or "")
        title = unquote(self.headers.get("X-Page-Title") or "")
        host = urlparse(src).hostname or ""
        base = (title or host or "Chrome image").strip()[:60]
        name = f"{base}"
        iid = uuid.uuid4().hex[:12]
        with lock:
            images[iid] = {"bytes": body, "type": ctype, "t": time.time(), "name": name}
            events.append({"type": "image", "id": iid, "name": name,
                           "ext": ext_for(ctype), "source": src[:500]})
            lock.notify_all()
            connected = (time.time() - last_panel_poll) < PANEL_ALIVE_SECS
        log(f"image queued from {host or 'page'} ({len(body)} bytes, {ctype})")
        return self.reply(200, {"ok": True, "panelConnected": connected})


class V6Server(ThreadingHTTPServer):
    import socket as _s
    address_family = _s.AF_INET6


def main():
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    srv.daemon_threads = True
    # "localhost" can resolve to ::1 first on macOS, so listen there too.
    try:
        srv6 = V6Server(("::1", PORT), Handler)
        srv6.daemon_threads = True
        threading.Thread(target=srv6.serve_forever, daemon=True).start()
    except OSError as e:
        log(f"IPv6 loopback not available ({e}); IPv4 only")
    log(f"Canvas Bridge helper {VERSION} listening on http://localhost:{PORT}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    sys.exit(main())
