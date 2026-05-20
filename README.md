# Peedhambaram

Premium herbal wellness ecommerce website built with Python Django, HTML, CSS, and JavaScript.

## Features

- Home, product listing, product detail, search, category filtering
- Cart, quantity update, checkout, order success
- User registration, login, logout, profile, order history
- Newsletter subscription
- Customized Django admin
- Seed command for categories, products, offers, and demo images
- Pure CSS responsive design with no Bootstrap

## Local Setup

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```
