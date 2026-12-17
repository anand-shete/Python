# Manual Routing

Manual routing maps **single URL pattern to a single view** function or class using `path()` or `re_path()`


```py
path(route, view, name=None, kwargs=None)
```

1. **route**: A plain string matching the URL path. To capture data from the URL, use `<type:variable_name>`
   Eg. `user/<int:pk>` matches `user/123` where
2. **view**: Target function or class handling the request
3. `name`: A unique identifier for the route. Used for **reverse URL matching** (dynamic URLs in templates and views)
4. `kwargs`: Dictionary of data to pass to the view function

```py
urlpatterns = [
    path("user/", view.user_list, name="list-user"),

    # python function view
    path("api/", view.function_view)

    # Below is the reason why routers were invented
    path("user/<uuid:user_id>", view.UserDetailViewSet.as_view({"get": "retrieve", "put": "update", "delete": "destroy"}), name="user-detail")
]
```

## Path Converters (`<type:variable>`) in route

Converters extract values directly from the URL path and pass them as keyword arguments to the view.

1. `int`: Matches non-negative numbers only (eg. `123`).
2. `str`: Matches any non-empty string, excluding the directory separator `/` (default if no type is specified).
3. `slug`: Matches ASCII letters, numbers, hyphens, and underscores (eg. `my-first-post`).
4. `uuid`: Matches a formatted UUID (e.g., `075194d3-6885-417e-a8a8-6c931e272f00`).
5. `path`: Matches any non-empty string, including the directory separator `/`.

## Critical Rules

1. For function views, pass function directly, but for class-based views, use `ClassView.as_view()` method
2. Regex routing needs `re_path()` instead of `path()`
3. When using DRF ViewSets, individual paths are skipped. Instead, a DefaultRouter() object is instantiated, and the ViewSet is hooked up via router.register(). The router automatically generates standard RESTful CRUD paths behind the scenes.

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

# 3. Include the router paths in urlpatterns

| URL Endpoint       | HTTP Method | ViewSet Method Triggered        | Description             | URL Name          |
| ------------------ | ----------- | ------------------------------- | ----------------------- | ----------------- |
| `/questions/`      | GET         | `list()`                        | Fetch all questions     | `question-list`   |
| `/questions/`      | POST        | `create()`                      | Create a new question   | `question-list`   |
| `/questions/<pk>/` | GET         | `retrieve()`                    | Fetch a single question | `question-detail` |
| `/questions/<pk>/` | PUT / PATCH | `update()` / `partial_update()` | Modify a question       | `question-detail` |
| `/questions/<pk>/` | DELETE      | `destroy()`                     | Delete a question       | `question-detail` |

##

- `SimpleRouter`: Generates only the standard CRUD endpoints (/questions/, /questions/<pk>/). If you visit the root URL (/), it returns a standard 404 Not Found page.
- `DefaultRouter`: Generates all standard CRUD endpoints plus a built-in API root view page. If you visit the root API URL in a web browser, it displays an interactive, clickable HTML dashboard showing hyperlinks to all available endpoints.

## Django URL substitution

When user vists `http://django.com/user/123`:

1. Django strips off the domain name and path: `http://django.com` + `/user/123`
2. Removes the leading of path and routes incoming request to `user/123`

## `APPEND_SLASH`

`APPEND_SLASH=True`(default) appends a trailing slash `/` at end of URL and redirects to it e.g. `user/123` becomes `user/123/`

When `APPEND_SLASH=True` is set, Django fix the URL by adding a slash and redirecting the client to `/user/` via an HTTP 301 or 302 Redirect. When a HTTP client receives a standard 301/302 redirect instruction, it **drops the POST data payload** and converts the subsequent request into a simple GET request to the new URL (`/user/`).

There are two fixes available:

1. Add the trailing slash to your client request (Recommended) so change address from `localhost:8000/user` to `localhost:8000/user/`
2. Set `APPEND_SLASH=False` but now, each and every request must match exact pattern and python will not auto add `/` to end
