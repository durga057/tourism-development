# ============================================================
# India Travel Platform - Automatic Setup & Run Script
# Windows PowerShell Version
# ============================================================

Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║    India Travel Platform - Auto Setup & Run            ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Step 1: Check if Python is installed
Write-Host "[1/4] Checking Python installation..." -ForegroundColor Yellow
$pythonFound = $false
$pythonPath = ""

# Check various common paths
$pathsToCheck = @(
    "C:\Program Files\Python311\python.exe",
    "C:\Program Files\Python310\python.exe",
    "C:\Program Files (x86)\Python311\python.exe",
    "C:\Program Files (x86)\Python310\python.exe",
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python311\python.exe",
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python310\python.exe",
    "C:\Python311\python.exe",
    "C:\Python310\python.exe"
)

foreach ($path in $pathsToCheck) {
    if (Test-Path $path) {
        $pythonFound = $true
        $pythonPath = $path
        Write-Host "✓ Python found at: $path" -ForegroundColor Green
        & $pythonPath --version
        break
    }
}

if (-not $pythonFound) {
    Write-Host "✗ Python not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install Python from: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "Important: Check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter after installing Python"
    
    # Try again
    foreach ($path in $pathsToCheck) {
        if (Test-Path $path) {
            $pythonFound = $true
            $pythonPath = $path
            break
        }
    }
    
    if (-not $pythonFound) {
        Write-Host "Python still not found. Exiting..." -ForegroundColor Red
        exit 1
    }
}

# Step 2: Go to project directory
Write-Host ""
Write-Host "[2/4] Setting up project directory..." -ForegroundColor Yellow
$projectPath = "C:\Users\Surya\OneDrive\Documents\hackathon"
if (-not (Test-Path $projectPath)) {
    Write-Host "✗ Project directory not found: $projectPath" -ForegroundColor Red
    exit 1
}

cd $projectPath
Write-Host "✓ Working directory: $projectPath" -ForegroundColor Green

# Step 3: Install requirements
Write-Host ""
Write-Host "[3/4] Installing Python packages..." -ForegroundColor Yellow
& $pythonPath -m pip install --upgrade pip -q
if ($LASTEXITCODE -eq 0) {
    Write-Host "✓ pip upgraded" -ForegroundColor Green
} else {
    Write-Host "⚠ pip upgrade had issues but continuing..." -ForegroundColor Yellow
}

& $pythonPath -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ Failed to install requirements" -ForegroundColor Red
    exit 1
}
Write-Host "✓ All packages installed successfully" -ForegroundColor Green

# Step 4: Start Flask server
Write-Host ""
Write-Host "[4/4] Starting Flask server..." -ForegroundColor Yellow
Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║    Server is starting...                               ║" -ForegroundColor Cyan
Write-Host "║    Open browser: http://127.0.0.1:5000               ║" -ForegroundColor Cyan
Write-Host "║    Press CTRL+C to stop                               ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Start Flask app
& $pythonPath app.py
