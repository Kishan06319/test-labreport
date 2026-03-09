# students/views.py
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Student

""" def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            student = Student.objects.get(username=username, password=password)
            return redirect("dashboard")
        except Student.DoesNotExist:
            return HttpResponse("Invalid username/password - Kishan Khatiwada")

    return render(request, "students/login.html")

def dashboard(request):
    return HttpResponse("<h1>Welcome to Dashboard - Kishan Khatiwada</h1>")
 """

def student_list(request):
    students = Student.objects.all()
    return render(request, "students/student_list.html", {"students": students})