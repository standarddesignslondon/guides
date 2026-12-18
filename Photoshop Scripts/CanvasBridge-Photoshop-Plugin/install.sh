#!/bin/bash
# Canvas Bridge installer: sets up the helper (starts at login) and installs
# the Photoshop panel. The Chrome extension is loaded by hand (see README.md).
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PORT=47652
DEST="$HOME/.canvas-bridge"
PLIST="$HOME/Library/LaunchAgents/com.simonmorse.canvasbridge.plist"
LOG="$HOME/Library/Logs/canvas-bridge.log"
CCX="$HERE/../CCX Installers/CanvasBridge.ccx"

echo "== Canvas Bridge install =="

# 1. Python check (macOS ships python3 with the Command Line Tools)
if ! /usr/bin/python3 -c 'import http.server' >/dev/null 2>&1; then
  echo "python3 isn't available. Run:  xcode-select --install   then run this script again."
  exit 1
fi

# 2. Helper + LaunchAgent
mkdir -p "$DEST" "$HOME/Library/LaunchAgents" "$HOME/Library/Logs"
cp "$HERE/helper/canvas_bridge_helper.py" "$DEST/"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.simonmorse.canvasbridge</string>
  <key>ProgramArguments</key>
  <array>
    <string>/usr/bin/python3</string>
    <string>-I</string>
    <string>$DEST/canvas_bridge_helper.py</string>
  </array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict>
</plist>
EOF
launchctl bootout "gui/$(id -u)" "$PLIST" >/dev/null 2>&1
launchctl bootstrap "gui/$(id -u)" "$PLIST"
sleep 1.5
if curl -s -H 'X-Canvas-Bridge: 1' "http://localhost:$PORT/status" | grep -q '"ok": true'; then
  echo "Helper: running on http://localhost:$PORT (starts at login)"
else
  echo "Helper: NOT answering. Last log lines:"; tail -n 20 "$LOG" 2>/dev/null
fi

# 3. Photoshop panel
UPIA=""
for p in \
  "/Library/Application Support/Adobe/Adobe Desktop Common/RemoteComponents/UPI/UnifiedPluginInstallerAgent/UnifiedPluginInstallerAgent.app/Contents/MacOS/UnifiedPluginInstallerAgent" \
  "/Library/Application Support/Adobe/Adobe Desktop Common/RemoteComponents/UPI/UnifiedPluginInstallerAgent.app/Contents/MacOS/UnifiedPluginInstallerAgent"; do
  [ -x "$p" ] && UPIA="$p" && break
done
if [ -n "$UPIA" ] && [ -f "$CCX" ]; then
  echo "Installing the Photoshop panel…"
  "$UPIA" --install "$(cd "$(dirname "$CCX")" && pwd)/$(basename "$CCX")"
else
  echo "Couldn't find Adobe's plugin installer or CanvasBridge.ccx; install the panel by hand."
fi

echo
echo "Next: in Photoshop Beta, open Plugins > Canvas Bridge (restart Beta if it isn't listed)."
echo "Then load the Chrome extension from: $HERE/chrome-extension (see README.md)."
