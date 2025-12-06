# ============================================================
# SANCHARI TRAVEL PLATFORM - SETUP & EXECUTION (PowerShell)
# ============================================================

Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║   SANCHARI TRAVEL PLATFORM - SETUP & EXECUTION         ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Check current directory
if (-not (Test-Path "app.py")) {
    Write-Host "❌ ERROR: app.py not found!" -ForegroundColor Red
    Write-Host "Please run this script from the hackathon folder" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✓ Project folder verified" -ForegroundColor Green
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..."

try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Python found: $pythonVersion" -ForegroundColor Green
}
catch {
    Write-Host "❌ PYTHON NOT FOUND!" -ForegroundColor Red
    Write-Host ""
    Write-Host "SOLUTIONS:" -ForegroundColor Yellow
    Write-Host "1. Install Python 3.8+ from https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "   ⚠️  IMPORTANT: Check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "2. After installing, restart this script" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "3. OR use full path to Python:" -ForegroundColor Yellow
    Write-Host "   C:\Path\To\Python\python.exe -m pip install -r requirements.txt" -ForegroundColor Yellow
    Write-Host "   C:\Path\To\Python\python.exe app.py" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Check if pip is available
Write-Host "Checking pip..."
try {
    $pipVersion = pip --version 2>&1
    Write-Host "✓ pip available" -ForegroundColor Green
}
catch {
    Write-Host "Installing pip..."
    python -m ensurepip --upgrade
}

Write-Host ""

# Check if requirements.txt exists
if (-not (Test-Path "requirements.txt")) {
    Write-Host "❌ ERROR: requirements.txt not found!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✓ requirements.txt found" -ForegroundColor Green
Write-Host ""

# Install dependencies
Write-Host "Installing Python packages..." -ForegroundColor Yellow
Write-Host "(This may take 1-2 minutes)" -ForegroundColor Yellow
Write-Host ""

pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
    Write-Host "Try running manually:" -ForegroundColor Yellow
    Write-Host "  pip install Flask==2.3.0" -ForegroundColor Yellow
    Write-Host "  pip install Flask-CORS==4.0.0" -ForegroundColor Yellow
    Write-Host "  pip install PyJWT==2.8.0" -ForegroundColor Yellow
    Write-Host "  pip install Werkzeug==2.3.0" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "✓ All packages installed successfully!" -ForegroundColor Green
Write-Host ""

# Start the Flask server
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "Starting Flask Server..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Opening http://127.0.0.1:5000 in your browser..." -ForegroundColor Green
Write-Host ""
Write-Host "Server will start in 2 seconds..." -ForegroundColor Yellow
Write-Host ""

Start-Sleep -Seconds 2

# Open browser
Start-Process "http://127.0.0.1:5000"

Write-Host ""
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "Running Flask app..." -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""
Write-Host "Server is running on: http://127.0.0.1:5000" -ForegroundColor Green
Write-Host ""
Write-Host "⚠️  IMPORTANT: Keep this window open while testing" -ForegroundColor Yellow
Write-Host "Press CTRL+C to stop the server when done" -ForegroundColor Yellow
Write-Host ""

# Run Flask app
python app.py

Write-Host ""
Write-Host "Server stopped." -ForegroundColor Yellow
Read-Host "Press Enter to exit"
