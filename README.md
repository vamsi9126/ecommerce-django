# E-Commerce Analytics Dashboard (Django Version)

Same analytics dashboard as the FastAPI version, rebuilt entirely with **Django + Django REST Framework**.
Uses the same React frontend — just point it at port 8000.

## Tech Stack
- Python, Django 4.2, Django REST Framework
- JWT auth (SimpleJWT)
- Pandas analytics pipeline
- SQLite (dev) / PostgreSQL (prod)
- React 18 + Recharts frontend (shared with FastAPI version)

## Getting Started

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python seed.py          # loads 12 months of demo data
python manage.py runserver
```

API: http://localhost:8000  
Admin: http://localhost:8000/admin

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/login/` | Login |
| GET | `/api/accounts/me/` | Current user |
| GET/POST | `/api/products/` | Products |
| GET | `/api/products/categories/` | Categories |
| GET/POST | `/api/orders/` | Orders |
| PATCH | `/api/orders/{id}/status/` | Update status |
| GET | `/api/orders/customers/` | Customers |
| GET | `/api/analytics/kpi/` | KPI summary |
| GET | `/api/analytics/revenue/` | Revenue trend |
| GET | `/api/analytics/top-products/` | Top products |
| GET | `/api/analytics/regional/` | Sales by region |
| GET | `/api/analytics/status-breakdown/` | Order status breakdown |

## Demo Credentials
admin / admin123 | analyst / analyst123 | viewer / viewer123