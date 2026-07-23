@echo off
setlocal
cd /d "%~dp0"

echo Running Accelerated Funnel Report...
py "Accelerated Funnel Report.py"
if errorlevel 1 (
    echo Failed to run Accelerated Funnel Report.
    pause
    exit /b %errorlevel%
)

echo.
echo Running CE Funnel Report...
py "CE Funnel Report.py"
if errorlevel 1 (
    echo Failed to run CE Funnel Report.
    pause
    exit /b %errorlevel%
)

echo.
echo Running Graduate Funnel Report...
py "Graduate Funnel Report.py"
if errorlevel 1 (
    echo Failed to run Graduate Funnel Report.
    pause
    exit /b %errorlevel%
)

echo.
echo All scripts completed successfully.
pause
