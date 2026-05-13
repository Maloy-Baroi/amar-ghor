@echo off
REM Startup script for House Management Docker containers on Windows

echo.
echo ╔═══════════════════════════════════════════╗
echo ║  House Management - Docker Startup        ║
echo ╚═══════════════════════════════════════════╝
echo.

REM Check if .env file exists
if not exist ".env" (
    echo Creating .env file from .env.example...
    if exist ".env.example" (
        copy ".env.example" ".env"
        echo ✓ .env file created
        echo ⚠ Please update .env with your settings before proceeding
        pause
        exit /b 0
    ) else (
        echo ✗ .env.example not found
        pause
        exit /b 1
    )
)

echo Building Docker image...
docker-compose build

echo.
echo Starting containers...
docker-compose up -d

echo.
echo Waiting for services to be ready...
timeout /t 5

echo.
echo ✓ Containers are running!
echo.
echo Services:
echo   - API/Web:        http://localhost
echo   - Django Direct:  http://localhost:8000
echo   - Admin Panel:    http://localhost/admin/
echo   - Database:       localhost:5432
echo.
echo Useful commands:
echo   - View logs:      docker-compose logs -f
echo   - Stop services:  docker-compose down
echo   - Database shell: docker-compose exec db psql -U postgres -d house_management
echo   - Django shell:   docker-compose exec web python manage.py shell
echo.
echo Default credentials:
echo   - Username: admin
echo   - Password: admin
echo   - URL:      http://localhost/admin/
echo.
pause

