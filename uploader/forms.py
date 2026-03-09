# uploader/forms.py
from django import forms

class UploadForm(forms.Form):
    file = forms.FileField()

    def clean_file(self):
        file = self.cleaned_data.get('file')
        # Validate extension
        valid_extensions = ['jpg', 'jpeg', 'png', 'gif']
        ext = file.name.split('.')[-1].lower()
        if ext not in valid_extensions:
            raise forms.ValidationError("Only image files (jpg, jpeg, png, gif) are allowed")

        # Validate size
        if file.size > 2 * 1024 * 1024:  # 2MB
            raise forms.ValidationError("File size must be less than 2MB")

        return file
