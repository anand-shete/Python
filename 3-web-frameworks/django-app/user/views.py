from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.shortcuts import redirect, render


User = get_user_model()

# 1. Django Function Based Views


def user_manage(request):
    print(f"request body", request)

    if request.method != "POST":
        return render(request, "user/signup.html")

    username = request.POST.get("username", "").strip()
    email = request.POST.get("email", "").strip().lower()
    password1 = request.POST.get("password1", "")
    password2 = request.POST.get("password2", "")
    age_raw = request.POST.get("age", "").strip()

    errors = []

    if not username:
        errors.append("Username is required.")
    elif User.objects.filter(username=username).exists():
        errors.append("This username is already taken.")

    if not email:
        errors.append("Email is required.")
    else:
        try:
            validate_email(email)
        except ValidationError:
            errors.append("Enter a valid email address.")
        else:
            if User.objects.filter(email=email).exists():
                errors.append("An account with this email already exists.")

    if password1 != password2:
        errors.append("Passwords do not match.")
    else:
        try:
            validate_password(password1, user=User(username=username, email=email))
        except ValidationError as e:
            errors.extend(e.messages)

    age = None
    if age_raw not in (None, ""):
        try:
            age = int(age_raw)
            if age < 1:
                raise ValueError
        except (ValueError, TypeError):
            errors.append("Age must be a positive whole number.")
            age = None

    if errors:
        for error in errors:
            messages.error(request, error)
        return render(request, "user/signup.html", status=400)

    User.objects.create_user(
        username=username, email=email, password=password1, age=age
    )
    messages.success(request, "Account created. Please sign in.")
    return redirect("user-login")


def user_login(request):
    if request.method == "GET":

        pass

    if request.method == "POST":
        print("Method:", request.method)
        print("Path:", request.path)
        print("Query params:", dict(request.GET))
        print("Form data:", dict(request.POST))
        print("Raw body:", request.body.decode("utf-8", errors="replace"))
        print("Headers:", dict(request.headers))
        print("Cookies:", request.COOKIES)
        print("User:", request.user)
        pass

    return render(request, "user/login.html")


# 7. DRF Concrete view classess
# class QuestionView5(generics.ListCreateAPIView):
#     """
#     DRF concrete view classes like `ListAPIView`, `RetrieveAPIView`, `ListCreateAPIView`, etc. are used
#     **Used when full automation given by Viewsets seems overkill**
#     """

#     queryset = Question.objects.all()
#     serializer_class = QuestionSerializer


# # 8. DRF ViewSet(base class) /ModelViewSet(automated)
# class QuestionView6(viewsets.ModelViewSet):
#     """
#     DRF ModelViewSet combines all CRUD operations into a single class
#     **Used with modern APIs to connect React, mobile apps and third party services**
#     """

#     queryset = Question.objects.all()
#     # serializer_class = QuestionSerializer(question)
