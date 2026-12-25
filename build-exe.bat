@echo off
title Build Dhaka Flix Drive.exe
pip install pyinstaller
pyinstaller --onefile --noconsole --icon logo.ico --add-data "logo.ico;." --name "DhakaFlixDrive" app.py
echo.
echo Done: dist\DhakaFlixDrive.exe
pause
