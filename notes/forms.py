from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Note


class SignupForm(UserCreationForm):
    pass


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["title", "body", "pinned", "drawing"]
        widgets = {"drawing": forms.HiddenInput()}

    def clean_drawing(self):
        data = self.cleaned_data["drawing"]
        if data and not data.startswith("data:image/png;base64,"):
            raise forms.ValidationError("Invalid drawing.")
        return data
