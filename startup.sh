#!/usr/bin/env bash
# Startup script for House Management Docker containers

set -e

echo "╔═══════════════════════════════════════════╗"
echo "║  House Management - Docker Startup        ║"
echo "╚═══════════════════════════════════════════╝"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    echo "Creating .env file from .env.example..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo "✓ .env file created"
        echo "⚠ Please update .env with your settings before proceeding"
        exit 0
    else
        echo "✗ .env.example not found"
        exit 1
    fi
fi

echo "Building Docker image..."
docker-compose build

echo ""
echo "Starting containers..."
docker-compose up -d

echo ""
echo "Waiting for services to be ready..."
sleep 5

echo ""
echo "✓ Containers are running!"
echo ""
echo "Services:"
echo "  - API/Web:        http://localhost"
echo "  - Django Direct:  http://localhost:8000"
echo "  - Admin Panel:    http://localhost/admin/"
echo "  - Database:       localhost:5432"
echo ""
echo "Useful commands:"
echo "  - View logs:      docker-compose logs -f"
echo "  - Stop services:  docker-compose down"
echo "  - Database shell: docker-compose exec db psql -U postgres -d house_management"
echo "  - Django shell:   docker-compose exec web python manage.py shell"
echo ""
echo "Default credentials:"
echo "  - Username: admin"
echo "  - Password: admin"
echo "  - URL:      http://localhost/admin/"
echo ""

