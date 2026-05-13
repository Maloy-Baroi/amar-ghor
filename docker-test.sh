#!/usr/bin/env bash
# Quick test script to verify Docker setup

echo "================================"
echo "House Management Docker Test"
echo "================================"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Docker installation
echo -e "${YELLOW}[1/5] Checking Docker installation...${NC}"
if command -v docker &> /dev/null; then
    echo -e "${GREEN}✓ Docker is installed${NC}"
    docker --version
else
    echo -e "${RED}✗ Docker is not installed${NC}"
    exit 1
fi
echo ""

# Check Docker Compose installation
echo -e "${YELLOW}[2/5] Checking Docker Compose installation...${NC}"
if command -v docker-compose &> /dev/null; then
    echo -e "${GREEN}✓ Docker Compose is installed${NC}"
    docker-compose --version
else
    echo -e "${RED}✗ Docker Compose is not installed${NC}"
    exit 1
fi
echo ""

# Check if .env file exists
echo -e "${YELLOW}[3/5] Checking .env file...${NC}"
if [ -f .env ]; then
    echo -e "${GREEN}✓ .env file found${NC}"
else
    echo -e "${RED}✗ .env file not found${NC}"
    echo "Creating .env from .env.example..."
    if [ -f .env.example ]; then
        cp .env.example .env
        echo -e "${GREEN}✓ .env file created${NC}"
    fi
fi
echo ""

# Check if Dockerfile exists
echo -e "${YELLOW}[4/5] Checking Dockerfile...${NC}"
if [ -f Dockerfile ]; then
    echo -e "${GREEN}✓ Dockerfile found${NC}"
else
    echo -e "${RED}✗ Dockerfile not found${NC}"
    exit 1
fi
echo ""

# Check if docker-compose.yml exists
echo -e "${YELLOW}[5/5] Checking docker-compose.yml...${NC}"
if [ -f docker-compose.yml ]; then
    echo -e "${GREEN}✓ docker-compose.yml found${NC}"
else
    echo -e "${RED}✗ docker-compose.yml not found${NC}"
    exit 1
fi
echo ""

echo -e "${GREEN}================================${NC}"
echo -e "${GREEN}All checks passed!${NC}"
echo -e "${GREEN}================================${NC}"
echo ""
echo "Next steps:"
echo "1. Update .env file with your settings"
echo "2. Run: docker-compose build"
echo "3. Run: docker-compose up -d"
echo "4. Access http://localhost in your browser"
echo ""

