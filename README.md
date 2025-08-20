# Catalog API (Django 5 + DRF + JWT + RBAC)

Quick-start for a product catalog REST API with roles (Admin, Seller, Viewer), filtering, pagination, audit logs,
Docker config, and OpenAPI docs via drf-spectacular.

## Quick start (dev)
```bash
# 1) Copy .env.example -> .env and adjust if needed
cp .env.example .env

# 2) Build and run
docker compose up --build

# 3) Run migrations & create superuser
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser

# 4) (Optional) load sample data
docker compose exec web python manage.py loaddata fixtures/seed.json

# API Docs
# http://localhost:8000/api/docs/
```

## Default Roles
- ADMIN: full access
- SELLER: GET + POST create product; may edit/delete only own products (configurable in permissions)
- VIEWER: read-only

