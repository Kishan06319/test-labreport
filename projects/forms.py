# projects/forms.py
from django import forms
from .models import ProjectSubmission
import re

class ProjectForm(forms.ModelForm):
    class Meta:
        model = ProjectSubmission
        fields = ['tu_reg_no', 'email', 'file']

    def clean_tu_reg_no(self):
        tu_reg_no = self.cleaned_data.get('tu_reg_no')
        if not re.match(r'^\d{8}$', tu_reg_no):
            raise forms.ValidationError("TU Registration Number must be exactly 8 digits")
        return tu_reg_no

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if not file.name.endswith('.pdf'):
            raise forms.ValidationError("Only PDF files are allowed")
        if file.size > 5 * 1024 * 1024:  # 5MB
            raise forms.ValidationError("File size must be less than 5MB")
        return file
