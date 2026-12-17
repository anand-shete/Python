# Django

Django is a free, open-source, high-level **batteries-included** Python web framework designed to build websites quickly.

## Documentation

- [Django REST Framework](https://www.django-rest-framework.org/)
- [Django Queries](https://docs.djangoproject.com/en/6.1/topics/db/queries/)
- [Django Templates](https://docs.djangoproject.com/en/6.1/topics/templates/)
- [Managing Timezones in Django](https://docs.djangoproject.com/en/6.1/topics/i18n/timezones/)
- [settings.py file config](https://docs.djangoproject.com/en/6.0/ref/settings)

## Django Rest Framework (DRF)

Django has no built in Serialization, Validation, etc. hence we need to use **Django REST framework** (DRF) or lightweight alternative like **Django-Ninja** or **Graphene-Django**. Django REST Framework (DRF) is a powerful and flexible toolkit built on top of the Django web framework to quickly build web-browsable RESTful Web APIs.

> Django handles the web page, database, and HTML architecture. DRF is an add-on layer that strictly handles turning that database data into JSON for APIs.

## `django` (Core Package)

When you install `django`, you are installing one unified package (`site-packages/django`) that replaces roughly 10–15 separate npm packages. Here is what lives inside it:

| Django Module                 | What it is                                                                                                                              | Node.js Equivalent                        |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| `django.db`                   | The ORM, QuerySet API, Connection Pooling, & Migrations. Includes `models` (schema definition) and `migrations` (schema versioning).    | Prisma / TypeORM / Sequelize / Knex       |
| `django.contrib.auth`         | Authentication & Authorization. Built-in User model, password hashing (PBKDF2/Argon2), session auth, groups, and row/model permissions. | Passport.js / Auth.js (NextAuth) + bcrypt |
| `django.contrib.admin`        | Auto-generated Admin Dashboard. A full CRUD web UI built automatically from your ORM models.                                            | AdminJS / Retool / Forest Admin           |
| `django.urls` & `django.http` | Routing, Request/Response, & Middleware. Regex/path routing, `HttpRequest`, `HttpResponse`, `JsonResponse`, and middleware pipeline.    | Express / Fastify + cors + helmet         |
| `django.forms`                | Data Validation & HTML Form Rendering. Validates incoming data types, cleans inputs, and maps them to ORM models (`ModelForm`).         | Zod / Joi / Yup                           |
| `django.template`             | Server-Side Templating Engine. Renders dynamic HTML with template inheritance, filters, and tags.                                       | EJS / Pug / Handlebars                    |
| `django.core.mail`            | Email Sending. SMTP/API email backends and attachment handling.                                                                         | Nodemailer                                |
| `django.core.cache`           | Caching Framework. Unified API for Redis, Memcached, database, or in-memory caching.                                                    | ioredis / node-cache                      |
| `django.core.management`      | CLI Runner (`manage.py`). Runs dev server, migrations, shell, and custom CLI scripts.                                                   | Commander.js / custom npm scripts         |
| `django.test`                 | Testing Suite. Test client, isolated test database creation/teardown, and assertion helpers.                                            | Jest / Supertest                          |
| `django.middleware`           | Built-in Security & Sessions. CSRF protection, clickjacking protection, session management, and GZip compression out of the box.        | csurf + express-session + compression     |

> Just like Prisma needs a database driver under the hood, Django's ORM still needs a separate Python DB driver—which is why `psycopg2-binary` is in your `pyproject.toml` for PostgreSQL

## `djangorestframework` (DRF)

Core Django was invented before modern JSON APIs/SPAs took over, so its built-in views assume you are returning HTML templates. `djangorestframework` sits on top of Django to turn it into an API powerhouse:

| DRF Module                             | What it does                                                                                                                                    | Node.js Equivalent                    |
| -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------- |
| `rest_framework.serializers`           | JSON Serialization & Validation. Converts complex ORM Querysets into JSON and validates incoming JSON payloads (`ModelSerializer`).             | Zod + DTO mappers / class-transformer |
| `rest_framework.views` & `generics`    | API Views. `APIView` (handles JSON parsing/rendering) and `GenericAPIView` (adds `queryset` & `serializer_class` properties for instant CRUD).  | Express Controllers                   |
| `rest_framework.viewsets` & `routers`  | Auto-routed CRUD. `ModelViewSet` + `DefaultRouter` automatically generates GET, POST, PUT, PATCH, DELETE routes from a single class.            | NestJS CRUD generators                |
| `rest_framework.authentication`        | API Auth Schemes. Token auth, Session auth, Basic auth (and hooks for `djangorestframework-simplejwt`).                                         | passport-jwt                          |
| `rest_framework.permissions`           | Endpoint Access Control. Declarative rules like `IsAuthenticated`, `IsAdminUser`, or custom object-level permissions.                           | CASL / custom auth guards             |
| `rest_framework.throttling`            | Rate Limiting. Built-in anon/user request rate limiting (e.g., 100/day).                                                                        | express-rate-limit                    |
| `rest_framework.pagination`            | Pagination. Built-in `PageNumber`, `LimitOffset`, and `Cursor` pagination wrappers.                                                             | Custom pagination middleware          |
| `rest_framework.parsers` & `renderers` | Content Negotiation. Parses JSON, FormData, and file uploads; renders JSON and the Browsable API (an interactive web UI for testing endpoints). | body-parser + multer + Swagger UI     |

## Modern Django

Modern Django ecosystem splits into two main camps depending on how the frontend is built:

1. **API Backend for React / Vue / Next.js / Mobile Apps (~80–85% of modern builds)**
   - DRF is still the king, especially in enterprise and existing codebases.
   - Django Ninja is the fast-growing modern rival. Inspired by FastAPI, it uses Python type hints and Pydantic for validation instead of DRF's class-based Serializers, and auto-generates OpenAPI/Swagger docs natively.
2. **Full-Stack Server-Rendered Apps (~15–20% of builds)**
   - Developers skip DRF completely and use pure Django + HTMX + Alpine.js (sending HTML fragments over the wire instead of JSON).

> Even when people use DRF or Django Ninja, 100% of them still use the built-in Django ORM, Django Migrations, and Django Admin under the hood.

## Django and DRF Ecosystem Packages

| Category           | Django Package                           | Node.js / Express Equivalent           | Why you need it                                                                                                                                                          |
| ------------------ | ---------------------------------------- | -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| JWT Auth           | `djangorestframework-simplejwt`          | `jsonwebtoken` / `passport-jwt`        | DRF only has basic Token and Session auth out of the box. This adds `/api/token/` and `/api/token/refresh/` endpoints with access/refresh token rotation.                |
| CORS               | `django-cors-headers`                    | `cors`                                 | Django blocks cross-origin requests by default. This middleware lets your React/Next.js frontend talk to your Django API.                                                |
| API Docs (Swagger) | `drf-spectacular`                        | `swagger-ui-express` / `swagger-jsdoc` | Inspects your DRF serializers and views to auto-generate an OpenAPI 3 schema, Swagger UI, and Redoc documentation.                                                       |
| Filtering & Search | `django-filter`                          | Custom query parsing middleware        | Lets clients filter API endpoints via URL query params automatically (e.g., `/api/products/?price__gte=50&category=books`).                                              |
| Postgres Driver    | `psycopg[binary]` (or `psycopg2-binary`) | `pg`                                   | The low-level C/Python adapter that lets Django's ORM talk to PostgreSQL. (Note: `psycopg` v3 is the newer async-ready successor to `psycopg2`, though both work great). |
| Background Jobs    | `celery` + `redis`                       | `bullmq` / `bull` + `ioredis`          | Offloads heavy tasks (sending emails, image processing, PDF generation) to background worker processes using Redis as the message broker.                                |
| Cloud File Storage | `django-storages` + `boto3`              | `multer-s3` + `@aws-sdk/client-s3`     | Hooks Django's `FileField` and `ImageField` directly into AWS S3, Cloudflare R2, or Google Cloud Storage instead of saving uploads to your local disk.                   |
| Production Server  | `gunicorn` (or `uvicorn`)                | PM2 / Node's built-in HTTP server      | Django's `manage.py runserver` is strictly for local dev. You use `gunicorn` (WSGI) or `uvicorn` (ASGI/async) to run your app in production.                             |
| Static Files       | `whitenoise`                             | `express.static`                       | Lets Django serve its own CSS/JS (especially for the Django Admin panel and Swagger UI) efficiently in production without needing Nginx or S3 just for static assets.    |
| Query Debugging    | `django-debug-toolbar`                   | Custom Morgan/Prisma query loggers     | Adds a slide-out panel in your browser showing every single SQL query executed per request, catching N+1 query problems immediately.                                     |

## Honorable Mentions

- **`django-allauth` (Social Auth):** Equivalent to `passport-google-oauth20` / Auth.js. Handles Google, GitHub, and Apple OAuth logins, email verification, and account linking.
- **`pillow` (Image Processing):** Equivalent to `sharp`. Required by Django if you ever use `models.ImageField()` in your database models.
