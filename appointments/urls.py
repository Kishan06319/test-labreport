# appointments/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.appointment_register, name="appointment_register"),
]