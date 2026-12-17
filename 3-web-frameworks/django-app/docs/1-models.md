# Field Types

Each attribute represents a database field

> Below are list of all field types along with their **required** options

## Text fields

1. `CharField()` represents a character field:
   - `max_length` is maximum length of characters
2. `TextField()` has no character limit in database
3. `EmailField()` is a `CharField()` that automatically validates Email
4. `SlugField()` is URL friendly strings containing letters, numbers and hyphen `-`

## Number Fields

5. `IntegerField()` is used for whole numbers
6. `DecimalField()` is used for floating numbers (financial precision):
   - `max_digits` for total digits allowed
   - `decimal_places` for precision after decimal point
7. `FloatFields()` for approximate precisions

## Date and Time Fields

8. `DateTimeField()` for combined date and timestamp
   - `auto_now_add=True` autosets value to current date and time of object creation
   - `auto_now=True` auto-updates field to current date and time when called `save()`
9. `DateField()` for only date
   - `auto_now_add=True` autosets value to current date and time of object creation
   - `auto_now=True` auto-updates field to current date and time when called `save()`

> `auto_now` does not automatically update timestamps when using `QuerySet.update()`

## File and Image

10. `FileField()` for uploading files
11. `ImageField()` for image uploads
12. `BooleanField()` for boolean values

# Field Options

Field options are the options that you pass to Field types

> Field options described above are mandatory. Field options common to all field types are listed below

These options can be passed to any field types

- `null=True` allows database to store `NULL` values at database level (default=`False`)
- `blank=True` allow empty fields `""` at validation level (default=`False`)
- `default` sets a defalt value to the field if none is provided
- `unique=True` forces every entry in database to be unique
- `db_index=True` creates database index for the column
- `choices=...` restricts field to a set of pre-defined choices **tuple**

> If you want text field to be optional, use `blank=True` instead of `null=True` (`blank=False` as default will prevent saving column as `NULL`)

# Abstract Classess

DJango also provides some built-in abstract classess

## Authentication

1. `AbstractUser`: Includes everything the standard Django user has (11 default fields like `username`, `email`, `first_name`, `last_name`, `password`, `is_staff`, etc.). You use this if you like Django's default authentication but just want to add extra fields like `bio` or `profile_picture`.

2. `AbstractBaseUser`: A bare-bones, ultra-minimal class. It only comes with 3 fields: `id`, `password`, and `last_login`. You inherit from this if you want to completely throw away Django's default setup—for example, if you want users to log in strictly using a `phone_number` instead of a `username`

## Permission Mixins

Mixins are abstract classes designed to inject specific features into other models.

1. `PermissionsMixin`: This is a built-in abstract model containing fields like `is_superuser`, `groups`, and `user_permissions`. If you build a user from scratch using `AbstractBaseUser`, you also inherit from `PermissionsMixin` so your model gets Django’s entire admin group-and-permission architecture for free.

## Foreign Relations

| Relationship Type               | Raw SQL                                                          | Django ORM                  |
| ------------------------------- | ---------------------------------------------------------------- | --------------------------- |
| Many-to-One / One-to-Many       | Standard Foreign Key Column                                      | `models.ForeignKey()`       |
| One-to-One                      | Foreign Key + a UNIQUE constraint on that column                 | `models.OneToOneField()`    |
| Many-to-Many                    | Two Foreign Keys inside a separate intermediary (junction) table | `models.ManyToManyField()`  |
| Self-Referential (Hierarchical) | Foreign Key pointing back to the same table's primary key        | `models.ForeignKey('self')` |

## Notes

1. Never use `datetime.now()`. Use `from django.utils import timezone` which automatically guarantees timezone-aware objects matching your settings

## Default Tables

Django looks `INSTALLED_APPS` list setting to set up all tables in database

### Authentication System tables start with `auth_`

1. `auth_user`: The default base table where Django stores user accounts (usernames, hashed passwords, emails, staff status)

   > If you built a custom User model, this default table will sit empty if you configure Django to point to your custom user table.

2. `auth_group`: Stores user categorization units (e.g., "Admins", "Editors", "Customers")

3. `auth_permission`: Stores discrete action strings tied to database tables (e.g., `can_add_user`, `can_delete_product`).

4. `auth_user_groups`, `auth_user_user_permissions` and `auth_group_permissions`: Pivot/through tables generated automatically to handle many-to-many database relationships. They track which permissions belong to which groups, and which groups/individual permissions belong to which users.

### Core engine Django tables start with `django_`

1. `django_migrations`: Critical. This table acts as a ledger recording every migration file that has successfully executed on your database. If you delete or break this data, Django loses track of your schema state and will crash the next time you try to modify fields.

2. `django_admin_log`: Keeps an audit log tracking actions taken inside the automated Django Admin portal dashboard (e.g., "User X updated Product Y at 12:00 PM").

3. `django_content_type`: An internal mapping layout that allows models to dynamically link directly to other tables outside of standard foreign keys (used extensively under the hood by the permissions engine).

4. `django_session`: Stores temporary server-side string keys tracking logged-in states or active shopping carts for web application clients.

### Database specific tables start with `sqlite_`

1. `sqlite_sequence`: An internal SQLite engine table. It keeps track of the highest auto-incrementing integer IDs assigned to your tables to ensure new primary keys are sequentially unique.

### Custom application tables have format `<app_name>_<model_name>`

1. E.g. `user_user`: This is your table. Django names database tables using an `<app_name>_<model_name>` standard syntax. Because your app name is user and your model class name is User, it mapped directly to user_user.

## Meta class properties

1. `unique_together` creates a composite unique constraint in your database. It ensures that all fields listed inside the tuple must have unique combination

2. `db_table` overides django default tablename syntax `appname_classname`

3. `managed` is set to `False` if you want to connect Django to existing, pre-made database table and you do not want Django to create, alter, or delete it via migrations.

4. `ordering` defines the default sorting order when you fetch objects from the database

5. `get_latest_by` specifies field name (date or datetime) to use by default when you call `MyModel.objects.latest()`

6. `constraints` is modern replacement for unique_together

7. `verbose_name` is a clean, human-readable singular name for the model used in the Django Admin eg. `verbose_name = "Exchange Rate"`

8. `abstract` is set to `True` if this model is just a blueprint container holding common fields meant to be inherited by other models and Django should never create an actual database table for this specific class.

> If a class inherits from `models.TextChoices` or `models.IntegerChoices`, it is an Enum

## Configure PostgreSQL

1. Create postgres user and database

```sql
CREATE DATABASE django_app OWNER 'django_user';

-- Recommended settings for Django
ALTER ROLE django_user SET client_encoding TO 'utf8';
ALTER ROLE django_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE django_user SET timezone TO 'UTC';
```

2. Install PostgreSQL driver

```sh
# modern (django 6)
uv add "psycopg[binary]"

# older
uv add psycopg2-binary
```

3. Add DATABASE_URL to `.env` file

```
DATABASE_URL=postgres://username:password@host:port/db_name
```

4. Update settings.py

```py
DATABASES = {
   'default': env.db(),
}
```
