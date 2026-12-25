@echo off
rem Optional: .exe banate chaile (PyInstaller lagbe)
pip install pyinstaller
pyinstaller --onefile --noconsole --icon logo.ico --name "DhakaFlixDrive" app.py
echo dist\DhakaFlixDrive.exe toiri.
pause
