from django import forms
from .models import MusicSubmission

class MusicSubmissionForm(forms.ModelForm):
    class Meta:
        model = MusicSubmission
        fields = ["title", "genre", "audio", "cover"]