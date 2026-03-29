from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid

class CustomUser(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role_choices = (
        ('CUSTOMER', 'Customer'),
        ('AFFILIATE', 'Affiliate'),
        ('ADMIN', 'Admin')
    )
    role = models.CharField(max_length=20, choices=role_choices, default='CUSTOMER')
    affiliate_code = models.CharField(max_length=50, blank=True, null=True, unique=True)

    def __str__(self):
        return f"{self.username} ({self.role})"
