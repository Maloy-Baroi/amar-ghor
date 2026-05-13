# 🐳 Docker Setup - Index & Navigation

## Welcome! 👋

Your House Management Django project now has a complete Docker setup. This page helps you find what you need.

---

## 🚀 **I want to START NOW**

### Pick your OS:

**Windows Users 🪟**
1. Open folder in File Explorer
2. Double-click `docker-test.bat` *(verify setup)*
3. Double-click `startup.bat` *(launch)*
4. Wait 10-15 seconds
5. Open http://localhost in browser
6. Login: `admin` / `admin`

**Linux/Mac Users 🐧/🍎**
```bash
chmod +x docker-test.sh startup.sh
./docker-test.sh    # Verify
./startup.sh        # Launch
```
Then open http://localhost

**Everyone Else 🧑‍💻**
```bash
docker-compose up -d
```

---

## 📚 **I want to LEARN**

### By Use Case:

| I want to... | Read... |
|---|---|
| Get started quickly | **QUICK_START.md** |
| Understand the full setup | **SETUP_SUMMARY.md** |
| Learn all Docker commands | **DOCKER_SETUP.md** |
| See what was created | **DOCKER_CHECKLIST.md** |
| See deployment completion | **README_DOCKER_DEPLOYMENT.md** |

---

## 📋 **Files Overview**

### Architecture & Configuration
- **Dockerfile** - Defines the Python/Django container
- **docker-compose.yml** - Orchestrates all 3 services (Django, PostgreSQL, Nginx)
- **docker-compose.override.yml** - Dev mode (hot reload)
- **docker-compose.prod.yml** - Production mode (Gunicorn 4 workers)

### Web Server
- **nginx.conf** - Development Nginx configuration
- **nginx.prod.conf** - Production Nginx with SSL/TLS

### Environment
- **.env** - Your local settings (DO NOT commit)
- **.env.example** - Template for .env file (Safe to commit)

### Scripts
- **startup.bat** - Windows version: Start everything in 1 click
- **startup.sh** - Linux/Mac version: Start everything with 1 command
- **docker-test.bat** - Windows: Verify Docker setup
- **docker-test.sh** - Linux/Mac: Verify Docker setup

### Documentation
- **README_DOCKER_DEPLOYMENT.md** - Completion summary
- **QUICK_START.md** - Quick reference guide
- **SETUP_SUMMARY.md** - Complete overview
- **DOCKER_SETUP.md** - Comprehensive guide
- **DOCKER_CHECKLIST.md** - Checklist & files
- **INDEX.md** - This file

---

## 🎯 **Common Tasks**

### Start Application
```bash
docker-compose up -d
```

### Stop Application
```bash
docker-compose down
```

### View Logs
```bash
docker-compose logs -f         # All services
docker-compose logs -f web    # Only Django
docker-compose logs -f db     # Only Database
docker-compose logs -f nginx  # Only Nginx
```

### Access Django Shell
```bash
docker-compose exec web python manage.py shell
```

### Create Admin User
```bash
docker-compose exec web python manage.py createsuperuser
```

### Run Migrations
```bash
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate
```

### Access Database
```bash
docker-compose exec db psql -U postgres -d house_management
```

### Collect Static Files
```bash
docker-compose exec web python manage.py collectstatic --noinput
```

---

## 🌐 **Access Points**

Once running, access:

| What | Where |
|---|---|
| Web App | http://localhost |
| Admin Panel | http://localhost/admin |
| API (Direct) | http://localhost:8000 |
| Database | localhost:5432 |

**Login:** admin / admin

---

## ⚙️ **Configuration**

Edit **.env** file to customize:

```env
DEBUG=True                        # False in production
SECRET_KEY=dev-secret-key         # Generate new for production
DB_PASSWORD=postgres              # CHANGE THIS!
ALLOWED_HOSTS=localhost,127.0.0.1 # Add your domain
```

[Full guide in DOCKER_SETUP.md]

---

## 🆘 **Need Help?**

### Problem: Can't connect to localhost
**Check:** Is Docker Desktop running?
```bash
docker ps
```

### Problem: Can't start containers
**Try:** Rebuild from scratch
```bash
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

### Problem: Port 80 already in use
**Edit .env:** Change `NGINX_PORT=8080`
**Access:** http://localhost:8080

### Problem: Database connection refused
**Fix:** Restart the database
```bash
docker-compose restart db
docker-compose logs db
```

**For more help:** See **DOCKER_SETUP.md** → Troubleshooting section

---

## 📊 **What You Have**

### Services
- ✅ Django REST API (Python 3.11)
- ✅ PostgreSQL 15 database
- ✅ Nginx web server
- ✅ Gunicorn application server

### Features
- ✅ Auto database migrations
- ✅ Auto superuser creation
- ✅ Hot code reloading (dev)
- ✅ Static file serving
- ✅ Media file serving
- ✅ Health checks
- ✅ Data persistence

### Ready For
- ✅ Development (hot reload)
- ✅ Production (SSL, multiple workers)
- ✅ Scaling (configurable workers)
- ✅ Backups (volume management)

---

## 📈 **Next Steps**

1. **Verify Setup**
   ```bash
   docker-test.bat      # Windows
   ./docker-test.sh     # Linux/Mac
   ```

2. **Start Containers**
   ```bash
   docker-compose up -d
   ```

3. **Check Logs**
   ```bash
   docker-compose logs -f
   ```

4. **Access Web App**
   - Open: http://localhost
   - Login: admin / admin

5. **Start Development**
   - Edit files in your IDE
   - Changes reload automatically
   - Check console for errors

6. **Deploy When Ready**
   ```bash
   docker-compose -f docker-compose.yml \
                  -f docker-compose.prod.yml up -d
   ```

---

## 🎓 **Learning Path**

**New to Docker?**
1. Read: QUICK_START.md
2. Run: startup.bat/startup.sh
3. Explore: docker-compose logs -f
4. Reference: QUICK_START.md as needed

**Intermediate User?**
1. Read: SETUP_SUMMARY.md
2. Customize: .env file
3. Reference: DOCKER_SETUP.md for commands

**Advanced User?**
1. Review: docker-compose.yml
2. Customize: Dockerfile, nginx.conf
3. Deploy: docker-compose.prod.yml
4. Optimize: Adjust workers, caching, etc.

---

## 📞 **Resources**

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Guide](https://docs.docker.com/compose/)
- [Django Deployment](https://docs.djangoproject.com/en/stable/howto/deployment/)
- [Gunicorn Docs](https://gunicorn.org/)
- [PostgreSQL Docker](https://hub.docker.com/_/postgres)
- [Nginx Docs](https://nginx.org/en/docs/)

---

## ✨ **Pro Tips**

💡 Use `docker-compose logs -f` to watch what's happening
💡 Use Ctrl+C to stop following logs
💡 Use `docker-compose restart` if something acts weird
💡 Use `.env` for different environments
💡 Backup `postgres_data` volume before major changes
💡 Use `docker-compose exec web bash` to run commands

---

## 🔍 **Quick Reference**

```bash
# Info
docker-compose ps                 # Show running containers
docker-compose logs -f            # Watch all logs
docker-compose config             # View final config

# Control
docker-compose up -d              # Start
docker-compose down               # Stop
docker-compose restart            # Restart
docker-compose build              # Build images

# Management
docker-compose exec web python manage.py shell
docker-compose exec db psql -U postgres -d house_management
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser

# Cleanup
docker-compose down -v            # Stop & remove volumes
docker system prune -f            # Clean all unused Docker stuff
docker-compose build --no-cache   # Rebuild from scratch
```

---

## 📝 **Files at a Glance**

**Must Read:**
- QUICK_START.md ← Start here

**Reference:**
- DOCKER_SETUP.md ← Detailed guide
- SETUP_SUMMARY.md ← Complete overview

**Configuration:**
- .env ← Your settings
- docker-compose.yml ← Service definitions
- Dockerfile ← Image definition
- nginx.conf ← Web server

**Automation:**
- startup.bat/startup.sh ← One-click start
- docker-test.bat/docker-test.sh ← Verify setup

---

## ✅ **Ready to Go**

Everything is set up and ready to run!

👉 **Windows:** Double-click `startup.bat`
👉 **Linux/Mac:** Run `./startup.sh`
👉 **Manual:** Run `docker-compose up -d`

Then open **http://localhost** 🎉

---

**Last Updated:** May 13, 2026
**Status:** ✅ Complete
**Next Step:** Pick a task above or start with QUICK_START.md

