from django.contrib.auth.models import AbstractUser
from django.db import models



ROLE_CHOICES = (
    ('student', 'Student'),
    ('parent', 'Parent'),
    ('teacher', 'Teacher'),
)


class User(AbstractUser):
    role = models.CharField(max_length=50,blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    parent_email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.username



