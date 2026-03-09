# accounts/forms.py
from django import forms
from .models import UserAccount
import re

class UserAccountForm(forms.ModelForm):
    class Meta:
        model = UserAccount
        fields = ['full_name', 'email', 'username', 'password']

    def clean_full_name(self):
        full_name = self.cleaned_data.get('full_name')
        if len(full_name) > 40:
            raise forms.ValidationError("Full name must be up to 40 characters")
        return full_name

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not re.match(r'^[A-Za-z]+\d+$', username):
            raise forms.ValidationError("Username must start with letters and end with numbers")
        return username

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if len(password) <= 8:
            raise forms.ValidationError("Password must be more than 8 characters")
        return password
