# 🎬 Dhaka Flix Drive

**Made by Afrid Islam Rabbi** · https://github.com/Afridislam

A simple Windows app that mounts the Dhaka Flix local media server
(City Online BDIX) as a real drive in This PC. Browse folders,
double-click a movie, it streams from the local server — nothing
downloads to your PC.

## Get the ready-made EXE (no building)
Download this repo as ZIP (green **Code** button), extract, run
**get-exe.bat** once — **DhakaFlixDrive.exe** appears next to it.
No Python needed.

## How it works
1. Open **DhakaFlixDrive.exe**
2. First time only: click **Download & Install** — the app installs
   its two free requirements (WinFsp + rclone) automatically
3. Click **Run**
4. Press **Turn ON** — the **Z:** drive appears in This PC
5. Optional: tick **Run in background at PC startup**

That's it. No settings, no URLs to edit.

## Build the .exe yourself
```
build-exe.bat
```
(needs Python 3.10+; the app itself is pure standard library)

## Notes
- Works on the City Online line where the local server is reachable.
- The drive is read-only and safe.
