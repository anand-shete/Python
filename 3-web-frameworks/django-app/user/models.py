import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator


class User(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(max_length=100, unique=True)
    age = models.IntegerField(validators=[MinValueValidator(1)], null=False, blank=True)

    # password is automatically handled by AbstractUser

    class Meta:
        db_table = "user"


# class Choice(models.Model):
#     """
#     To create a foreign key, only add it to the **many** side of relation
#     """

#     question = models.ForeignKey(Question, on_delete=models.CASCADE)
#     choice_text = models.CharField(max_length=200)
#     votes = models.IntegerField(default=0)

#     def __str__(self) -> str:
#         return self.choice_text
