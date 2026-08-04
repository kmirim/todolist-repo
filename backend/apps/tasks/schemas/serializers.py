from rest_framework import serializers

from apps.tasks.schemas.models import Task


class TaskSerializer(serializers.ModelSerializer):
    status = serializers.CharField(required=False, default="PENDENTE")

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "status",
            "created_at",
            "dead_line",
        ]
        read_only_fields = ["id", "created_at"]

    def validate_status(self, value: str) -> str:
        db_value = Task.status_from_api(value)
        if db_value is None:
            raise serializers.ValidationError(
                "Status inválido. Use: PENDENTE, EM_ANDAMENTO ou CONCLUIDA."
            )
        return db_value

    def to_representation(self, instance: Task) -> dict:
        data = super().to_representation(instance)
        data["status"] = Task.status_to_api(instance.status)
        return data
