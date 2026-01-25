# AI Consistency Auditor - Startup Script
# This script helps you start both the backend and frontend services

param(
    [ValidateSet('1','2','3','4','5')]
    [string]$Choice,
    [switch]$NoPause
)

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  AI Consistency Auditor Startup" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "" 

# Prefer Python 3.12 on Windows (better wheel support than bleeding-edge versions)
$PreferredPython = "C:\Python312\python.exe"
if (-not (Test-Path $PreferredPython)) {
    $PreferredPython = "python"
}

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = & $PreferredPython --version 2>&1
    Write-Host "✓ Python found: $pythonVersion ($PreferredPython)" -ForegroundColor Green
} catch {
    Write-Host "✗ Python not found. Please install Python 3.11+ from https://www.python.org/" -ForegroundColor Red
    Write-Host "  After installation, restart this script." -ForegroundColor Red
    exit 1
}

# Check if Node.js is installed
Write-Host "Checking Node.js installation..." -ForegroundColor Yellow
try {
    $nodeVersion = node --version 2>&1
    Write-Host "✓ Node.js found: $nodeVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ Node.js not found. Please install Node.js 18+ from https://nodejs.org/" -ForegroundColor Red
    Write-Host "  After installation, restart this script." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "  Setup Options" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Install dependencies only"
Write-Host "2. Start backend only"
Write-Host "3. Start frontend only"
Write-Host "4. Start both (recommended)"
Write-Host "5. Full setup (install + start both)"
Write-Host ""

if (-not $Choice) {
    $Choice = Read-Host "Enter your choice (1-5)"
}

$choice = $Choice

switch ($choice) {
    "1" {
        Write-Host ""
        Write-Host "Installing dependencies..." -ForegroundColor Yellow
        
        # Backend setup
        Write-Host "Setting up backend..." -ForegroundColor Cyan
        Set-Location (Join-Path $PSScriptRoot "backend")
        
        if (-not (Test-Path "venv")) {
            Write-Host "Creating virtual environment..." -ForegroundColor Yellow
            & $PreferredPython -m venv venv
        }
        
        Write-Host "Installing Python packages..." -ForegroundColor Yellow
        .\venv\Scripts\python.exe -m pip install --upgrade pip
        .\venv\Scripts\pip.exe install -r requirements.txt
        
        Set-Location $PSScriptRoot
        
        # Frontend setup
        Write-Host "Setting up frontend..." -ForegroundColor Cyan
        Set-Location (Join-Path $PSScriptRoot "frontend")
        Write-Host "Installing npm packages..." -ForegroundColor Yellow
        npm install
        
        Set-Location $PSScriptRoot
        
        Write-Host ""
        Write-Host "✓ Dependencies installed successfully!" -ForegroundColor Green
        Write-Host "Run this script again and choose option 4 to start the application." -ForegroundColor Yellow
    }
    
    "2" {
        Write-Host ""
        Write-Host "Starting backend..." -ForegroundColor Cyan
        Set-Location (Join-Path $PSScriptRoot "backend")
        
        if (-not (Test-Path "venv\Scripts\python.exe")) {
            Write-Host "Virtual environment not found. Run option 1 first to install dependencies." -ForegroundColor Red
            exit 1
        }
        
        Write-Host "Backend will be available at: http://localhost:8000" -ForegroundColor Green
        Write-Host "API Documentation: http://localhost:8000/docs" -ForegroundColor Green
        Write-Host ""
        .\venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
    }
    
    "3" {
        Write-Host ""
        Write-Host "Starting frontend..." -ForegroundColor Cyan
        Set-Location (Join-Path $PSScriptRoot "frontend")
        
        if (-not (Test-Path "node_modules")) {
            Write-Host "Node modules not found. Run option 1 first to install dependencies." -ForegroundColor Red
            exit 1
        }
        
        Write-Host "Frontend will be available at: http://localhost:5173" -ForegroundColor Green
        Write-Host ""
        npm run dev
    }
    
    "4" {
        Write-Host ""
        Write-Host "Starting both backend and frontend..." -ForegroundColor Cyan
        Write-Host ""
        Write-Host "Backend will be at: http://localhost:8000" -ForegroundColor Green
        Write-Host "Frontend will be at: http://localhost:5173" -ForegroundColor Green
        Write-Host ""
        Write-Host "Opening backend in new window..." -ForegroundColor Yellow
        Start-Process powershell -WorkingDirectory (Join-Path $PSScriptRoot "backend") -ArgumentList "-NoExit", "-Command", ".\\venv\\Scripts\\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
        
        Start-Sleep -Seconds 2
        
        Write-Host "Opening frontend in new window..." -ForegroundColor Yellow
        Start-Process powershell -WorkingDirectory (Join-Path $PSScriptRoot "frontend") -ArgumentList "-NoExit", "-Command", "npm run dev"
        
        Write-Host ""
        Write-Host "✓ Both services starting in separate windows!" -ForegroundColor Green
        Write-Host "  - Backend: http://localhost:8000" -ForegroundColor Cyan
        Write-Host "  - Frontend: http://localhost:5173" -ForegroundColor Cyan
        Write-Host ""

        if (-not $NoPause) {
            Write-Host "Press any key to exit this window..."
            $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        }
    }
    
    "5" {
        Write-Host ""
        Write-Host "Full setup - Installing dependencies and starting services..." -ForegroundColor Yellow
        
        # Backend setup
        Write-Host ""
        Write-Host "Setting up backend..." -ForegroundColor Cyan
        Set-Location (Join-Path $PSScriptRoot "backend")
        
        if (-not (Test-Path "venv")) {
            Write-Host "Creating virtual environment..." -ForegroundColor Yellow
            & $PreferredPython -m venv venv
        }
        
        Write-Host "Installing Python packages..." -ForegroundColor Yellow
        .\venv\Scripts\python.exe -m pip install --upgrade pip
        .\venv\Scripts\pip.exe install -r requirements.txt
        
        Set-Location $PSScriptRoot
        
        # Frontend setup
        Write-Host ""
        Write-Host "Setting up frontend..." -ForegroundColor Cyan
        Set-Location (Join-Path $PSScriptRoot "frontend")
        Write-Host "Installing npm packages..." -ForegroundColor Yellow
        npm install
        
        Set-Location $PSScriptRoot
        
        Write-Host ""
        Write-Host "✓ Dependencies installed!" -ForegroundColor Green
        Write-Host ""
        Write-Host "Starting services..." -ForegroundColor Yellow
        Write-Host "Backend will be at: http://localhost:8000" -ForegroundColor Green
        Write-Host "Frontend will be at: http://localhost:5173" -ForegroundColor Green
        Write-Host ""
        
        Write-Host "Opening backend in new window..." -ForegroundColor Yellow
        Start-Process powershell -WorkingDirectory (Join-Path $PSScriptRoot "backend") -ArgumentList "-NoExit", "-Command", ".\\venv\\Scripts\\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
        
        Start-Sleep -Seconds 2
        
        Write-Host "Opening frontend in new window..." -ForegroundColor Yellow
        Start-Process powershell -WorkingDirectory (Join-Path $PSScriptRoot "frontend") -ArgumentList "-NoExit", "-Command", "npm run dev"
        
        Write-Host ""
        Write-Host "✓ Setup complete! Both services starting!" -ForegroundColor Green
        Write-Host "  - Backend: http://localhost:8000" -ForegroundColor Cyan
        Write-Host "  - Frontend: http://localhost:5173" -ForegroundColor Cyan
        Write-Host ""

        if (-not $NoPause) {
            Write-Host "Press any key to exit this window..."
            $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
        }
    }
    
    default {
        Write-Host "Invalid choice. Please run the script again and select 1-5." -ForegroundColor Red
        exit 1
    }
}
