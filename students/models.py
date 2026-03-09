# students/models.py
from django.db import models

class Student(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=50)   # Demo only, use hashing in real apps

    def __str__(self):
        return self.username
