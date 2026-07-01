from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE = (
        ("user", "User"),
        ("admin", "Admin"),
    )
    role = models.CharField(max_length=10, choices=ROLE, default="user")
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username
