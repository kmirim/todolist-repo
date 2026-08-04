from django.db import models


class Task(models.Model):
    """
    Front e banco usam os mesmos valores: PENDENTE | EM_ANDAMENTO | CONCLUIDA
    (compatível com o check constraint legado do Hibernate).

    Ainda aceita os valores antigos da API (pendente, em-andamento, concluida)
    na entrada, por compatibilidade.
    """

    class Status:
        PENDENTE = "PENDENTE"
        EM_ANDAMENTO = "EM_ANDAMENTO"
        CONCLUIDA = "CONCLUIDA"

    API_TO_DB = {
        "pendente": Status.PENDENTE,
        "em-andamento": Status.EM_ANDAMENTO,
        "concluida": Status.CONCLUIDA,
        "PENDENTE": Status.PENDENTE,
        "EM_ANDAMENTO": Status.EM_ANDAMENTO,
        "CONCLUIDA": Status.CONCLUIDA,
    }

    # Resposta da API = valor do banco (o que o front espera agora)
    DB_TO_API = {
        Status.PENDENTE: "PENDENTE",
        Status.EM_ANDAMENTO: "EM_ANDAMENTO",
        Status.CONCLUIDA: "CONCLUIDA",
    }

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=32, default=Status.PENDENTE)
    created_at = models.DateTimeField(null=True, blank=True)
    dead_line = models.DateTimeField(null=True, blank=True)

    class Meta:
        app_label = "tasks"
        db_table = "task"
        ordering = ["-id"]

    def __str__(self) -> str:
        return f"{self.id} — {self.title}"

    @classmethod
    def status_from_api(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return cls.API_TO_DB.get(value)

    @classmethod
    def status_to_api(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return cls.DB_TO_API.get(value, value)
