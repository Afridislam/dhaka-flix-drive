@echo off
title Dhaka Flix Drive - Get EXE
echo Building DhakaFlixDrive.exe from parts...
copy /b exe-parts\part-01+exe-parts\part-02+exe-parts\part-03+exe-parts\part-04+exe-parts\part-05+exe-parts\part-06+exe-parts\part-07+exe-parts\part-08+exe-parts\part-09+exe-parts\part-10+exe-parts\part-11+exe-parts\part-12+exe-parts\part-13+exe-parts\part-14+exe-parts\part-15+exe-parts\part-16 exe.b64 >nul
certutil -decode exe.b64 DhakaFlixDrive.exe >nul
del exe.b64
echo Done! DhakaFlixDrive.exe is ready. Double-click it to run.
pause
