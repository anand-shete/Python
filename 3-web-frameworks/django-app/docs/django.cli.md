## Setup

| Command                                  | Description                                       |
| ---------------------------------------- | ------------------------------------------------- |
| `python manage.py`                       | List all CLI commands                             |
| `django-admin startproject config <dir>` | Create a new django project (`config`) at `<dir>` |
| `python manage.py startapp <pkg>`        | Create a new app inside project                   |

## Server

| Command                                    | Description                                                             |
| ------------------------------------------ | ----------------------------------------------------------------------- |
| `python manage.py runserver`               | Start development server (defaults to port `8000`)                      |
| `python manage.py runserver <host>:<port>` | Start development server at custom `<host>` and `<port>`                |
| `python manage.py shell`                   | Interactive Python terminal pre-configured with settings and ORM layers |
| `python manage.py dbshell`                 | Launch database’s CLI                                                   |

## Migrations

| Command                                         | Description                                                         |
| ----------------------------------------------- | ------------------------------------------------------------------- |
| `python manage.py makemigrations`               | Scan all `models.py` for diffs and generate SQL migration blueprint |
| `python manage.py makemigrations <app>`         | Generate migrations for a specific `<app>`                          |
| `python manage.py migrate`                      | Execute migration blueprints against your target database           |
| `python manage.py sqlmigrate <pkg> <migration>` | Print SQL statements without applying `<migration>`                 |
| `python manage.py showmigrations`               | List all applied `[X]` and unapplied `[ ]` migrations               |
| `python manage.py migrate <pkg> <migration>`    | Apply `<migration>` to database (use `zero` to rollaback changes)   |

## Users and Admin

| Command                                  | Description         |
| ---------------------------------------- | ------------------- |
| `python manage.py createsuperuser`       | Create admin user   |
| `python manage.py <password> <username>` | Reset user password |

## Tests

| Command                                        | Description                      |
| ---------------------------------------------- | -------------------------------- |
| `python manage.py test`                        | Run all tests                    |
| `python manage.py test myapp.tests.MyTestCase` | Run tests for app inside project |
| `python manage.py test --keepdb`               | Re-use database for faster runs  |

## Static files and deployment

| Command                           | Description                              |
| --------------------------------- | ---------------------------------------- |
| `python manage.py collectstatic`  | Gathers static files into `STATIC_ROOT`  |
| `python manage.py check`          | Validate project for structural problems |
| `python manage.py check --deploy` | Check production-readiness settings      |

## Data and diagnostics

| Command                                       | Description                                                       |
| --------------------------------------------- | ----------------------------------------------------------------- |
| `python manage.py dumpdata myapp > data.json` | exports data as JSON                                              |
| `python manage.py loaddata data.json`         | imports it back                                                   |
| `python manage.py inspectdb`                  | generates models from an existing database                        |
| `python manage.py diffsettings`               | shows how your settings differ from Django defaults               |
| `python manage.py show_urls`                  | Displays all urls in project. Requires `django-extension` package |
