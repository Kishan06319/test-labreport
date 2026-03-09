# accounts/views.py
from django.shortcuts import render
from django.http import HttpResponse
from .forms import UserAccountForm

def register_user(request):
    if request.method == "POST":
        form = UserAccountForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("User registered successfully - Kishan Khatiwada")
        else:
            return render(request, "accounts/register.html", {"form": form})
    else:
        form = UserAccountForm()
    return render(request, "accounts/register.html", {"form": form})
