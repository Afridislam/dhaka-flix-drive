@echo off
title Dhaka Flix Drive - Install
set "DEST=%LOCALAPPDATA%\DhakaFlixDrive"
mkdir "%DEST%" 2>nul
copy /y "%~dp0app.py" "%DEST%\" >nul
copy /y "%~dp0logo.ico" "%DEST%\" >nul
copy /y "%~dp0logo.png" "%DEST%\" >nul
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Desktop')+'\Dhaka Flix Drive.lnk'); $s.TargetPath='pythonw'; $s.Arguments='\"%DEST%\app.py\"'; $s.IconLocation='%DEST%\logo.ico'; $s.Save()"
echo Installed! Desktop-e "Dhaka Flix Drive" shortcut toiri.
echo App khulche... prothome One-Click Setup, tarpor Mount Drive.
start "" pythonw "%DEST%\app.py"
pause
