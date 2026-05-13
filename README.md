<!-- house_management/README.md -->
# House Management Backend
# The Owner of the Project is Maloy Baroi.
## Quick start

1. Create and activate a virtual environment.
2. Install dependencies.
3. Copy `.env.example` to `.env` and adjust values.
4. Run migrations and start the server.

## Commands

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API

- JWT token: `/api/auth/token/`
- JWT refresh: `/api/auth/token/refresh/`
- Current user: `/api/auth/me/`
