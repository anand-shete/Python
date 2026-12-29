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

> `PermissionsMixin` is built into Django (`django.contrib.auth.models`) and is the standard way to add permissions when you create a custom user model from `AbstractBaseUser`

## Foreign Relations

| Relationship Type               | Raw SQL                                                          | Django ORM                  |
| ------------------------------- | ---------------------------------------------------------------- | --------------------------- |
| Many-to-One / One-to-Many       | Standard Foreign Key Column                                      | `models.ForeignKey()`       |
| One-to-One                      | Foreign Key + a UNIQUE constraint on that column                 | `models.OneToOneField()`    |
| Many-to-Many                    | Two Foreign Keys inside a separate intermediary (junction) table | `models.ManyToManyField()`  |
| Self-Referential (Hierarchical) | Foreign Key pointing back to the same table's primary key        | `models.ForeignKey('self')` |

## Notes

1. Never use `datetime.now()`. Use `from django.utils import timezone` which automatically guarantees timezone-aware objects matching your settings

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
