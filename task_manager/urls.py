from django.contrib import admin
from django.urls import include, path
from task_manager.views import index

urlpatterns = [
    path("", include("users.urls")),
    path("", index, name="index"),
    path("admin/", admin.site.urls),
]
