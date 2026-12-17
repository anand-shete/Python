# Serialization

Serialization is the process of converting complex data (like Django model instances or querysets) into native Python datatypes (like dictionaries or lists) that can then be easily rendered into JSON, XML, or other content types.

# De-serialiaztion

De-serialiaztion takes incoming data (e.g., a JSON payload from a frontend application), validates it, and converts it back into complex Python data types or database records.

However, how you implement them changes drastically. For views 1 to 5, you must manually instantiate, validate, and pass data to the serializer. For views 6 to 8, Django REST Framework (DRF) abstracts that work away, handling the instantiation and response generation automatically behind the scenes.

How to use Serializers across all 8 View Types

## Group A: Explicit Manual Serialization (Views 1–5)

For pure Django views or basic Class/Function views, you have to write the processing pipeline yourself.

### 4. DRF Function Based Views

```py
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def question_api_view(request):
    questions = Question.objects.all()
    serializer = QuestionSerializer(questions, many=True)
    return Response(serializer.data) # Returns native DRF Response
```

### 5. DRF Class Based Views (APIView)

You explicitly invoke the serializer inside the target HTTP method block (e.g., `get()` or `post()`).

## Group B: Implicit Automatic Serialization (Views 6–8)

For these views, you don't call the serializer manually. You simply declare the serializer_class attribute at the top of your class wrapper, and DRF takes care of the execution lifecycle.

### 6. DRF Generic APIView

### 7. DRF Concrete View Classes (e.g., ListCreateAPIView)

### 8. DRF ViewSet and ModelViewSet

```py
from rest_framework import generics
from .models import Question
from .serializers import QuestionSerializer

# Works exactly like this for methods #6, #7, and #8
class QuestionListCreateAPIView(generics.ListCreateAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer # Fully automated conversion
```

## DRF Serializer functions

The following functions are used on the Serializer class e.g. `QuestionSerializer`

1. `QuestionSerializer(intance=quiz)` lets you access `self.instance`

## Serializer Fields

Serializer Fields checks if the incoming data is of the correct type (e.g., ensuring a string isn't sent to an integer field) and converts database types into clean JSON data types (and vice-versa).

`serializers.CharField()`

Handles standard text strings. (Maps to text inputs, names, descriptions).

- `max_length`: Maximum allowed text length for field
- `min_length`: Minimum allowed text length for field
- `allow_blank=True`: Allow passing empty string to this field

### 1. Text & String Fields

- `serializers.CharField()`: Handles standard text strings. (Maps to text inputs, names, descriptions).
  Common parameters: `max_length`, `min_length`, `allow_blank=True`

- `serializers.EmailField()`: Handles text, but automatically validates that it follows a proper `user@example.com` format.
- `serializers.URLField()`: Handles Text, but ensures it is a valid website URL link.

### 2. Numeric Fields

- `serializers.IntegerField()`: Handles Whole numbers (e.g., IDs, quantities, counts).
- `serializers.DecimalField()`: Handles Exact fixed-point numbers. Always used for money/prices to avoid rounding errors.
  Mandatory parameters: `max_digits` (total numbers allowed) and `decimal_places` (numbers after the dot).

- `serializers.FloatField()`: Handles Floating-point numbers used for scientific or imprecise fractions.

### 3. Date & Time Fields

- `serializers.DateTimeField()`: Handles Complete timestamps (date + time). It automatically formats dates into standard ISO-8601 strings (like `2026-10-24T14:19:00Z`).
- `serializers.DateField()`: Handles Just the calendar date (Year-Month-Day).

### 4. Boolean & Choice Fields

- `serializers.BooleanField()`: Handles True/False flags (e.g., `is_active`, `is_published`).
- `serializers.ChoiceField()`: Handles Text fields that must match a strict set of pre-defined options.
  Mandatory parameter: `choices` (e.g., `choices=['draft', 'published', 'archived']`).

### 3 Arguments on All Fields

No matter which field type you pick above, you can pass these parameters to customize how they act:

1. `read_only=True`
   This field will be included when sending data out to the user, but ignored if the user tries to send it in via a POST/PUT request. Great for things like auto-generated IDs or timestamps.
2. `write_only=True`
   The exact opposite. The user must send it in, but it will never be leaked out in the JSON response. Essential for passwords.
3. `required=False`
   Makes the field optional when a user creates or updates a record.
