This is a blueprint for your Python learning repository, mapped directly to your proven Node.js structure. It replaces Node technologies with industry-standard, modern Python equivalents (centered around uv, FastAPI, and Litestar) to ensure you build it right the first time.

## Python Learning Repository Structure

- Foundations
- Python built-in modules for core tasks (os, sys, pathlib, json, asyncio, multiprocessing).
- Web Frameworks
- FastAPI: Modern async framework (Express/Fastify equivalent). Dependencies, Pydantic integration, and router layout.
  - Litestar: High-performance, highly structured async framework (NestJS equivalent) featuring built-in DTOs and guard systems.
  - Django: Battery-included MVC monolith framework.
- Realtime
- WebSockets: Native async WebSocket implementation using FastAPI/Litestar or the websockets library.
  - SSE: Server-Sent Events via sse-starlette for real-time streaming updates.
- Authentication
- Email: Sending mail and handling auth using fastapi-mail or smtplib.
  - OAuth: Social login (Google/GitHub) via Authlib or fastapi-sso.
  - Session: Cookie-and-session based state management.
  - Token: Stateless authentication using PyJWT (JSON Web Tokens).
  - TOTP: Multi-factor authentication via pyotp.
- Validation
- Pydantic: The absolute gold standard for data parsing and validation in Python (Zod equivalent).
- Storage
- File Uploads: Processing multipart form data and streaming file uploads to local storage or object stores.
- Runtime Operations
- Concurrency: Using asyncio event loops, threading, and multiprocessing for parallel execution.
  - Task Queues: Scheduling background tasks and jobs with Celery or Dramatiq (Cron/Queue equivalent).
  - Streams: Processing memory-efficient data chunks and file streaming.
- Cloud Services
- AWS: Interacting with Amazon Web Services using the official boto3 SDK.
  - GCP: Utilizing Google Cloud client libraries for serverless functions and storage.
- Package Managers
- uv: The blisteringly fast all-in-one package, project, and Python version manager.
  - Poetry: Widely used legacy deterministic dependency and project manager.
  - Pip: Python's basic legacy package installer.
- Architectural Patterns
- Domain-Driven Design (DDD), Repository patterns, and Hexagonal architecture layouts in Python.

## Documentation

- Python Terminologies: Quick glossary of Python terms (e.g., GIL, MRO, Dunder methods, WSGI vs ASGI).
- Python Archive: Unstructured notes, experiments, and vague concepts.

## Python Tools Mapping Reference (Why this works)

- Zod ➡️ Pydantic: You will love Pydantic. It looks like standard Python classes but acts as a hyper-fast validation engine under the hood.
- Express/Fastify ➡️ FastAPI: FastAPI uses type hints to auto-generate interactive Swagger API documentation (/docs) out of the box without extra plugins.
- NestJS ➡️ Litestar: Litestar provides class-based routing, strict contract validation, and dependency injection right out of the box for enterprise codebases.
- Cluster/Streams ➡️ Asyncio / Multiprocessing: Python handles async operations through its asyncio engine. Because of Python's Global Interpreter Lock (GIL), true parallel multi-core scaling uses the multiprocessing module instead of explicit process clustering.
