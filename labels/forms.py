from django import forms
from .models import Label


class LabelForm(forms.ModelForm):
    class Meta:
        model = Label
        fields = ["name"]
        labels = {
            "name": "Nombre",
        }
        error_messages = {
            "name": {
                "unique": "Ya existe una etiqueta con este nombre.",
            }
        }