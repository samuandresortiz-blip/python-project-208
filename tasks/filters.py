import django_filters
from django import forms
from django.contrib.auth import get_user_model
from labels.models import Label
from statuses.models import Status
from .models import Task

User = get_user_model()


class TaskFilter(django_filters.FilterSet):
    status = django_filters.ModelChoiceFilter(
        queryset=Status.objects.all(),
        label="Estado",
    )
    executor = django_filters.ModelChoiceFilter(
        queryset=User.objects.all(),
        label="Ejecutor",
    )
    labels = django_filters.ModelChoiceFilter(
        queryset=Label.objects.all(),
        label="Etiqueta",
    )
    self_tasks = django_filters.BooleanFilter(
        method="filter_self_tasks",
        label="Solo mis tareas",
        widget=forms.CheckboxInput,
    )

    class Meta:
        model = Task
        fields = ["status", "executor", "labels", "self_tasks"]

    def filter_self_tasks(self, queryset, name, value):
        if value and self.request and self.request.user.is_authenticated:
            return queryset.filter(author=self.request.user)
        return queryset