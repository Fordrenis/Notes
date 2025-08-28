from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    username = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()


class Note(models.Model):
    Text = models.TextField(max_length=300)
    User = models.ForeignKey(User, on_delete=models.CASCADE)


