@echo off
REM ============================================================
REM SANCHARI TRAVEL PLATFORM - AUTOMATED SETUP & EXECUTION
REM ============================================================

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║   SANCHARI TRAVEL PLATFORM - SETUP & EXECUTION         ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Check current directory
if not exist "app.py" (
    echo ❌ ERROR: app.py not found in current directory!
    echo Please run this script from the hackathon folder
    echo.
    pause
    exit /b 1
)

echo ✓ Project folder verified
echo.

REM Check if Python is installed
echo Checking Python installation...
python --version >nul 2>&1

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ❌ PYTHON NOT FOUND IN PATH
    echo.
    echo SOLUTIONS:
    echo 1. Install Python 3.8+ from https://www.python.org/downloads/
    echo    ⚠️  IMPORTANT: Check "Add Python to PATH" during installation
    echo.
    echo 2. After installing, restart this script
    echo.
    echo 3. OR use full path to Python:
    echo    C:\Path\To\Python\python.exe -m pip install -r requirements.txt
    echo    C:\Path\To\Python\python.exe app.py
    echo.
    pause
    exit /b 1
)

echo ✓ Python found!
python --version
echo.

REM Check if pip is available
echo Checking pip...
pip --version >nul 2>&1

if %ERRORLEVEL% NEQ 0 (
    echo ❌ pip not found. Installing pip...
    python -m ensurepip --upgrade
    if %ERRORLEVEL% NEQ 0 (
        echo ❌ Failed to setup pip
        pause
        exit /b 1
    )
)

echo ✓ pip available
echo.

REM Check if requirements.txt exists
if not exist "requirements.txt" (
    echo ❌ ERROR: requirements.txt not found!
    pause
    exit /b 1
)

echo ✓ requirements.txt found
echo.

REM Install dependencies
echo Installing Python packages...
echo (This may take 1-2 minutes)
echo.

pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ❌ Failed to install dependencies
    echo Try running manually:
    echo   pip install Flask==2.3.0
    echo   pip install Flask-CORS==4.0.0
    echo   pip install PyJWT==2.8.0
    echo   pip install Werkzeug==2.3.0
    echo.
    pause
    exit /b 1
)

echo.
echo ✓ All packages installed successfully!
echo.

REM Start the Flask server
echo ════════════════════════════════════════════════════════
echo Starting Flask Server...
echo ════════════════════════════════════════════════════════
echo.
echo Opening http://127.0.0.1:5000 in your browser...
echo.
echo Server will start in 2 seconds...
echo.
timeout /t 2 /nobreak

REM Open browser
start http://127.0.0.1:5000

echo.
echo ════════════════════════════════════════════════════════
echo Running Flask app...
echo ════════════════════════════════════════════════════════
echo.
echo Server is running on: http://127.0.0.1:5000
echo.
echo ⚠️  IMPORTANT: Keep this window open while testing
echo Press CTRL+C to stop the server when done
echo.

REM Run Flask app
python app.py

echo.
echo Server stopped.
pause
