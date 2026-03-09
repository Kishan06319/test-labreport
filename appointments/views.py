# appointments/views.py
from django.shortcuts import render
from django.http import HttpResponse
from .forms import AppointmentForm

def appointment_register(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse("Appointment registered successfully - Kishan Khatiwada")
        else:
            return render(request, "appointments/register.html", {"form": form})
    else:
        form = AppointmentForm()
    return render(request, "appointments/register.html", {"form": form})