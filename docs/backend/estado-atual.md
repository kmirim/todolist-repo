# Backend — documentação do estado atual

Mapa do código em `backend/` após a migração **Java/Spring Boot → Python/Django**.

**Referências de destino:** [subject.md](../42/subject.md) · [regua.md](../42/regua.md)

---

## 1. Visão geral

| Aspecto | Estado atual |
| --- | --- |
| Stack | **Python 3 + Django 5 + Django REST Framework + PostgreSQL** |
| Organização | Por domínio em `apps/` + bootstrap em `config/` |
| Domínio implementado | CRUD de **tarefas** em `apps/tasks/` |
| Domínios preparados (vazios) | `authentication`, `clients`, `teams`, `teams_members`, `teams_tasks` |
| Porta / base path | `8081` / `/api/task...` (mesmo contrato do Spring) |
| Auth / multi-user | Ainda não implementados |

A API pública permanece compatível com o frontend: mesmos paths, JSON em **camelCase** (`createdAt`, `deadLine`), status `pendente` \| `em-andamento` \| `concluida`.

---

## 2. Árvore atual

```
backend/
├── manage.py
├── requirements.txt
├── .env / .env.example
├── db/docker-compose.yml          # PostgreSQL + Adminer
│
├── config/                        # projeto Django
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── apps/
│   ├── tasks/                     # ★ implementado
│   │   ├── models.py              # reexporta o model (Django)
│   │   ├── urls.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── migrations/
│   │   ├── schemas/               # model + serializers DRF
│   │   ├── services/
│   │   ├── controllers/           # APIViews
│   │   ├── repositories/
│   │   └── exceptions/
│   ├── authentication/            # vazio (esqueleto)
│   ├── clients/
│   ├── teams/
│   ├── teams_members/
│   └── teams_tasks/
│
└── infra/terraform/               # rascunho AWS (legado)
```

### Subpastas por app

| Subpasta | Papel |
| --- | --- |
| `schemas/` | Modelos de dados + serializers (contrato da API) |
| `services/` | Regras de negócio |
| `controllers/` | Endpoints HTTP (DRF `APIView`) |
| `repositories/` | Acesso ao ORM |
| `exceptions/` | Exceções de domínio |

---

## 3. Como subir

```bash
# 1) Banco
cd backend/db && docker compose up -d

# 2) Ambiente Python
cd backend
python3 -m venv .venv          # ou: uv venv .venv
source .venv/bin/activate
pip install -r requirements.txt  # ou: uv pip install -r requirements.txt

# 3) Migrations (recria/alinha tabela `task`)
cp -n .env.example .env        # se ainda não tiver .env
python manage.py migrate

# 4) API na mesma porta do Spring antigo
python manage.py runserver 8081
```

- API: `http://localhost:8081/api/task`
- Swagger: `http://localhost:8081/api/swagger-ui.html`
- Admin Django: `http://localhost:8081/admin/`
- Adminer: `http://localhost:8080`

> Se a tabela `task` ainda existir do Hibernate (status como `PENDENTE` etc.), o ideal é dropar e rodar `migrate` de novo, ou usar um volume/DB limpo.

---

## 4. Contrato da API (inalterado para o front)

| HTTP | Path | Ação |
| --- | --- | --- |
| GET | `/api/task` | Lista (query `status` opcional) |
| GET | `/api/task/{id}` | Detalhe |
| POST | `/api/task` | Cria |
| PUT | `/api/task/{id}` | Update parcial |
| DELETE | `/api/task/{id}` | Remove (204/404) |

Exemplo de body/resposta:

```json
{
  "id": 1,
  "title": "Estudar Django",
  "description": "Migrar CRUD",
  "status": "pendente",
  "createdAt": "2026-08-03T21:00:00Z",
  "deadLine": "2026-08-10T23:59:59Z"
}
```

---

## 5. Fluxo interno (`tasks`)

```mermaid
sequenceDiagram
    participant FE as Frontend
    participant C as controllers
    participant S as services
    participant R as repositories
    participant DB as PostgreSQL

    FE->>C: HTTP /api/task
    C->>S: TaskService
    S->>R: TaskRepository
    R->>DB: ORM
    DB-->>FE: JSON camelCase
```

| Camada | Arquivo principal |
| --- | --- |
| Controller | `apps/tasks/controllers/task_controller.py` |
| Service | `apps/tasks/services/task_service.py` |
| Repository | `apps/tasks/repositories/task_repository.py` |
| Schema/Model | `apps/tasks/schemas/models.py` + `serializers.py` |
| Exception | `apps/tasks/exceptions/task_exceptions.py` |

`config/settings.py` concentra DB, CORS, DRF (camelCase) e apps instalados.  
`config/urls.py` monta `/api/` + Swagger.

---

## 6. Dependências (`requirements.txt`)

| Pacote | Uso |
| --- | --- |
| Django | Framework web |
| djangorestframework | API REST |
| django-cors-headers | CORS |
| djangorestframework-camel-case | JSON camelCase (compat front) |
| psycopg2-binary | Driver Postgres |
| python-dotenv | `.env` |
| drf-spectacular | OpenAPI / Swagger UI |

---

## 7. Estado vs `ft_transcendence`

| Requisito | Hoje |
| --- | --- |
| Framework backend | Sim — Django |
| Frontend + backend + DB | Sim |
| Auth (senha hasheada) | Pasta `authentication` pronta, sem código |
| Multi-usuário / times | Pastas prontas, sem código |
| Secrets em `.env` | Sim (exemplo preenchido) |
| Docker 1 comando | Ainda só o DB no Compose |

---

## 8. Resumo

- Backend **100% Django**; artefatos Java/Maven removidos.
- Estrutura `apps/` + `config/` preservada para o trabalho em grupo.
- Contrato HTTP igual ao Spring, para o front continuar apontando a `localhost:8081`.
