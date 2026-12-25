# 🎬 Dhaka Flix Drive

**Made by Afrid Islam Rabbi** · GitHub: https://github.com/Afridislam

Mount your ISP's local media server (BDIX/FTP-style HTTP server) as a real
Windows drive letter. Browse folders in This PC, double-click a movie and it
streams from the local server — nothing downloads to your PC.

## Features
- One-click setup (installs WinFsp + rclone via winget)
- Mount / unmount as any drive letter (default Z:)
- Optional auto-start with Windows, running in the background
- Read-only, safe: your files and the server are never modified
- Pure Python standard library — no pip packages

## Install
1. Install Python 3.10+ (python.org, tick "Add to PATH")
2. Run `install.bat` → desktop shortcut is created and the app opens
3. Click **One-Click Setup** once, then **Mount Drive**
4. Open This PC → **Dhaka Flix (Z:)**

## Notes
- Works only on the ISP line where the local server is reachable.
- Default server: `http://172.16.50.14/DHAKA-FLIX-14/` (City Online BDIX).
  Change the URL in the app for your own ISP server.
- Optional `.exe` build: run `build-exe.bat`.
