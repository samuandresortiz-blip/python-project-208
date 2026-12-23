from django.urls import path
from . import views

app_name = "labels"

urlpatterns = [
    path("labels/", views.LabelListView.as_view(), name="list"),
    path("labels/create/", views.LabelCreateView.as_view(), name="create"),
    path("labels/<int:pk>/update/", views.LabelUpdateView.as_view(), name="update"),
    path("labels/<int:pk>/delete/", views.LabelDeleteView.as_view(), name="delete"),
]
