import os
import sys
from traynslookup.app import TrayNSLookupApp

def main():
    # Use Qt's D-Bus tray when the GNOME launcher runs the windows on XWayland.
    desktops = os.environ.get("XDG_CURRENT_DESKTOP", "").lower().split(":")
    if (sys.platform.startswith("linux") and "gnome" in desktops
            and os.environ.get("QT_QPA_PLATFORM") == "xcb"):
        os.environ.setdefault("QT_QPA_PLATFORMTHEME", "gtk3")

    app = TrayNSLookupApp(sys.argv)
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
