from django import forms
from django.contrib.auth import get_user_model
from .models import Task

User = get_user_model()


class UserChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        full_name = obj.get_full_name().strip()
        return full_name or obj.username


class TaskForm(forms.ModelForm):
    executor = UserChoiceField(queryset=User.objects.all(), required=False)

    class Meta:
        model = Task
        fields = ["name", "description", "status", "executor", "labels"]
        labels = {
            "name": "Nombre",
            "description": "Descripción",
            "status": "Estado",
            "executor": "Ejecutor",
            "labels": "Etiquetas",
        }
        error_messages = {
            "name": {
                "unique": "Ya existe una tarea con este nombre.",
            }
        }
