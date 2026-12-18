/* Canvas Bridge content script.
   Remembers what was under the mouse at the last right-click, so "Send to
   Photoshop" also works on images that aren't plain <img> tags (CSS
   backgrounds, images under an overlay, as on some gallery sites). */

(() => {
  if (window.__canvasBridgeContent) return;
  window.__canvasBridgeContent = true;

  let last = null;

  function bgUrl(el) {
    try {
      const bg = getComputedStyle(el).backgroundImage;
      const m = bg && bg.match(/url\(["']?(.*?)["']?\)/);
      return m ? m[1] : null;
    } catch (e) { return null; }
  }

  function findImageAt(x, y, target) {
    const stack = (document.elementsFromPoint ? document.elementsFromPoint(x, y) : [target]) || [target];
    for (const el of stack) {
      if (el.tagName === "IMG" && (el.currentSrc || el.src)) {
        return { url: el.currentSrc || el.src, w: el.naturalWidth, h: el.naturalHeight };
      }
      if (el.tagName === "VIDEO" && el.poster) return { url: el.poster };
      if (el.tagName === "CANVAS") {
        try { return { url: el.toDataURL("image/png") }; } catch (e) { /* tainted */ }
      }
      const u = bgUrl(el);
      if (u && !u.startsWith("linear-gradient")) return { url: u };
    }
    return null;
  }

  document.addEventListener("contextmenu", (e) => {
    try { last = findImageAt(e.clientX, e.clientY, e.target); } catch (err) { last = null; }
  }, true);

  chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
    if (msg && msg.type === "cb-last-image") {
      sendResponse(last);
    }
  });
})();
