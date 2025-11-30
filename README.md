# ✈️ Flight Registration System

A Django-based flight management application that provides full CRUD operations for managing flights and passengers. Built with modern Python tooling and best practices.

## 📋 Overview

The Flight Registration System allows users to:

- **Manage Flights**: Create, view, update, and delete flight records with details like origin, destination, duration, flight type, and seat capacity
- **Track Passengers**: Store passenger information including name and nationality, with many-to-many relationships to flights
- **RESTful URLs**: Clean URL structure for all flight operations

## 🛠️ Tech Stack

| Category            | Technology                            |
| ------------------- | ------------------------------------- |
| **Framework**       | Django 5.2.8                          |
| **Language**        | Python 3.13                           |
| **Database**        | SQLite                                |
| **Package Manager** | [uv](https://github.com/astral-sh/uv) |
| **Task Runner**     | [Task](https://taskfile.dev/)         |
| **Linting**         | Ruff                                  |
| **Type Checking**   | mypy + django-stubs                   |
| **Testing**         | pytest + pytest-django + Factory Boy  |

## 📁 Project Structure

```
flight_registration/
├── app/                          # Django project root
│   ├── app/                      # Project settings module
│   │   ├── settings.py           # Django configuration
│   │   ├── urls.py               # Root URL configuration
│   │   ├── wsgi.py               # WSGI entry point
│   │   └── asgi.py               # ASGI entry point
│   ├── flights/                  # Main application
│   │   ├── models.py             # Flight & Passenger models
│   │   ├── views.py              # Class-based views (CRUD)
│   │   ├── forms.py              # Model forms
│   │   ├── urls.py               # URL patterns
│   │   ├── admin.py              # Admin configuration
│   │   ├── templates/            # HTML templates
│   │   └── tests/                # Test suite
│   │       ├── conftest.py       # Pytest fixtures
│   │       ├── factories.py      # Factory Boy factories
│   │       ├── test_models.py    # Model tests
│   │       ├── test_views.py     # View tests
│   │       └── test_forms.py     # Form tests
│   ├── manage.py                 # Django CLI
│   └── db.sqlite3                # SQLite database
├── pyproject.toml                # Project config & dependencies
├── Taskfile.yml                  # Task automation
├── uv.lock                       # Dependency lock file
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.13+
- [uv](https://github.com/astral-sh/uv) package manager
- [Task](https://taskfile.dev/) (optional, for task automation)

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd flight_registration

# Install dependencies (using Task)
task install

# Or manually with uv
uv sync
uv pip install -e ".[dev,test]"
```

### Database Setup

```bash
# Run migrations
task migrate

# Or manually
cd app && uv run python manage.py migrate
```

### Running the Server

```bash
# Start development server (default: port 8000)
task server

# Or with custom port
task server -- 3000

# Or manually
cd app && uv run python manage.py runserver
```

Access the application at: `http://localhost:8000/flights/`

## 🧪 Testing

```bash
# Run all tests
task test

# Run with coverage report
task test:cov

# Run unit tests only
task test:unit

# Run integration tests only
task test:integration

# Watch mode (requires pytest-watch)
task test:watch
```

## 🔍 Code Quality

### Linting

```bash
# Run all linters
task lint

# Auto-fix issues
task lint:fix

# Format code only
task format
```

### Type Checking

```bash
# Run mypy
task types

# Strict mode
task types:strict

# Generate HTML report
task types:report
```

### Run All Checks

```bash
# Lint + Types + Tests
task check

# Full CI pipeline
task ci
```

## 📡 API Endpoints

| Method   | URL                     | View               | Description         |
| -------- | ----------------------- | ------------------ | ------------------- |
| GET      | `/flights/`             | `FlightListView`   | List all flights    |
| GET      | `/flights/<id>/`        | `FlightDetailView` | View flight details |
| GET/POST | `/flights/create/`      | `FlightCreateView` | Create a new flight |
| GET/POST | `/flights/<id>/update/` | `FlightUpdateView` | Update a flight     |
| GET/POST | `/flights/<id>/delete/` | `FlightDeleteView` | Delete a flight     |
| GET      | `/admin/`               | Django Admin       | Admin interface     |

## 📊 Data Models

### Flight

| Field         | Type          | Description                                       |
| ------------- | ------------- | ------------------------------------------------- |
| `origin`      | CharField(64) | Departure city                                    |
| `destination` | CharField(64) | Arrival city                                      |
| `duration`    | IntegerField  | Flight duration in minutes                        |
| `type`        | CharField(64) | Flight type (Commercial, Private, Charter, Cargo) |
| `seats`       | IntegerField  | Number of available seats                         |

### Passenger

| Field         | Type               | Description             |
| ------------- | ------------------ | ----------------------- |
| `first_name`  | CharField(64)      | Passenger's first name  |
| `last_name`   | CharField(64)      | Passenger's last name   |
| `nationality` | CharField(64)      | Passenger's nationality |
| `flights`     | ManyToMany(Flight) | Associated flights      |

## 🔧 Available Tasks

Run `task` to see all available commands:

| Task                   | Description                           |
| ---------------------- | ------------------------------------- |
| `task install`         | Install all dependencies              |
| `task server`          | Start development server              |
| `task migrate`         | Run database migrations               |
| `task migrations`      | Create new migrations                 |
| `task test`            | Run all tests                         |
| `task test:cov`        | Run tests with coverage               |
| `task lint`            | Run all linters                       |
| `task lint:fix`        | Auto-fix linting issues               |
| `task format`          | Format code with Ruff                 |
| `task types`           | Run mypy type checking                |
| `task check`           | Run all checks (lint + types + tests) |
| `task shell`           | Open Django shell                     |
| `task createsuperuser` | Create admin user                     |
| `task clean`           | Clean cache and build files           |

## 🧹 Cleanup

```bash
# Remove cache files, __pycache__, .pytest_cache, etc.
task clean
```

## 📝 Development Notes

- **Class-Based Views**: All views use Django's generic CBVs for clean, reusable code
- **Form Validation**: Custom form classes with styled widgets
- **Factory Boy**: Test fixtures using factory patterns for consistent test data
- **pytest Fixtures**: Comprehensive fixture setup in `conftest.py`
- **Ruff Configuration**: Modern linting with Django-specific rules enabled

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
