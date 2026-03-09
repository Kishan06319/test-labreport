# projects/views.py
from django.shortcuts import render
from django.http import HttpResponse
from .forms import ProjectForm

def upload_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse("Project uploaded successfully - Kishan Khatiwada")
        else:
            return render(request, "projects/upload.html", {"form": form})
    else:
        form = ProjectForm()
    return render(request, "projects/upload.html", {"form": form})
