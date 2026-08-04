#!/usr/bin/env bash
# Cria tarefas direto na API (sem frontend).
# Pré-requisito: backend rodando em http://localhost:8081
#
# Uso:
#   chmod +x scripts/create_task.sh
#   ./scripts/create_task.sh
#   ./scripts/create_task.sh EM_ANDAMENTO
#   ./scripts/create_task.sh CONCLUIDA "Minha tarefa"
#   API_BASE=http://localhost:8081/api ./scripts/create_task.sh

set -euo pipefail

API_BASE="${API_BASE:-http://localhost:8081/api}"
STATUS="${1:-PENDENTE}"
TITLE="${2:-Tarefa via script ($(date +%H:%M:%S))}"
DESCRIPTION="${3:-Criada pelo scripts/create_task.sh}"

BODY=$(cat <<EOF
{
  "title": "${TITLE}",
  "description": "${DESCRIPTION}",
  "status": "${STATUS}",
  "deadLine": "2026-12-01T23:59:59"
}
EOF
)

echo "==> POST ${API_BASE}/task"
echo "    status=${STATUS}"
echo "    body=${BODY}"
echo

HTTP_CODE=$(curl -sS -o /tmp/create_task_response.json -w "%{http_code}" \
  -X POST "${API_BASE}/task" \
  -H "Content-Type: application/json" \
  -d "${BODY}")

echo "HTTP ${HTTP_CODE}"
echo "Resposta:"
if command -v python3 >/dev/null 2>&1; then
  python3 -m json.tool < /tmp/create_task_response.json 2>/dev/null \
    || cat /tmp/create_task_response.json
else
  cat /tmp/create_task_response.json
fi
echo

if [[ "${HTTP_CODE}" =~ ^2 ]]; then
  echo "OK — tarefa criada."
  exit 0
fi

echo "FALHOU — veja o corpo acima (e o terminal do runserver)."
exit 1
