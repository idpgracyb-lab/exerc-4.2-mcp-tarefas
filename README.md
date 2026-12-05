# Exercício 4.2 — MCP server que consome a API de tarefas (4.1)

Um **MCP server** (transporte stdio) que fica na frente da API REST do
Exercício 4.1 e expõe duas *tools* para agentes de IA:

```
  Agente / LLM   ──MCP──▶   servidor_mcp.py   ──HTTP──▶   API 4.1 (localhost:8000)
```

| Tool | Assinatura | O que faz |
|---|---|---|
| `criar_tarefa` | `criar_tarefa(titulo: str) -> dict` | `POST /tarefas` e devolve a tarefa criada |
| `listar_tarefas` | `listar_tarefas() -> list` | `GET /tarefas` e devolve a lista |

## Arquivos

- `servidor_mcp.py`: o MCP server, feito com `FastMCP` do SDK oficial `mcp`.
- `cliente_teste.py`: sobe o server via stdio, lista as tools, chama as duas e
  imprime **um único envelope JSON** no stdout.

## Como rodar

1. **Terminal A**: suba a API do 4.1 (recém-reiniciada, para começar vazia):
   ```bash
   cd ../Exerc_4.1
   python -m uvicorn app.main:app --port 8000
   ```
2. **Terminal B**: neste repositório:
   ```bash
   pip install -r requirements.txt
   python cliente_teste.py
   ```

> O `requirements.txt` fixa `mcp<2`: na versão 2.x do SDK o `FastMCP` foi
> renomeado para `MCPServer`, e este código usa a API da 1.x.

## Validação

```bash
autograde validar 4.2
```
