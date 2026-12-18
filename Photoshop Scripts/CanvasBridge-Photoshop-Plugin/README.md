# Canvas Bridge 1.0

Moves images between Chrome and Photoshop (Beta) on this Mac.

- **Chrome to Photoshop:** right-click any image in Chrome and choose **Send image to Photoshop**. It's placed as a new layer in the active document, fitted inside the canvas (or at actual pixels, set in the panel). Cmd+Z removes it.
- **Photoshop to Chrome:** click in a page's prompt box (ChatGPT, Midjourney…) and press **Option+Shift+P**, or right-click and choose **Attach Photoshop canvas here**. A flattened copy of the current canvas is attached. If a site won't take it, it goes on the clipboard so you can press Cmd+V.

## Parts

| Folder | What it is |
|---|---|
| `helper/` | A small Python program that passes images between the two. Listens on `http://localhost:47652` only, needs the header `X-Canvas-Bridge: 1` so web pages can't use it. Installed to `~/.canvas-bridge/`, started at login by `~/Library/LaunchAgents/com.simonmorse.canvasbridge.plist`. Log: `~/Library/Logs/canvas-bridge.log`. |
| `photoshop-plugin/` | The UXP panel (Plugins > Canvas Bridge). Packaged as `CCX Installers/CanvasBridge.ccx`. Keep it open (it can sit collapsed in a dock). |
| `chrome-extension/` | The Chrome extension, loaded unpacked. |

## Install

1. In Terminal: `bash "<this folder>/install.sh"` (sets up the helper and installs the panel).
2. Photoshop Beta: Plugins > Canvas Bridge. The dot turns green when it reaches the helper.
3. Chrome: open `chrome://extensions`, turn on **Developer mode**, click **Load unpacked**, choose `<this folder>/chrome-extension`. Reload any tabs that were already open.
4. Shortcut can be changed at `chrome://extensions/shortcuts`.

## Notes

- The panel uses network permission `"domains": "all"` because Adobe's localhost-only entries are reported not to work in manifest v5. The panel only ever talks to `localhost:47652`.
- Unplaced images are dropped after 15 minutes.
- Uninstall the helper: `launchctl bootout gui/$(id -u) ~/Library/LaunchAgents/com.simonmorse.canvasbridge.plist`, then delete the plist and `~/.canvas-bridge`.
