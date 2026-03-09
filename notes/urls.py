# notes/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.note_list, name="note_list"),
    path("create/", views.note_create, name="note_create"),
    path("update/<int:pk>/", views.note_update, name="note_update"),
    path("delete/<int:pk>/", views.note_delete, name="note_delete"),
    path("search_insecure/", views.search_notes_insecure, name="search_notes_insecure"),
    path("search_secure/", views.search_notes_secure, name="search_notes_secure"),
]