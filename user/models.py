from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class User(AbstractUser):
    class Roles(models.TextChoices):
        WAITER = "WAITER", "Waiter"
        ADMIN = "ADMIN", "Admin"

    role = models.CharField(max_length=10, choices=Roles.choices, default=Roles.WAITER)
    # phone = models.CharField(max_length=20, blank=True, null=True)
    # address = models.CharField(max_length=255, blank=True, null=True)
    # bio = models.TextField(blank=True, null=True)

    def is_admin(self):
        return self.role == self.Roles.ADMIN

    def is_waiter(self):
        return self.role == self.Roles.WAITER

