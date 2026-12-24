# Routing

Django routing (URL dispatcher) maps incoming HTTP request URLs to specific view functions or classes using `urls.py` files

## Types of Routing

1. **Manual routing** requires you to explicitly define every URL path and map each HTTP method (`GET`, `POST`, `PUT`, `DELETE`) to a view function by hand

2. **Automated routing** uses a router to inspect your `ViewSet` and auto-generate all those standard CRUD URLs for you.

# Manual Routing

Manual routing maps **single URL pattern to a single view** function or class using `path()` or `re_path()`

```py
path(route, view, name=None, kwargs=None)
```

1. **route**: A plain string matching the URL path. To capture data from the URL, use `<type:variable_name>`
   Eg. `user/<int:pk>` matches `user/123` where
2. **view**: Target function or class handling the request
3. `name`: A unique identifier for the route for **reverse URL matching** (dynamic URLs in templates and views)
4. `kwargs`: Dictionary of data to pass to the view function

```py
urlpatterns = [
    # url (router) matching
    path("user/<uuid:pk>", view.user_list, name="list-user"),

    # 8. DRF `ViewSet` and `ModelViewSet`
    path("user/<uuid:user_id>", view.UserDetailViewSet.as_view({"get": "retrieve", "put": "update", "delete": "destroy"}), name="user-detail")
]
```

## Path Converters

Path converters `<type:variable>` capture dynamic values from a URL and pass them as arguments into your view function.

- **`type` (Filter):** Tells Django what kind of data to expect (like a number or text). If the URL doesn't match this type, Django returns a `404 Not Found`.
- **`variable` (The Name):** The variable name passed into your view function (e.g., `pk`, `user_id`, `slug`). You can name this whatever you want, as long as it matches your view's parameter name.

### Example

```python
# urls.py
path("posts/<int:pk>/", views.post_detail)

# views.py
def post_detail(request, pk):  # 'pk' matches the variable name in the URL
```

### Built-in Types

1. `int`: Matches non-negative numbers only (eg. `123`).
2. `str`: Matches any non-empty string, excluding the directory separator `/` (default if no type is specified).
3. `slug`: Matches ASCII letters, numbers, hyphens, and underscores (eg. `my-first-post`).
4. `uuid`: Matches a formatted UUID (e.g., `075194d3-6885-417e-a8a8-6c931e272f00`).
5. `path`: Matches any non-empty string, including the directory separator `/`.

> `pk` (Primary Key) is not a special path converter type. It is just the variable name developers use by convention. In `<int:pk>`, `int` is the type, and `pk` is the variable name passed to your view.

# Automated Routing

Automated Routing dynamically **generates a set of 5 to 6 RESTful CRUD URL paths** behind the scenes.

> You need `ViewSets`/`ModelViewSets` view class for automated routing

```py
router = DefaultRouter()

# DRF checks which methods are implemented inside QuestionViewSet class and automatically creates route
router.register(r"questions", views.QuestionViewSet, basename="question")

urlpatterns = [
    path("", include(router.urls)),
]
```

1. `prefix` (Required): URL prefix to use for this set of routes (eg. `r"questions"` turns into `/questions/`). Developers use the Python raw string literal prefix `r` as a best practice to avoid string escape bugs
2. `viewset` (Required): ViewSet class handling the logic (eg. `views.QuestionViewSet`)
3. `basename` (Optional but recommended): Base string to use for the auto-generated URL names. If you omit it, DRF infers it from the model name inside the ViewSet.

### Include the router paths in urlpatterns

| URL Endpoint       | HTTP Method | ViewSet Method Triggered        | Description             | URL Name (e.g.)   |
| ------------------ | ----------- | ------------------------------- | ----------------------- | ----------------- |
| `/questions/`      | GET         | `list()`                        | Fetch all questions     | `question-list`   |
| `/questions/`      | POST        | `create()`                      | Create a new question   | `question-list`   |
| `/questions/<pk>/` | GET         | `retrieve()`                    | Fetch a single question | `question-detail` |
| `/questions/<pk>/` | PUT / PATCH | `update()` / `partial_update()` | Modify a question       | `question-detail` |
| `/questions/<pk>/` | DELETE      | `destroy()`                     | Delete a question       | `question-detail` |

##

- `SimpleRouter`: Generates only the standard CRUD endpoints (/questions/, /questions/<pk>/). If you visit the root URL (/), it returns a standard 404 Not Found page.
- `DefaultRouter`: Generates all standard CRUD endpoints plus a built-in API root view page. If you visit the root API URL in a web browser, it displays an interactive, clickable HTML dashboard showing hyperlinks to all available endpoints.

## Critical Rules

1. For function views, pass function directly, but for class-based views, use `ClassView.as_view()` method
2. Regex routing needs `re_path()` instead of `path()`
3. When using DRF ViewSets, individual paths are skipped. Instead, a `DefaultRouter()` object is instantiated, and the `ViewSet` is hooked up via `router.register().` The router automatically generates standard RESTful CRUD paths behind the scenes.

## URL substitution in Django

When user vists `http://django.com/user/123`

1. Django strips off the **domain name** (`http://django.com`) + **path** (`/user/123`)
2. Removes the leading slash `/` of path and routes incoming request to `user/123`

## `APPEND_SLASH = True` (Default) & The `POST` Data Trap

By default, if a URL doesn't match and lacks a trailing `/`, Django adds `/` and sends an HTTP redirect (`301`) to the new URL (`/user` → `/user/`). and drops the POST payload.

When an HTTP client follows a redirect, it **drops the `POST` request body (your data)** and turns it into a `GET` request.

There are two fixes available:

1. **Include the trailing slash on the frontend/client (Most Recommended):** Keep `APPEND_SLASH=True` and send requests to `localhost:8000/user/` instead of `localhost:8000/user`. This matches Django and DRF defaults.
2. **Disable trailing slashes on the backend (Alternative):** Set `APPEND_SLASH=False` in `settings.py` (and `DefaultRouter(trailing_slash=False)` in DRF) so URLs don't require a `/` at the end—though every URL must now match your routes strictly.
