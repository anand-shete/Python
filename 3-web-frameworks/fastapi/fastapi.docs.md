## Installation

Create a virtual environment, activate and install FastAPI with standard deps

```sh
uv add "fastapi[standard]"
```

If we don't need standard deps

```sh
uv add fastapi
```

## Web Server Gateway Interface

Web Server Gateway Interface (WSGI) is a synchronous Python standard that defines a uniform interface between web servers and Python web applications or frameworks. It allows different web servers (like Nginx or Apache) to communicate with different Python frameworks (Django or Flask) without needing custom integration code.

## Asynchronous Server Gateway Interface

An Asynchronous Server Gateway Interface (ASGI) server is a Python tool that bridges the gap between your web server (Nginx) and your web application (FastAPI). Unlike older standards, it supports asynchronous processing, allowing applications to handle thousands of concurrent connections and real-time features like WebSockets.

## Uvicorn

Uvicorn is a lightning-fast, ASGI web server implementation for Python. It is the standard server used to run modern Python web frameworks like FastAPI and Starlette.

## Import from files

In Python, an empty `__init__.py` file serves as a special structural marker. It explicitly transforms a regular directory on your computer into an importable Python Package.

> Modern Python (version 3.3+) supports folder imports without `__init__.py` via "Namespace Packages", leaving an empty `__init__.py` in your directories is still highly recommended.

## pycache directory

The `__pycache__` directory is created automatically to store compiled bytecode files

## pyproject.toml

`pyproject.toml` is similar to node's `package.json`.
It is a single configuration file that manages your project's metadata, dependencies, scripts, and build settings. Instead of using JSON, it uses **TOML** (Tom's Obvious, Minimal Language), which is much easier to read and write because it allows comments and doesn't care about trailing commas.
