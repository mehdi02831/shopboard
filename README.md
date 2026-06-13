# ShopBoard — E-Commerce Admin Dashboard

A full-featured e-commerce admin dashboard built with Django MVT architecture. Manage products, track orders, and monitor inventory from a clean, modern interface.

## Tech Stack
- Python 3
- Django 6
- SQLite
- Django ORM
- Django Admin
- HTML/CSS (custom design system)

## Features
- 📊 Dashboard with real-time stats
- 📦 Product management (CRUD)
- 🧾 Order tracking and status updates
- ⚠️ Low stock alerts
- 🏷️ Category filtering
- ⚙️ Built-in Django Admin panel
- 🖼️ Product image uploads

## Project Structure
shopboard/

├── core/

│   ├── settings.py

│   ├── urls.py

│   └── wsgi.py

├── products/

│   ├── models.py

│   ├── views.py

│   ├── urls.py

│   └── admin.py

├── orders/

│   ├── models.py

│   ├── views.py

│   ├── urls.py

│   └── admin.py

├── templates/

│   ├── base.html

│   ├── dashboard.html

│   ├── products/

│   │   ├── list.html

│   │   ├── form.html

│   │   └── confirm_delete.html

│   └── orders/

│       ├── list.html

│       ├── detail.html

│       └── update_status.html

├── static/

├── media/

└── manage.py

## Run Locally

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/shopboard.git
cd shopboard

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install django pillow

# Run migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Start server
python manage.py runserver
```

Open `http://localhost:8000`

## Admin Panel
Visit `http://localhost:8000/admin` to manage data directly.

## Pages

| Page | URL |
|------|-----|
| Dashboard | / |
| Products | /products |
| Add Product | /products/create |
| Orders | /orders |
| Order Detail | /orders/{id} |
| Admin Panel | /admin |
