@echo off
REM ============================================================
REM India Travel Platform - Automatic Setup & Run Script
REM Windows Batch Version
REM ============================================================

setlocal enabledelayedexpansion
title India Travel Platform - Setup & Run

echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║    India Travel Platform - Auto Setup ^& Run            ║
echo ╚════════════════════════════════════════════════════════╝
echo.

REM Step 1: Check if Python is installed
echo [1/4] Checking Python installation...

REM Try Python from PATH first
where python >nul 2>&1
if !errorlevel! equ 0 (
    for /f "tokens=*" %%i in ('where python') do set PYTHON_PATH=%%i
    echo ✓ Python found in PATH
    !PYTHON_PATH! --version
    goto :python_found
)

REM Check common installation paths
setlocal enabledelayedexpansion
set "pythonPaths=C:\Program Files\Python311\python.exe" ^
 "C:\Program Files\Python310\python.exe" ^
 "C:\Program Files (x86)\Python311\python.exe" ^
 "C:\Program Files (x86)\Python310\python.exe" ^
 "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python311\python.exe" ^
 "C:\Users\%USERNAME%\AppData\Local\Programs\Python\Python310\python.exe" ^
 "C:\Python311\python.exe" ^
 "C:\Python310\python.exe"

for %%P in (!pythonPaths!) do (
    if exist "%%P" (
        set PYTHON_PATH=%%P
        echo ✓ Python found at: %%P
        "%%P" --version
        goto :python_found
    )
)

echo ✗ Python not found!
echo.
echo Please install Python from: https://www.python.org/downloads/
echo Important: Check 'Add Python to PATH' during installation
echo.
pause
exit /b 1

:python_found
echo.

REM Step 2: Go to project directory
echo [2/4] Setting up project directory...
cd /d "C:\Users\Surya\OneDrive\Documents\hackathon"
if !errorlevel! neq 0 (
    echo ✗ Project directory not found
    exit /b 1
)
echo ✓ Working directory: C:\Users\Surya\OneDrive\Documents\hackathon
echo.

REM Step 3: Install requirements
echo [3/4] Installing Python packages...
!PYTHON_PATH! -m pip install --upgrade pip -q
!PYTHON_PATH! -m pip install -r requirements.txt
if !errorlevel! neq 0 (
    echo ✗ Failed to install requirements
    exit /b 1
)
echo ✓ All packages installed successfully
echo.

REM Step 4: Start Flask server
echo [4/4] Starting Flask server...
echo.
echo ╔════════════════════════════════════════════════════════╗
echo ║    Server is starting...                               ║
echo ║    Open browser: http://127.0.0.1:5000               ║
echo ║    Press CTRL+C to stop                               ║
echo ╚════════════════════════════════════════════════════════╝
echo.

!PYTHON_PATH! app.py
pause
