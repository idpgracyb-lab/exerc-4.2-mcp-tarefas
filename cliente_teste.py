# cliente_teste.py
import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVIDOR = Path(__file__).resolve().parent / "servidor_mcp.py"


def extrair(resultado, lista: bool = False):
    """Converte o CallToolResult no valor Python que a tool devolveu.

    lista=True indica que a tool devolve uma lista (mesmo que tenha 1 item).
    """
    if resultado.isError:
        raise RuntimeError(f"tool falhou: {resultado.content}")

    # Caminho preferido: o SDK devolve o valor já estruturado.
    estruturado = resultado.structuredContent
    if estruturado is not None:
        # Retornos que não são objeto (ex.: list) vêm embrulhados em {"result": ...}.
        if set(estruturado) == {"result"}:
            return estruturado["result"]
        return estruturado

    # Plano B: parsear o texto. Sem esquema de saída, o SDK 1.x manda
    # cada item de uma lista num bloco de texto separado.
    valores = [json.loads(c.text) for c in resultado.content if c.type == "text"]
    if lista:
        if len(valores) == 1 and isinstance(valores[0], list):
            return valores[0]
        return valores
    return valores[0]


async def main() -> dict:
    # sys.executable = o mesmo Python que está rodando este script.
    params = StdioServerParameters(command=sys.executable, args=[str(SERVIDOR)])
    # O autograder junta stderr ao stdout: o stderr do servidor vai para o
    # "lixo" (os.devnull) para a saída ser só o envelope JSON.
    with open(os.devnull, "w") as silencio:
        async with stdio_client(params, errlog=silencio) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                tools = await session.list_tools()
                nomes = [t.name for t in tools.tools]

                criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
                listar = await session.call_tool("listar_tarefas", {})

                return {
                    "tools": nomes,
                    "criar_resultado": extrair(criar),
                    "listar_resultado": extrair(listar, lista=True),
                }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), ensure_ascii=False))
