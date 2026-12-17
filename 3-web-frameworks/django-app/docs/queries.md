Models and all database query functions (the ORM) belong strictly to core Django, not Django REST Framework (DRF). DRF sits on top of Django to serialize those model instances into JSON and handle API views, so you will use the exact same Django ORM queries inside your DRF views and serializers.
Here is a categorized list of the most frequently used Django ORM functions you will need in real-world projects.

### Retrieving Data (Read)

These are the methods you will use daily in your GET API endpoints.

- `Model.objects.all()`: Fetches all records from the database table as a QuerySet.
- `Model.objects.get(id=1)`: Fetches a single object matching the condition. (Warning: Throws a `DoesNotExist` or `MultipleObjectsReturned` error if it doesn't find an exact match of 1).
- `Model.objects.filter(status='active')`: Returns a QuerySet of all records matching the conditions. Returns an empty QuerySet `[]` if none match (safe to use).
- `Model.objects.exclude(status='banned')`: Returns all records except those matching the conditions.
- `Model.objects.first()` / `.last()`: Safely returns the first or last object in a QuerySet, or `None` if it is empty.
- `Model.objects.exists()`: Returns `True` or `False` depending on whether the query has any results. Much faster than checking `if len(queryset) > 0:`.
- `Model.objects.count()`: Returns the integer count of matching rows directly from the database.

### Creating, Updating & Deleting (Write)

You will use these in `POST`, `PUT`/`PATCH`, and `DELETE` endpoints (often behind the scenes inside DRF serializers).

- `Model.objects.create(name="Alex", age=23)`: Creates and saves a new record in the database in a single step.
- `obj.save()`: Saves changes made to an existing model instance in Python memory to the database.
- `Model.objects.filter(...).update(is_active=False)`: Updates multiple rows at once directly in SQL without loading them into Python memory first.
- `Model.objects.get_or_create(email="a@b.com", defaults={'name': 'Alex'})`: Looks up an object; if it doesn't exist, it creates it using the defaults dictionary. Returns a tuple: `(object, created_boolean)`.
- `Model.objects.update_or_create(...)`: Updates the object if found, or creates a new one if not.
- `obj.delete()` / `QuerySet.delete()`: Deletes a single instance or an entire filtered batch from the database.

### Field Lookups (The Double Underscore `__`)

Inside `.filter()`, `.exclude()`, and `.get()`, you use double underscores to write SQL `WHERE` conditions:

- **Text matching** `name__icontains="raj"` (case-insensitive `LIKE`), `name__istartswith="a"`, `email__iexact="test@gmail.com"`.
- **Comparisons**
  `age__gt=18` (greater than), `age__gte=18` (greater than or equal), `price__lt=500` (less than), `price__lte=500`.
- **Lists & Nulls**
  `id__in=[1, 2, 5]`, `deleted_at__isnull=True`.
- **Dates**
  `created_at__date="2026-11-23"`, `created_at__year=2026`.
- **Relationships**
  `author__name="Chetan"` (traverses a `ForeignKey` to filter by a field on the related table).

### Ordering, Slicing & Limiting

- `.order_by('-created_at')`: Sorts results. Use `-` for descending order (newest first) and no prefix for ascending.
- **Slicing** (`[:10]`, `[10:20]`): Uses standard Python list slicing to apply SQL `LIMIT` and `OFFSET` (e.g., `Post.objects.all()[:5]` gets the top 5).
- `.distinct()`: Removes duplicate rows from the results.

### Performance Optimization (Crucial for DRF!)

When building APIs in DRF, returning nested JSON objects often causes the **N+1 Query Problem** (making 100 separate database hits for a list of 100 items). Always chain these onto your QuerySets when serializing related data:

- `.select_related('author')`: Used for `ForeignKey` and `OneToOneField`. Performs a `SQL JOIN` to fetch the related object in the same query.
- `.prefetch_related('tags')`: Used for `ManyToManyField` and reverse `ForeignKey` relationships. Fetches related objects in a separate query and joins them in Python.
- `.only('id', 'title')` / `.defer('heavy_description')`: Tells Django to only fetch specific columns from the database rather than `SELECT *`.

### Aggregations & Complex Queries

For analytics endpoints, dashboards, or advanced search bars:

- `from django.db.models import Q`: Lets you write `OR` and `NOT` logic inside filters

  ```py
  User.objects.filter(Q(role='admin') | Q(is_superuser=True))
  ```

- `from django.db.models import F`
  Lets you reference a field's value directly in SQL without pulling it into Python (prevents race conditions)

  ```py
  Product.objects.filter(id=1).update(stock=F('stock') - 1)
  ```

- `.annotate(post_count=Count('posts'))`
  Adds a calculated field to each object in the QuerySet (e.g., attaching the number of posts to every user).
- `.aggregate(Avg('price'), Sum('price'))`
  Calculates a single summary value across the entire QuerySet and returns a dictionary.

### How DRF connects to these

In DRF, you will rarely write `.create()` or `.save()` manually inside your views—DRF's `ModelSerializer` calls them automatically when you run `serializer.save()`. However, you will write `.filter()`, `.select_related()`, `.prefetch_related()`, and `Q()` objects constantly inside your DRF ViewSet's `get_queryset()` method to control what data each API endpoint returns.
