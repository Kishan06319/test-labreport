# uploader/views.py
from django.shortcuts import render
from django.http import HttpResponse
from django.conf import settings
from .forms import UploadForm
import os

def upload_file(request):
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = request.FILES['file']
            save_path = os.path.join(settings.MEDIA_ROOT, uploaded_file.name)
            with open(save_path, "wb+") as destination:
                for chunk in uploaded_file.chunks():
                    destination.write(chunk)
            return HttpResponse("File uploaded successfully - Kishan Khatiwada")
        else:
            return render(request, "uploader/upload.html", {"form": form})
    else:
        form = UploadForm()
    return render(request, "uploader/upload.html", {"form": form})
