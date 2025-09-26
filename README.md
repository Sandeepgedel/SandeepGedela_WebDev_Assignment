# Blog Project

A simple Django blog project with Django REST Framework API.

## Overview

- Django app `blog` with `BlogPost` model.
- Template-based frontend: home page and detail page.
- DRF API endpoints:
  - `GET /api/blogs/` - paginated list of blog posts.
  - `GET /api/blogs/<slug>/` - detail of a single blog post.
- PostgreSQL recommended for production, SQLite fallback for development.
- Admin interface available for staff to add/edit posts.

## Setup

1. Create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv env; .\env\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Set environment variables for PostgreSQL (optional). If not set, the project will use SQLite.

- DJANGO_SECRET_KEY: (optional) secret key
- POSTGRES_DB: database name (if using Postgres)
- POSTGRES_USER: db user
- POSTGRES_PASSWORD: db password
- POSTGRES_HOST: db host (default: localhost)
- POSTGRES_PORT: db port (default: 5432)
- DJANGO_ALLOWED_HOSTS: comma-separated hosts

Example (PowerShell):

```powershell
$env:POSTGRES_DB = 'mydb'; $env:POSTGRES_USER='myuser'; $env:POSTGRES_PASSWORD='mypassword'
```

4. Run migrations and create superuser:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

5. Run development server:

```powershell
python manage.py runserver
```

6. Access:
- Frontend: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- API list: http://127.0.0.1:8000/api/blogs/
- API detail: http://127.0.0.1:8000/api/blogs/<slug>/

## Notes

- Image uploads require `MEDIA_URL`/`MEDIA_ROOT` correctly configured; in development media is served by Django when DEBUG=True.
- Pagination is provided by DRF; page size is 10.

## Deployment

For deployment (Heroku/Render) ensure you configure environment variables, collectstatic, and database add-on. Use `psycopg2-binary` in production only if acceptable; prefer `psycopg2` in some environments.
