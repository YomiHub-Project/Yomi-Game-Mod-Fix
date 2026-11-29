@echo off
:: Check if started as an admin
>nul 2>&1 "%SYSTEMROOT%\system32\cacls.exe" "%SYSTEMROOT%\system32\config\system"

:: If not, start as an admin
if %errorlevel% neq 0 (
    echo Starting as an admin
    goto UACPrompt
) else (
    goto :RunScript
)

:UACPrompt
:: Starting script with admin rules
echo Set UAC = CreateObject^("Shell.Application"^) > "%temp%\getadmin.vbs"
echo UAC.ShellExecute "cmd.exe", "/c ""%~0""", "", "runas", 1 >> "%temp%\getadmin.vbs"
"%temp%\getadmin.vbs"
del "%temp%\getadmin.vbs"
exit /B

:RunScript
REM Your path to 3dmigoto, f.e. C:\Users\UsioZero\GenshinMods\3dmigoto-GIMI-for-playing-mods\3dmigoto
cd /d "C:\Users\UsioZero\GenshinMods\3dmigoto-GIMI-for-playing-mods\3dmigoto

REM Start 3dmigoto exe
start "" "3DMigoto Loader.exe"

REM 3 sec timout
REM timeout /t 3 /nobreak >nul

REM Your Genshin folder, f.e. S:\Games\HoYoPlay\games\Genshin Impact game
cd /d "S:\Games\HoYoPlay\games\Genshin Impact game"

REM Start Genshin
start "" "GenshinImpact.exe"
