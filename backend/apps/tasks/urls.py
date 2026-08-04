from django.urls import path

from apps.tasks.controllers import TaskDetailController, TaskListCreateController

urlpatterns = [
    path("task", TaskListCreateController.as_view(), name="task-list-create"),
    path("task/<int:task_id>", TaskDetailController.as_view(), name="task-detail"),
]
