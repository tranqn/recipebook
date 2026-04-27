# RecipeBook

A small recipe management API built with Django and Django REST Framework using **Test-Driven Development (TDD)**. Source assignment: [HackMD spec](https://hackmd.io/@mtUtNKDMTzWHLKW5U9RnOw/S1VilkyVll).

## Tech Stack

- Python 3.11+
- Django 4.2
- Django REST Framework 3.14
- Token Authentication
- SQLite (development)

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/tranqn/recipebook.git
cd recipebook
```

### 2. Set up the virtual environment

```bash
python -m venv .venv
source .venv/bin/activate    # macOS/Linux
# .venv\Scripts\activate     # Windows
```

### 3. Install dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
# Edit .env and set DJANGO_SECRET_KEY to a long random value.
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

API available at `http://127.0.0.1:8000/`.

### 8. Run the tests

```bash
python manage.py test recipes_app -v 2
```

## Project Structure

```
recipebook/
├── backend/
│   ├── core/              # Django project (settings, urls)
│   ├── recipes_app/
│   │   ├── models.py      # Recipe model
│   │   ├── api/           # serializers, views, urls
│   │   └── tests/         # test_api.py (TDD)
│   ├── manage.py
│   ├── requirements.txt
│   └── .env.example
└── frontend/              # Empty placeholder
```

## API Endpoints

All endpoints require `Authorization: Token <token>` header.

| Method | Endpoint | Description | Status |
|--------|----------|-------------|--------|
| GET | `/recipes-list/` | List all recipes | 200 |
| POST | `/recipes-list/` | Create a recipe | 201 |
| GET | `/recipes-detail/<id>/` | Retrieve a recipe | 200 |
| PUT/PATCH | `/recipes-detail/<id>/` | Update a recipe | 200 |
| DELETE | `/recipes-detail/<id>/` | Delete a recipe | 204 |

Without token: **401 Unauthorized**.

## Recipe Model

| Field | Type |
|-------|------|
| `title` | `CharField(max_length=100)` |
| `description` | `TextField` |
| `created_at` | `DateTimeField(auto_now_add=True)` |
| `author` | `ForeignKey(User)` |

## Authentication

Obtain a token in the Django shell:

```python
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
user = User.objects.create_user(username='cook', password='kitchenpass')
Token.objects.create(user=user).key
```

Then use it:

```bash
curl -H "Authorization: Token <key>" http://127.0.0.1:8000/recipes-list/
```

## Notes

- `db.sqlite3` and `.env` are **not** committed.
- Tests live in `recipes_app/tests/` (custom directory, not the default `tests.py`).
- Project follows TDD: tests are written before implementation.
