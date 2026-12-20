from django.urls import path
from . import views

app_name = "tasks"

urlpatterns = [
    path("tasks/", views.TaskListView.as_view(), name="list"),
    path("tasks/create/", views.TaskCreateView.as_view(), name="create"),
    path("tasks/<int:pk>/", views.TaskDetailView.as_view(), name="detail"),
    path("tasks/<int:pk>/update/", views.TaskUpdateView.as_view(), name="update"),
    path("tasks/<int:pk>/delete/", views.TaskDeleteView.as_view(), name="delete"),
]
