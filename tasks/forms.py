from django import forms
import os
from .models import Task

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True
    
    def value_from_datadict(self, data, files, name):
        """Handle multiple file uploads, return None if no files selected"""
        upload = files.getlist(name)
        if not upload:
            return None
        return upload

class MultipleFileField(forms.FileField):
    """Custom FileField that handles multiple files and doesn't error on empty uploads"""
    
    def to_python(self, data):
        """Override to handle None/empty data without validation errors"""
        if data in (None, '', [], ()):
            return None
        # For single file, convert to list
        if not isinstance(data, list):
            data = [data]
        return data
    
    def validate(self, value):
        """Override validation to allow empty values when not required"""
        if not value and not self.required:
            return
        if value:
            # Validate each file if present
            for file in value if isinstance(value, list) else [value]:
                super(forms.FileField, self).validate(file)

class TaskForm(forms.ModelForm):
    attachments = MultipleFileField(
        widget=MultipleFileInput(attrs={
            'multiple': True,
            'accept': 'image/*,.pdf,.doc,.docx'
        }), 
        required=False,
        label='المرفقات'
    )

    def clean_attachments(self):
        files = self.cleaned_data.get('attachments')
        
        # If no files uploaded, return None (valid since field is not required)
        if not files or files is None:
            return None
            
        # Ensure files is a list
        if not isinstance(files, list):
            files = [files]
            
        allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.pdf', '.doc', '.docx']
        
        for file in files:
            ext = os.path.splitext(file.name)[1].lower()
            if ext not in allowed_extensions:
                raise forms.ValidationError(f"نوع الملف غير مدعوم: {file.name}. المسموح: صور، PDF، Word.")
        return files

    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'priority', 'due_date']
        widgets = {
            'due_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
