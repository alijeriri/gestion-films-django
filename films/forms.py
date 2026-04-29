from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Categorie, Film


class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = [
            "titre",
            "description",
            "realisateur",
            "duree",
            "date_sortie",
            "note",
            "categorie",
            "affiche",
        ]
        widgets = {
            "titre": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "realisateur": forms.TextInput(attrs={"class": "form-control"}),
            "duree": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "date_sortie": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "note": forms.NumberInput(attrs={"class": "form-control", "step": "0.1", "min": 0, "max": 10}),
            "categorie": forms.Select(attrs={"class": "form-select"}),
            "affiche": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }


class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ["nom", "description"]
        widgets = {
            "nom": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"class": "form-control"}))

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name in ["username", "password1", "password2"]:
            self.fields[name].widget.attrs.update({"class": "form-control"})
