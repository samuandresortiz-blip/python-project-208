from django import forms
from django.contrib.auth import get_user_model
from .models import Task

User = get_user_model()


class ExecutorChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        full_name = f"{obj.first_name} {obj.last_name}".strip()
        return full_name or obj.username


class TaskForm(forms.ModelForm):
    executor = ExecutorChoiceField(
        queryset=User.objects.none(),
        required=False,
        label="Ejecutor",
    )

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

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["executor"].queryset = User.objects.order_by("first_name", "last_name", "username")
