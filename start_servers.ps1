Write-Host "Starting E-commerce Application Servers..." -ForegroundColor Green
Write-Host ""

Write-Host "Starting Backend Server (Django)..." -ForegroundColor Yellow
Set-Location "backend\server"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "python manage.py runserver" -WindowStyle Normal

Write-Host ""
Write-Host "Starting Frontend Server (Next.js)..." -ForegroundColor Yellow
Set-Location "..\..\frontend\my-app"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "npm run dev" -WindowStyle Normal

Write-Host ""
Write-Host "Servers are starting..." -ForegroundColor Green
Write-Host "Backend: http://localhost:8000" -ForegroundColor Cyan
Write-Host "Frontend: http://localhost:3000" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press any key to exit this script..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown") 