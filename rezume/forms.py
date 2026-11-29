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

        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "ПІБ",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Опис",
            }),
            "geo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Місце проживання",
            }),
            "email": forms.EmailInput(
                attrs={"class": "form-control",},
                format="%Y-%m-%dT%H:%M",
            ),
            "profesion": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Професія",
            }),
            "education": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Освіта",
            }),
            "expierence": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Досвід роботи",
            }),
        }