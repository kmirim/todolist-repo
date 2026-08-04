# Todolist

Aplicação web de tarefas: **frontend Next.js** + **backend Django** + **PostgreSQL**.

Documentação técnica do backend: [`docs/backend/estado-atual.md`](docs/backend/estado-atual.md)

---

## O que você precisa ter instalado

| Ferramenta | Para quê | Como conferir |
| --- | --- | --- |
| **Git** | Clonar o repositório | `git --version` |
| **Docker** + **Docker Compose** | Subir o PostgreSQL (e o Adminer) | `docker --version` e `docker compose version` |
| **Python 3.11+** | Rodar o backend Django | `python3 --version` |
| **pip** ou **uv** | Instalar dependências Python | `pip3 --version` ou `uv --version` |
| **Node.js 18+** e **npm** | Rodar o frontend Next.js | `node --version` e `npm --version` |

Opcional, mas útil:

- Criar venv com o pacote do sistema (`python3-venv` no Debian/Ubuntu) **ou** usar [`uv`](https://github.com/astral-sh/uv)
- Navegador em `http://localhost:3000` (front) e `http://localhost:8081` (API)

---

## Portas usadas

| Serviço | Porta |
| --- | --- |
| Frontend (Next.js) | `3000` |
| Backend (Django) | `8081` |
| PostgreSQL | `5432` |
| Adminer (UI do banco) | `8080` |

---

## Passo a passo

Abra **três terminais** (ou rode o banco em background e use dois terminais para back/front).

### 1. Banco de dados

Na raiz do repositório:

```bash
cd backend/db
docker compose up -d
```

Confirme que os containers estão no ar:

```bash
docker compose ps
```

Adminer (opcional): [http://localhost:8080](http://localhost:8080)  
- Sistema: PostgreSQL  
- Servidor: `db`  
- Usuário: `postgres`  
- Senha: `todo-list`  
- Banco: `todolist_db`

Para parar o banco depois:

```bash
cd backend/db
docker compose down
```

---

### 2. Backend (Django)

```bash
cd backend
```

#### 2.1 Variáveis de ambiente

```bash
cp -n .env.example .env
```

O padrão já aponta para o Postgres do Compose (`localhost:5432`, DB `todolist_db`).

#### 2.2 Ambiente virtual e dependências

Com **venv + pip**:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Ou com **uv**:

```bash
uv venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

> No Debian/Ubuntu, se `python3 -m venv` falhar, instale `python3-venv` (ou use `uv`).

#### 2.3 Migrations

```bash
python manage.py migrate
```

> Se a tabela `task` ainda existir de uma versão antiga em Java/Hibernate, drope-a (pelo Adminer) ou recrie o volume do Postgres e rode `migrate` de novo.

#### 2.4 Subir a API

```bash
python manage.py runserver 8081
```

Deixe esse terminal aberto. Endpoints úteis:

| URL | Descrição |
| --- | --- |
| [http://localhost:8081/api/task](http://localhost:8081/api/task) | API de tarefas |
| [http://localhost:8081/api/swagger-ui.html](http://localhost:8081/api/swagger-ui.html) | Swagger |
| [http://localhost:8081/admin/](http://localhost:8081/admin/) | Admin Django |

---

### 3. Frontend (Next.js)

Em **outro terminal**:

```bash
cd frontend
npm install
```

Se houver conflito de peer dependencies:

```bash
npm install --legacy-peer-deps
```

Modo desenvolvimento:

```bash
npm run dev
```

Abra [http://localhost:3000](http://localhost:3000).

O front chama a API em `http://localhost:8081` — o backend precisa estar rodando.

---

## Ordem rápida (resumo)

```bash
# Terminal 1 — banco
cd backend/db && docker compose up -d

# Terminal 2 — backend
cd backend
cp -n .env.example .env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8081

# Terminal 3 — frontend
cd frontend
npm install
npm run dev
```

### Testar a API sem o frontend

Com o backend rodando (`runserver 8081`), em outro terminal:

```bash
cd backend
python scripts/create_task.py
python scripts/create_task.py --status EM_ANDAMENTO
python scripts/create_task.py --status CONCLUIDA --title "Teste concluida"
python scripts/create_task.py --list
```

Ou com curl:

```bash
cd backend
./scripts/create_task.sh
./scripts/create_task.sh EM_ANDAMENTO
```

---

## Problemas comuns

| Sintoma | O que verificar |
| --- | --- |
| Erro de conexão com o banco | `docker compose ps` em `backend/db`; porta `5432` livre |
| `No module named django` | Venv ativada? `pip install -r requirements.txt` |
| Front sem dados / erro de rede | Backend em `8081`? CORS/API em `/api/task` |
| Conflito npm no Next | `npm install --legacy-peer-deps` |
| `IntegrityError` / `task_status_check` / API 500 ao criar tarefa | Front deve mandar `PENDENTE` / `EM_ANDAMENTO` / `CONCLUIDA`. Se o Django reclamar de migrations antigas, veja o bloco abaixo. |
| `relation "tasks_task" does not exist` | Removido. O app usa só `task`. Atualize o código e limpe o histórico de migrations (abaixo). |
| `InconsistentMigrationHistory` / migration `0002`…`0006` não achada | Histórico antigo no banco. Rode: |

```bash
cd backend
source .venv/bin/activate
python manage.py dbshell
```

```sql
DELETE FROM django_migrations WHERE app = 'tasks';
\q
```

```bash
python manage.py migrate tasks --fake-initial
python manage.py runserver 8081
```

(`--fake-initial` marca a `0001` como aplicada sem recriar a tabela `task`, que já existe.)

---

## Estrutura do repositório

```
├── backend/     # Django (apps/, config/, db/)
├── frontend/    # Next.js
└── docs/        # Subject 42, régua e docs do backend
```
