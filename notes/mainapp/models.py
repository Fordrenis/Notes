from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    pass

    def create_user(self, username, first_name, second_name, email, password):
        self.username = username
        self.first_name = first_name
        self.last_name = second_name
        self.email = email
        self.set_password(password)
        self.save()

    def create_note(self, text):
        note = Note()
        note.Text = text
        note.User = self
        note.save()




class Note(models.Model):
    Text = models.TextField()
    User = models.ForeignKey(User, on_delete=models.CASCADE)

