# notes/models.py
from django.db import models
from django.core.exceptions import ValidationError

def validate_content_length(value):
    if len(value) < 10:
        raise ValidationError("Description must be at least 10 characters long.")

class Note(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField(validators=[validate_content_length])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# # notes/models.py
# from django.db import models

# class Note(models.Model):
#     title = models.CharField(max_length=100)
#     content = models.TextField()

#     def __str__(self):
#         return self.title
