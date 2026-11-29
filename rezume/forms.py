from .models import Rezume
from django import forms

class RezumeForm(forms.ModelForm):
    class meta:
        model = Rezume
        fields = [
            "name",
            "age",
            "description",
            "geo",
            "email",
            "profesion",
            "experience",
            "education",
        ]