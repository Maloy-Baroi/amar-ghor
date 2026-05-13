# Docker Setup Guide for House Management Project

## Prerequisites

- Docker Desktop installed on your machine
- Docker Compose installed

## Quick Start

### 1. Clone/Setup Environment Variables

Copy the `.env.example` file to `.env` and update with your settings:

```bash
cp .env.example .env
```

Update the following in `.env`:
```
DEBUG=False
SECRET_KEY=your-production-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1,yourdomain.com
DB_PASSWORD=your-strong-password
```

### 2. Build and Run Containers

```bash
# Build the Docker image
docker-compose build

# Start all services (Django, PostgreSQL, Nginx)
docker-compose up -d

# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f web
docker-compose logs -f db
docker-compose logs -f nginx
```

### 3. Access the Application

- **API**: http://localhost (through Nginx on port 80)
- **Direct Django**: http://localhost:8000 (if accessing directly)
- **Admin Panel**: http://localhost/admin/

### 4. Initial Setup

On first run, the application will:
- Create and run database migrations
- Create a default superuser (username: `admin`, password: `admin`)
- Collect static files

To create your own superuser:
```bash
docker-compose exec web python manage.py createsuperuser
```

## Common Commands

### Database Operations

```bash
# Run migrations
docker-compose exec web python manage.py migrate

# Create migrations for changes
docker-compose exec web python manage.py makemigrations

# Access Django shell
docker-compose exec web python manage.py shell

# Load fixture data
docker-compose exec web python manage.py loaddata fixtures/your_fixture.json

# Dump data
docker-compose exec web python manage.py dumpdata > backup.json
```

### Container Management

```bash
# Stop all containers
docker-compose down

# Stop containers and remove volumes (WARNING: deletes database data)
docker-compose down -v

# Restart services
docker-compose restart

# Rebuild after code changes
docker-compose build --no-cache
docker-compose up -d
```

### Logs and Debugging

```bash
# View all logs
docker-compose logs

# Follow logs in real-time
docker-compose logs -f

# View logs for specific service
docker-compose logs -f web

# View last 100 lines
docker-compose logs --tail=100 web
```

### Access Database

```bash
# Connect to PostgreSQL container
docker-compose exec db psql -U postgres -d house_management

# Common psql commands:
# \dt - List tables
# \l - List databases
# SELECT * FROM accounts_user; - View users
```

## Project Structure

```
house_management/
├── Dockerfile           # Docker image definition
├── docker-compose.yml   # Container orchestration
├── nginx.conf          # Nginx reverse proxy configuration
├── .env.example        # Environment variables template
├── .dockerignore        # Files to exclude from Docker image
├── requirements.txt    # Python dependencies
├── manage.py          # Django management script
├── config/            # Django settings
└── apps/              # Django applications
```

## Environment Variables

Key environment variables available in `.env`:

- `DEBUG`: Set to False in production
- `SECRET_KEY`: Django secret key (generate a new one for production)
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts
- `DB_ENGINE`: Database engine (postgres or sqlite)
- `DB_NAME`: Database name
- `DB_USER`: Database user
- `DB_PASSWORD`: Database password
- `DB_HOST`: Database host (use 'db' when running in Docker)
- `DB_PORT`: Database port
- `JWT_ACCESS_LIFETIME_MINUTES`: JWT token lifetime in minutes
- `JWT_REFRESH_LIFETIME_DAYS`: Refresh token lifetime in days
- `WEB_PORT`: Django application port
- `NGINX_PORT`: Nginx port

## Services

### 1. **PostgreSQL (db)**
- Port: 5432
- Volume: `postgres_data` (persists database)
- Health check enabled

### 2. **Django Web Application (web)**
- Port: 8000 (internal)
- Volume: `.` (current directory, hot reload)
- Dependencies: PostgreSQL
- Handled by Gunicorn

### 3. **Nginx Reverse Proxy (nginx)**
- Port: 80 (external)
- Serves static files from `/app/staticfiles`
- Serves media files from `/app/media`
- Proxies requests to Django application

## Production Considerations

1. **Change SECRET_KEY**: Generate a new secret key for production
   ```python
   from django.core.management.utils import get_random_secret_key
   print(get_random_secret_key())
   ```

2. **Set DEBUG=False**: Always disable debug mode in production

3. **Update ALLOWED_HOSTS**: Set your production domain

4. **Use Strong Database Password**: Update `DB_PASSWORD` in `.env`

5. **SSL/TLS**: Update nginx.conf to include SSL certificates:
   ```nginx
   listen 443 ssl;
   ssl_certificate /etc/nginx/ssl/your_cert.crt;
   ssl_certificate_key /etc/nginx/ssl/your_key.key;
   ```

6. **Backup Database**: Regularly backup your PostgreSQL data volume

7. **Scaling**: For high-traffic scenarios:
   - Increase Gunicorn workers
   - Use load balancing
   - Consider adding Redis for caching

## Troubleshooting

### Container won't start
```bash
# Check logs
docker-compose logs web

# Rebuild from scratch
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

### Database connection issues
```bash
# Check if database is ready
docker-compose exec db pg_isready

# View database logs
docker-compose logs db
```

### Static files not loading
```bash
# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Restart Nginx
docker-compose restart nginx
```

### Permission denied errors
```bash
# Rebuild containers
docker-compose down
docker system prune -f
docker-compose build --no-cache
docker-compose up -d
```

## Useful Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Django Docker Guide](https://docs.djangoproject.com/en/stable/howto/deployment/wsgi/gunicorn/)
- [Nginx Documentation](https://nginx.org/en/docs/)

