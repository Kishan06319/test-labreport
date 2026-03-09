# appointments/forms.py
from django import forms
from .models import Appointment
from django.utils import timezone
import re
import datetime

class AppointmentForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Appointment
        fields = ['name', 'gender', 'hobbies', 'appointment_datetime', 'country', 'resume', 'email', 'phone', 'password']

        widgets = {
            'password': forms.PasswordInput(),
        }

    def clean_appointment_datetime(self):
        appointment_datetime = self.cleaned_data.get('appointment_datetime')
        if appointment_datetime < timezone.now():
            raise forms.ValidationError("Appointment date cannot be in the past")
        return appointment_datetime


    def clean_resume(self):
        resume = self.cleaned_data.get('resume')
        valid_extensions = ['pdf', 'doc', 'docx', 'jpg', 'jpeg', 'png']
        ext = resume.name.split('.')[-1].lower()
        if ext not in valid_extensions:
            raise forms.ValidationError("Resume must be pdf, doc, docx, or image")
        if resume.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Resume size must be less than 2MB")
        return resume

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if not re.match(r'^(9\d{9}|01\d{7})$', phone):
            raise forms.ValidationError("Phone number must be valid (9********* or 01*******)")
        return phone

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if len(password) < 8 or not re.search(r'[a-z]', password) or not re.search(r'[A-Z]', password) or not re.search(r'[0-9]', password) or not re.search(r'[^A-Za-z0-9]', password):
            raise forms.ValidationError("Password must be at least 8 characters long with lowercase, uppercase, number, and symbol")
        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Passwords do not match")