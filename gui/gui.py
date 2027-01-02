import os
import sys

# Windows (Edge Chromium / WebView2)
if sys.platform == "win32":
    os.environ["WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS"] = "--disable-gpu"

# Linux (WebKitGTK)
elif sys.platform.startswith("linux"):
    os.environ["WEBKIT_DISABLE_COMPOSITING_MODE"] = "1"
    # Optional fallback if WebKit still uses hardware rendering:
    # os.environ["WEBKIT_DISABLE_DMABUF_RENDERER"] = "1"

# If using the Qt backend (PyQt / PySide) on any OS
os.environ["QTWEBENGINE_CHROMIUM_FLAGS"] = "--disable-gpu"

import webview


def close_game():
    window.destroy()  # pyright: ignore[reportOptionalMemberAccess]


window = webview.create_window("Protocol Hail Mary", "menu.html", fullscreen=True)


assert window is not None
window.expose(close_game)


webview.start()
