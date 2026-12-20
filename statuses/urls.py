from django.urls import path
from . import views

app_name = "statuses"

urlpatterns = [
    path("statuses/", views.StatusListView.as_view(), name="list"),
    path("statuses/create/", views.StatusCreateView.as_view(), name="create"),
    path("statuses/<int:pk>/update/", views.StatusUpdateView.as_view(), name="update"),
    path("statuses/<int:pk>/delete/", views.StatusDeleteView.as_view(), name="delete"),
]
