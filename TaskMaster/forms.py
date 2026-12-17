from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'note', 'due_date', 'priority']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'What needs doing?'}),
            'note': forms.Textarea(attrs={'placeholder': 'Optional note', 'rows': 2}),
            'due_date': forms.DateInput(attrs={'type': 'date'}),
            'priority': forms.Select(attrs={'class': 'priority-select'}),
        }

