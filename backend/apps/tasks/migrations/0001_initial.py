from django.db import migrations, models


class Migration(migrations.Migration):
    """
    Estado final do app tasks:
    - usa a tabela existente `task`
    - status: PENDENTE | EM_ANDAMENTO | CONCLUIDA (igual front + Hibernate)
    - sem choices no field (evita Django recriar check constraint errado)
    """

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Task",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("title", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True, null=True)),
                ("status", models.CharField(default="PENDENTE", max_length=32)),
                ("created_at", models.DateTimeField(blank=True, null=True)),
                ("dead_line", models.DateTimeField(blank=True, null=True)),
            ],
            options={
                "db_table": "task",
                "ordering": ["-id"],
            },
        ),
    ]
