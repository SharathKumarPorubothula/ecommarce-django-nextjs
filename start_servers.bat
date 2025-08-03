@echo off
echo Starting E-commerce Application Servers...
echo.

echo Starting Backend Server (Django)...
cd backend\server
start "Django Backend" cmd /k "python manage.py runserver"

echo.
echo Starting Frontend Server (Next.js)...
cd ..\..\frontend\my-app
start "Next.js Frontend" cmd /k "npm run dev"

echo.
echo Servers are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit this script...
pause > nul 