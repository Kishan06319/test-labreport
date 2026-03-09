# projects/models.py
from django.db import models

class ProjectSubmission(models.Model):
    tu_reg_no = models.CharField(max_length=8, unique=True)
    email = models.EmailField()
    file = models.FileField(upload_to='projects/')

    def __str__(self):
        return f"{self.tu_reg_no} - {self.email}"
