from django_filters.views import FilterView
from .filters import TaskFilter


class TaskListView(LoginRequiredMixin, FilterView):
    model = Task
    filterset_class = TaskFilter
    template_name = "tasks/list.html"
    context_object_name = "tasks"

    def get_queryset(self):
        return super().get_queryset().select_related("status", "author", "executor").prefetch_related("labels").distinct()