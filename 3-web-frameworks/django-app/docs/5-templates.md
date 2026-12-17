## Setup Django Template

`settings.py` configurations

```py

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]
```

1. `BACKEND`: Template Engine (default is `DjangoTemplates`)
2. `DIRS`: List of directory paths where Django looks for templates in addition to `app_name/templates/` (default `[]` )
3. `APP_DIRS`: Whether the engine should look for `app_name/templates/` (default `False`)
4. `OPTIONS` are global variables and injectors

> To avoid template name collisions across different apps, always namespace your app templates by creating a subfolder matching the app name e.g. `blog/templates/blog/index.html`

## Django Template Search Order

1. Check `DIRS` first
2. Check `APP_DIRS`
3. If no match, raise `TemplateDoesNotExist` exception

## 4 Core Construct

| Construct | Syntax              | Description                                                  |
| --------- | ------------------- | ------------------------------------------------------------ |
| Variables | `{{ variable }}`    | Outputs the value of a variable from the view's context      |
| Tags      | `{% tag %}`         | Controls logic (loops, if statements) and template structure |
| Filters   | `{{ var\|filter }}` | Modifies how a variable is displayed before rendering        |
| Comments  | `{# comment #}`     | Ignored completely by Django; never sent to the browser      |

## Variables

Django uses a single dot-lookup syntax for dictionaries, object attributes, methods, and list indices.

```html
<!-- Dictionary key, object attribute, or method (no parentheses!) -->
<h1>{{ user.username }}</h1>

<!-- List index -->
<p>First item: {{ items.0 }}</p>
```

> You cannot pass arguments to methods inside templates (e.g., `{{ user.get_name() }}` will throw a syntax error)

## Tags

Tags provide programming logic. Most block tags require a closing tag

### if, elif, else

```html
{% if user.is_authenticated %}
<p>Welcome back, {{ user.username }}!</p>
{% elif user.is_staff %}
<p>Admin access</p>
{% else %}
<p><a href="{% url 'login' %}">Log in</a></p>
{% endif %}
```

### Loops `for`

Django Template language includes a built-in `{% empty %}` fallback when a list is blank, plus a handy `forloop` counter variable

```html
<ul>
  {% for product in products %}
  <li>{{ forloop.counter }}. {{ product.name }} - ₹{{ product.price }}</li>
  {% empty %}
  <li>No products available right now.</li>
  {% endfor %}
</ul>
```

> `forloop.counter` (1-indexed), `forloop.counter0` (0-indexed), `forloop.first` (True on first item), `forloop.last` (True on last item)

### URLs, Static Files, and Security

Never hardcode URLs or file paths; always use these built-in tags

```html
<!-- Load static files (CSS, JS, images) at the top of the file -->
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}" />

<!-- Reverse URL by its 'name' in urls.py -->
<!-- you need app 'blog' having name 'post_detail' in as name option -->
<a href="{% url 'blog:post_detail' post.id %}">Read More</a>

<!-- Required inside every POST form for security -->
<form method="post">
  {% csrf_token %}
  <button type="submit">Submit</button>
</form>
```

## Template Inheritance

Instead of repeating your `<head>`, `<nav>`, and `<footer>` across every page, create a parent template and override specific sections in child templates.

Parent template `base.html`

```html
<!DOCTYPE html>
<html>
  <head>
    <title>{% block title %}My Site{% endblock %}</title>
  </head>
  <body>
    <nav>My Navbar</nav>

    <main>{% block content %}{% endblock %}</main>
  </body>
</html>
```

Child template

```html
<!-- define the child relationship with parent template -->
{% extends "base.html" %}

<!-- replace the block title of parent -->
{% block title %}Home - My Site{% endblock %}

<!-- replace block content with following -->
{% block content %}

<h1>Welcome to the Homepage</h1>

<!-- add a component inside current page -->
{% include "partials/newsletter_signup.html" %} {% endblock %}
```

> `{% include "file.html" %}` is used to drop reusable UI snippets (like cards, modals, or navbars) anywhere.

### 3 Rules to Link Parent and Child

- **Put `{% extends %}` at line 1**: It must be the absolute first tag in the child template (nothing can come before it, not even HTML comments).
- **Use the template path relative to your `templates/` folder**: For example, `{% extends "base.html" %}` or `{% extends "blog/base_blog.html" %}`.
- **Match the block names**: Anything in the child must live inside a `{% block name %}` that exists in the parent, otherwise Django ignores it.

## Filters

Filters transform data right before it hits the screen. They follow format `{{variable | filter}}`

### Defaults

`{{ bio|default:"No bio provided." }}` Show fallback if variable is empty/False

### Dates

`{{ post.created_at|date:"d M Y" }}` Format Python `datetime` objects, eg. 17 Dec 2026

### Text Formatting

`{{ title|title }}`, `{{ code|upper }}`, `{{ slug|lower }}`

### Truncating

`{{ body|truncatewords:30 }}` or `{{ body|truncatechars:100 }}`

### Line Breaks

`{{ comment|linebreaks }}` Convert `\n` into HTML `<p>` and `<br>` tags

### Lists & Counts

`{{ items|length }}` Returns total count
`{{ tags|join:", " }}` Turns a list into a comma-separated string

### HTML Safety

`{{ rich_html_content|safe }}` Tells Django to render raw HTML instead of escaping `<` and `>`. Only use on trusted data!

> You can chain them together e.g. `{{ text|lower|truncatewords:10 }}`

### Two Golden Rules to Avoid Frustration

1. **No raw Python execution**: You cannot write `{{ x + 1 }}` or `{% if list[0] == 'a' %}`. Keep heavy logic, math, and data filtering in your Python `views.py` or `models.py`, and pass clean variables to the template.

2. **Whitespace matters in tags**: Always write `{% if a == b %}` with spaces around `==`. Writing `{% if a==b %}` will cause a `TemplateSyntaxError`.
