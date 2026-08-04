#!/usr/bin/env python3
"""
Cria tarefas direto na API (sem frontend).

Pré-requisito: backend rodando em http://localhost:8081

Uso (com venv ativada ou qualquer Python 3):
  python scripts/create_task.py
  python scripts/create_task.py --status em-andamento
  python scripts/create_task.py --status concluida --title "Teste"
  python scripts/create_task.py --list
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime

DEFAULT_BASE = "http://localhost:8081/api"


def request(method: str, url: str, payload: dict | None = None) -> tuple[int, str]:
    data = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return resp.status, body
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        return exc.code, body
    except urllib.error.URLError as exc:
        print(f"Não conectou em {url}: {exc.reason}", file=sys.stderr)
        print("O backend está rodando? (python manage.py runserver 8081)", file=sys.stderr)
        sys.exit(2)


def pretty(body: str) -> str:
    try:
        return json.dumps(json.loads(body), indent=2, ensure_ascii=False)
    except json.JSONDecodeError:
        return body


def main() -> int:
    parser = argparse.ArgumentParser(description="Testa criação de task na API")
    parser.add_argument("--base", default=DEFAULT_BASE, help="Base da API")
    parser.add_argument(
        "--status",
        default="PENDENTE",
        choices=["PENDENTE", "EM_ANDAMENTO", "CONCLUIDA"],
        help="Status no formato do banco / front",
    )
    parser.add_argument("--title", default=None, help="Título da tarefa")
    parser.add_argument("--description", default="Criada pelo scripts/create_task.py")
    parser.add_argument("--list", action="store_true", help="Só lista as tasks e sai")
    args = parser.parse_args()

    if args.list:
        code, body = request("GET", f"{args.base}/task")
        print(f"HTTP {code}")
        print(pretty(body))
        return 0 if 200 <= code < 300 else 1

    title = args.title or f"Tarefa via script ({datetime.now().strftime('%H:%M:%S')})"
    payload = {
        "title": title,
        "description": args.description,
        "status": args.status,
        "deadLine": "2026-12-01T23:59:59",
    }

    print(f"==> POST {args.base}/task")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    print()

    code, body = request("POST", f"{args.base}/task", payload)
    print(f"HTTP {code}")
    print(pretty(body))

    if 200 <= code < 300:
        print("\nOK — tarefa criada.")
        return 0

    print("\nFALHOU — veja a resposta e o log do runserver.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
