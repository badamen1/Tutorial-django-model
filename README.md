# Tutorial Django Model - Online Store

A Django web application built as a tutorial for learning Django models, views, templates, and forms.

## Features

- **Product Management**: CRUD operations for products (create, list, detail view)
- **Comments**: Ability to add comments to products via a `Comment` model with a ForeignKey to `Product`
- **Factory Boy Integration**: Seed data generation using `factory_boy`
- **Form Validation**: Product creation form with price validation (must be greater than zero)
- **Responsive UI**: Custom-styled templates with a modern navbar, product card grid, and teal accent theme

## Tech Stack

- **Backend**: Django 6.0
- **Database**: SQLite (development)
- **Data Seeding**: Factory Boy
- **Frontend**: Django Templates with embedded CSS

## Project Structure

```
Tutorial-django-model/
├── helloworld_project/       # Django project settings & configuration
│   ├── settings.py
│   ├── urls.py
│   └── templates/
├── pages/                    # Main application
│   ├── models.py             # Product & Comment models
│   ├── views.py              # ProductIndex, ProductShow, ProductCreate views
│   ├── urls.py               # URL routing
│   ├── factories.py          # Factory Boy factories for seeding
│   ├── management/commands/  # Custom management commands
│   └── templates/
│       ├── pages/base.html   # Base template (navbar, layout, styles)
│       └── products/
│           ├── index.html    # Product listing (card grid)
│           ├── show.html     # Product detail view with comments
│           └── create.html   # Product creation form
└── manage.py
```

## Getting Started

### Prerequisites

- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/badamen1/Tutorial-django-model.git
cd Tutorial-django-model

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows

# Install dependencies
pip install django factory-boy

# Run migrations
python manage.py migrate

# Seed the database (optional)
python manage.py seed_products

# Start the development server
python manage.py runserver
```

### Available URLs

| URL | Description |
|---|---|
| `/products/` | List all products |
| `/products/<id>/` | Product detail view |
| `/product-create/` | Create a new product |

## Contributing

This project follows the [Conventional Commits](https://www.conventionalcommits.org/) specification for commit messages.

## License

This project is for educational purposes.
