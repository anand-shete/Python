from django.urls import path
from . import views

urlpatterns = [
    path("signup", views.user_manage, name='user-create'),
    path("login", views.user_login, name="user-login"),
    # path("<uuid:pk>", views.user_manage, name='user-read-update-delete')
]
