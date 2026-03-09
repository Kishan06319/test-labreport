# patients/views.py
from django.shortcuts import render
from django.http import HttpResponse
from .forms import PatientForm

def patient_register(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Patient registered successfully - Kishan Khatiwada")
        else:
            return render(request, "patients/register.html", {"form": form})
    else:
        form = PatientForm()
    return render(request, "patients/register.html", {"form": form})
