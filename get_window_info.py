# pip install pyobjc
from AppKit import NSWorkspace
from Quartz import (
    CGWindowListCopyWindowInfo,
    kCGWindowListOptionOnScreenOnly,
    kCGWindowListExcludeDesktopElements,
    kCGNullWindowID
)
import time
import subprocess
time.sleep(3)

# Get the active application
workspace = NSWorkspace.sharedWorkspace()
active_app = workspace.activeApplication()
active_app_name = active_app['NSApplicationName']


# Get the frontmost window from that application
windows = CGWindowListCopyWindowInfo(
    kCGWindowListOptionOnScreenOnly | kCGWindowListExcludeDesktopElements,
    kCGNullWindowID
)

for window in windows:
    owner = window.get('kCGWindowOwnerName', '')
    if owner == active_app_name:
        name = window.get('kCGWindowName', '')
        layer = window.get('kCGWindowLayer', 0)
        # Layer 0 is typically the active window
        if layer == 0 and name:
            print(f"{owner}: {name}")
            if owner == "Google Chrome":
                script = 'tell application "Google Chrome" to get URL of active tab of front window'
                out = subprocess.check_output(["osascript", "-e", script]).decode().strip()
                print(f"URL: {out}")
                script = 'tell application "Google Chrome" to get title of active tab of front window'
                out = subprocess.check_output(["osascript", "-e", script]).decode().strip()
                print(f"Title: {out}")
            break


