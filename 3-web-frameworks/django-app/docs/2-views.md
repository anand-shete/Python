Details of views are inside [User app Views](../user/views.py)

# View Classess and Functions

| #   | Name                             | Modern Usage         |
| --- | -------------------------------- | -------------------- |
| 1.  | Django Function Based Views      | High (Template apps) |
| 2.  | Django Class Based Views         | Low                  |
| 3.  | Django Generic Class Based Views | Low                  |
| 4.  | DRF Function Based Views         | Medium               |
| 5.  | DRF Class Based Views            | Medium               |
| 6.  | DRF Generic `APIView`            | Low                  |
| 7.  | DRF Concrete View Classes        | High (REST APIs)     |
| 8.  | DRF `ViewSet` and `ModelViewSet` | High (REST APIs)     |

> Django Function Based Views (1), Class Based Views (2), Django Rest Framework `@api_view` (4) and Django Rest Framework `APIView` (5) have no built-in properties

> Others have built in properties such as `queryset`, `serializer_class`, etc.

> You need to add `.as_view()` to your url routes for all types of views except Function Based views and ViewSet (1, 4 and 8)

## Special Methods

`ViewSet`/`ModelViewSet` has following functions instead of typical GET, POST, etc.

- GET triggers `list()` → named `basename-list`
- POST triggers `create()` → named `basename-list`
- GET triggers `retrieve()` → named `basename-detail`
- PUT triggers `update()` → named `basename-detail`
- PATCH triggers `partial_update()` → named `basename-detail`
- DELETE triggers `destroy()` → named `basename-detail`

> If you don't provide `basename` option, DRF will automatically generate one for you based on the ViewSet's `queryset` attribute (usually the name of the database model).

## Class Properties

| Property              | Description                                                                                                                           |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| `queryset`            | The database query that fetches the objects                                                                                           |
| `serializer_class`    | The serializer used to validate input data and format output JSON                                                                     |
| `permission_classes`  | List of permission rules required to access the view                                                                                  |
| `lookup_field`        | The database field used to look up a single object instance (defaults to `pk`)                                                        |
| `lookup_url_kwarg`    | Actual name of variable used in `urls.py` (defaults to same value as `lookup_field`)                                                  |
| `model`               | The model this view interacts with. Shortcut for `queryset = Model.objects.all()`                                                     |
| `template_name`       | The path to the HTML file you want to render                                                                                          |
| `context_object_name` | Clarifies the variable name used inside your HTML template. (Defaults to `object_list` for `ListView` and `object` for `DetailView`). |

## DRF Methods

You override these built-in methods when you need to dynamically inject custom logic (like tying a created post to the logged-in user).

| Function                           | Description                                                                                                                                                                     |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `get_queryset(self)`               | Dynamic replacement for the queryset attribute. Use this to filter data based on the logged-in user or URL parameters.                                                          |
| `get_serializer_class(self)`       | Dynamic replacement for serializer_class. Use this to return different serializers for different actions (e.g., a detailed serializer for retrieve, but a simple one for list). |
| `perform_create(self, serializer)` | Hook called right before saving a new object to the database. Excellent for auto-assigning fields.                                                                              |

## Django Template Views Methods (Generic CBVs)

| Function                           | Description                                                                                                     |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| `get_context_data(self, **kwargs)` | Used to pass extra, non-model variables down into your HTML template (like a page title or sidebar statistics). |

## View Return Types

### Django (1,2,3)

1. `render(request, 'template.html', context)`: Looks for an HTML file, injects data into it, and sends a finished webpage back to the user.

2. `HttpResponse("Plain Text or HTML String")`: Send a raw string back directly to the browser without using a template file.

3. `JsonResponse({'status': 'success'})`: Takes a Python dictionary and turns it into a raw JSON string so a mobile app or frontend framework (like React) can read it.

4. `redirect('url_name')`: Redict browser to a different web page.

### Django Rest Framework

1. `Response`: If you visit a DRF URL using an API client (like Postman or a React app), it returns clean JSON data. If you visit that same URL using a web browser, it automatically turns into that beautiful, interactive, clickable HTML dashboard dashboard.


## Setup Template