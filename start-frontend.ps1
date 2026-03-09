# Start Frontend
Write-Host "Starting DocuMind AI Frontend..." -ForegroundColor Cyan

Set-Location frontend

# Install dependencies if node_modules doesn't exist
if (-not (Test-Path "node_modules")) {
    Write-Host "Installing dependencies..." -ForegroundColor Yellow
    npm install
}

# Start dev server
Write-Host "Starting Vite dev server on http://localhost:3000" -ForegroundColor Green
Write-Host ""
npm run dev
