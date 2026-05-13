@echo off
REM Test script to verify Docker setup on Windows

echo.
echo ================================
echo House Management Docker Test
echo ================================
echo.

REM Check Docker installation
echo [1/5] Checking Docker installation...
docker --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ Docker is installed
    docker --version
) else (
    echo ✗ Docker is not installed
    pause
    exit /b 1
)
echo.

REM Check Docker Compose installation
echo [2/5] Checking Docker Compose installation...
docker-compose --version >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ Docker Compose is installed
    docker-compose --version
) else (
    echo ✗ Docker Compose is not installed
    pause
    exit /b 1
)
echo.

REM Check if .env file exists
echo [3/5] Checking .env file...
if exist ".env" (
    echo ✓ .env file found
) else (
    echo ✗ .env file not found
    echo Creating .env from .env.example...
    if exist ".env.example" (
        copy ".env.example" ".env"
        echo ✓ .env file created
    ) else (
        echo ✗ .env.example not found
        pause
        exit /b 1
    )
)
echo.

REM Check if Dockerfile exists
echo [4/5] Checking Dockerfile...
if exist "Dockerfile" (
    echo ✓ Dockerfile found
) else (
    echo ✗ Dockerfile not found
    pause
    exit /b 1
)
echo.

REM Check if docker-compose.yml exists
echo [5/5] Checking docker-compose.yml...
if exist "docker-compose.yml" (
    echo ✓ docker-compose.yml found
) else (
    echo ✗ docker-compose.yml not found
    pause
    exit /b 1
)
echo.

echo ================================
echo All checks passed!
echo ================================
echo.
echo Next steps:
echo 1. Update .env file with your settings
echo 2. Run:  docker-compose build
echo 3. Run:  docker-compose up -d
echo 4. Access http://localhost in your browser
echo.
pause

