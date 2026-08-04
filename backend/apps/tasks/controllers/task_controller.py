from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.tasks.exceptions import TaskNotFoundException
from apps.tasks.schemas.models import Task
from apps.tasks.schemas.serializers import TaskSerializer
from apps.tasks.services import TaskService


class TaskListCreateController(APIView):
    """GET /api/task — lista | POST /api/task — cria"""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = TaskService()

    def get(self, request: Request) -> Response:
        tasks = self.service.find_all_with_filters(request.query_params.get("status"))
        return Response(TaskSerializer(tasks, many=True).data)

    def post(self, request: Request) -> Response:
        serializer = TaskSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = Task(**serializer.validated_data)
        saved = self.service.save(task)
        return Response(TaskSerializer(saved).data, status=status.HTTP_200_OK)


class TaskDetailController(APIView):
    """GET/PUT/DELETE /api/task/<id>"""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = TaskService()

    def get(self, request: Request, task_id: int) -> Response:
        task = self.service.find_by_id(task_id)
        if task is None:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(TaskSerializer(task).data)

    def put(self, request: Request, task_id: int) -> Response:
        serializer = TaskSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        try:
            updated = self.service.update(task_id, serializer.validated_data)
        except TaskNotFoundException:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(TaskSerializer(updated).data)

    def delete(self, request: Request, task_id: int) -> Response:
        try:
            self.service.delete(task_id)
        except TaskNotFoundException:
            return Response(status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)
