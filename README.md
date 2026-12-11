# MovieBox - Movie Tracking and Review Platform

MovieBox is a Django-based movie tracking application developed as a school project. It combines a server-rendered interface with REST endpoints for managing movies, reviews, watchlists, and personal memory notes. The memory-note feature uses the **Memory Capsule** interface.

## Features

- Browse and search a movie catalog
- View movie details and genres
- Create and manage reviews
- Mark movies as liked, watched, or on a watchlist
- Create private memory notes linked to movies
- Authenticate users with JWT-based REST endpoints
- Use Django admin for content management

## Technology

- Django 5
- Django REST Framework
- Simple JWT
- SQLite
- HTML, CSS, and JavaScript

## Project Structure

```text
myproject/
├── manage.py
├── movies/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── models.py
│   ├── views.py
│   └── serializers.py
└── myproject/
    ├── settings.py
    └── urls.py
```

## Getting Started

```bash
python -m venv .venv
.venv\Scripts\activate
pip install django djangorestframework djangorestframework-simplejwt
set DJANGO_SECRET_KEY=replace-with-a-development-secret
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Notes

The project uses SQLite for local development. The database and Python cache files are intentionally excluded from source control.
