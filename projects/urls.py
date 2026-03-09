# projects/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("upload/", views.upload_project, name="upload_project"),
]
