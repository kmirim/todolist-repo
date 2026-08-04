from apps.tasks.schemas.models import Task


class TaskRepository:
    def find_all(self):
        return Task.objects.all()

    def find_all_with_status(self, status: str):
        return Task.objects.filter(status=status)

    def find_by_id(self, task_id: int):
        return Task.objects.filter(pk=task_id).first()

    def exists_by_id(self, task_id: int) -> bool:
        return Task.objects.filter(pk=task_id).exists()

    def save(self, task: Task) -> Task:
        task.save()
        return task

    def delete_by_id(self, task_id: int) -> None:
        Task.objects.filter(pk=task_id).delete()
