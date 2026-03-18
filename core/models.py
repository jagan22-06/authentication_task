from django.db import models
from django.contrib.auth.models import AbstractUser

from .constants import MALE, GENDER_CHOICES
from .managers import UserManager


class User(AbstractUser):

    username = None
    email = models.EmailField(unique=True)
    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        default=MALE
    )
    dob = models.DateField(
        null=True,
        blank=True
    )
    profile_picture = models.ImageField(
        upload_to="profile/",
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    class Meta:

        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['gender']),
            models.Index(fields=['created_at']),
        ]

    def __str__(self):
        return self.email