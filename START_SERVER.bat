@echo off
REM India Travel Platform - Server Startup Script
REM This script starts the Flask backend server

echo.
echo ========================================
echo  India Travel Platform - Backend Server
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

REM Check if we're in the correct directory
if not exist "app.py" (
    echo ERROR: app.py not found
    echo Please run this script from the hackathon directory
    pause
    exit /b 1
)

REM Check if requirements are installed
pip show flask >nul 2>&1
if errorlevel 1 (
    echo.
    echo Installing required packages...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install requirements
        pause
        exit /b 1
    )
)

REM Start the server
echo.
echo Starting India Travel Platform Backend Server...
echo.
echo ========================================
echo The API will be available at:
echo http://127.0.0.1:5000
echo ========================================
echo.
echo Press CTRL+C to stop the server
echo.

python app.py

pause
