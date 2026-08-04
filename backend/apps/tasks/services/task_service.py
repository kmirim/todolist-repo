from datetime import datetime, timezone

from apps.tasks.exceptions import TaskNotFoundException
from apps.tasks.repositories import TaskRepository
from apps.tasks.schemas.models import Task


class TaskService:
    def __init__(self, repository: TaskRepository | None = None):
        self.repository = repository or TaskRepository()

    def find_all_with_filters(self, status: str | None = None):
        if status is None or status.strip() == "" or status.lower() == "all":
            return self.repository.find_all()

        db_status = Task.status_from_api(status)
        if db_status is None:
            return self.repository.find_all()
        return self.repository.find_all_with_status(db_status)

    def find_by_id(self, task_id: int):
        return self.repository.find_by_id(task_id)

    def save(self, task: Task) -> Task:
        task.created_at = datetime.now(timezone.utc)
        # Garante PENDENTE mesmo se o front omitir/mandar valor API
        if not task.status:
            task.status = Task.Status.PENDENTE
        else:
            task.status = Task.status_from_api(task.status) or task.status
        return self.repository.save(task)

    def delete(self, task_id: int) -> None:
        if not self.repository.exists_by_id(task_id):
            raise TaskNotFoundException(task_id)
        self.repository.delete_by_id(task_id)

    def update(self, task_id: int, data: dict) -> Task:
        task = self.repository.find_by_id(task_id)
        if task is None:
            raise TaskNotFoundException(task_id)

        if "title" in data and data["title"] is not None:
            task.title = data["title"]
        if "description" in data and data["description"] is not None:
            task.description = data["description"]
        if "dead_line" in data and data["dead_line"] is not None:
            task.dead_line = data["dead_line"]
        if "status" in data and data["status"] is not None:
            task.status = data["status"]

        return self.repository.save(task)
