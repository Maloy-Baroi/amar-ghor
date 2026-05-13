# Quick Docker Start Guide

## For Windows Users 🪟

### Quick Start (3 steps)
1. Double-click `docker-test.bat` to verify setup
2. Double-click `startup.bat` to start containers
3. Open http://localhost in your browser

### Common Tasks
```bash
# View logs
docker-compose logs -f

# Stop containers
docker-compose down

# Recreate containers
docker-compose up -d

# Access Django shell
docker-compose exec web python manage.py shell

# Create a superuser
docker-compose exec web python manage.py createsuperuser
```

---

## For Linux/Mac Users 🐧🍎

### Quick Start (3 steps)
```bash
chmod +x docker-test.sh startup.sh
./docker-test.sh
./startup.sh
```

Then open http://localhost in your browser

### Common Tasks
```bash
# View logs
docker-compose logs -f

# Stop containers
docker-compose down

# Recreate containers
docker-compose up -d --build

# Access Django shell
docker-compose exec web python manage.py shell

# Create a superuser
docker-compose exec web python manage.py createsuperuser
```

---

## URLs & Access

| Service | URL | Port |
|---------|-----|------|
| Web Application | http://localhost | 80 |
| Django Direct | http://localhost:8000 | 8000 |
| Admin Panel | http://localhost/admin | 80 |
| PostgreSQL | localhost:5432 | 5432 |

---

## Default Credentials

**First Time Setup (auto-created):**
- Username: `admin`
- Password: `admin`
- Email: `admin@example.com`

**Database:**
- User: `postgres`
- Password: `postgres`
- Name: `house_management`

---

## What's Included

✅ **Django 5.0+** - Web framework
✅ **PostgreSQL 15** - Database
✅ **Nginx** - Reverse proxy & static file serving
✅ **Gunicorn** - WSGI server
✅ **Docker Compose** - Container orchestration
✅ **Environment Configuration** - Via .env file
✅ **Health Checks** - Automatic service monitoring
✅ **Volumes** - Data persistence

---

## File Structure

```
├── Dockerfile              # Docker image definition
├── docker-compose.yml      # Main compose file
├── docker-compose.override.yml  # Development overrides
├── docker-compose.prod.yml # Production configuration
├── nginx.conf             # Standard Nginx config
├── nginx.prod.conf        # Production Nginx config (with SSL)
├── .env                   # Environment variables (local)
├── .env.example           # Environment template
├── .dockerignore           # Files to exclude from image
├── startup.sh             # Linux/Mac startup script
├── startup.bat            # Windows startup script
├── docker-test.sh         # Linux/Mac test script
├── docker-test.bat        # Windows test script
├── DOCKER_SETUP.md        # Full documentation
└── QUICK_START.md         # This file
```

---

## Troubleshooting

### Can't connect to localhost

Make sure Docker Desktop is running and containers are up:
```bash
docker-compose ps
docker-compose logs
```

### Port 80 already in use

Change port in `.env`:
```
NGINX_PORT=8080
```

Then access http://localhost:8080

### Database won't connect

Restart the database service:
```bash
docker-compose restart db
docker-compose logs db
```

### Want to reset everything

```bash
docker-compose down -v
docker-compose up -d --build
```

---

## Environment Variables

Edit `.env` to customize:

```env
DEBUG=True/False              # Debug mode
SECRET_KEY=your-key          # Django secret
DB_PASSWORD=secure-password  # Database password
ALLOWED_HOSTS=localhost,...  # Allowed hosts
JWT_ACCESS_LIFETIME_MINUTES  # Token lifetime
NGINX_PORT=80/8080          # Nginx port
```

---

## Production Deployment

For production, use:
```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

**Required Changes:**
1. Update `SECRET_KEY` in `.env`
2. Set `DEBUG=False`
3. Update `ALLOWED_HOSTS` with your domain
4. Use strong `DB_PASSWORD`
5. Configure SSL certificates (see nginx.prod.conf)

---

## Need Help?

- Check logs: `docker-compose logs -f [service-name]`
- Read full docs: `DOCKER_SETUP.md`
- Django docs: https://docs.djangoproject.com/
- Docker docs: https://docs.docker.com/

