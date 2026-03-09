# lab10_project/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("students/", include("students.urls")), #qn 1 & 6.1
    path("patients/", include("patients.urls")), #qn 2
    path("accounts/", include("accounts.urls")), #qn 3
    path("uploader/", include("uploader.urls")), #qn 4
    path("projects/", include("projects.urls")), #qn 5
    path("notes/", include("notes.urls")), #qn 6
    path("appointments/", include("appointments.urls")), #qn 8
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 

