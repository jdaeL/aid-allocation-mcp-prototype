"""Cliente síncrono de herramientas sobre una sesión MCP por stdio."""

import json
import os
import sys
from collections.abc import Iterator
from contextlib import asynccontextmanager, contextmanager
from pathlib import Path

from anyio import fail_after
from anyio.from_thread import BlockingPortal, start_blocking_portal
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


VARIABLES_SERVIDOR = (
    "WELFARE_DB", "WELFARE_AUDIT_LOG", "WELFARE_FECHA_REF",
    "WELFARE_SUPERVISOR_KEY", "WELFARE_AUDIT_KEY", "WELFARE_HMAC_KEY",
)


@asynccontextmanager
async def _sesion(parametros: StdioServerParameters):
    async with stdio_client(parametros) as (lectura, escritura):
        async with ClientSession(lectura, escritura) as sesion:
            with fail_after(30):
                await sesion.initialize()
            yield sesion


class StdioClient:
    """Adaptador de ToolClient que comparte un subproceso durante la corrida."""

    def __init__(self, portal: BlockingPortal, sesion: ClientSession):
        self._portal = portal
        self._sesion = sesion

    @classmethod
    @contextmanager
    def conectar(cls) -> Iterator["StdioClient"]:
        servidor = Path(__file__).resolve().parents[1] / "mcp_server.py"
        avisos = [f"-W{opcion}" for opcion in sys.warnoptions]
        parametros = StdioServerParameters(
            command=sys.executable,
            args=[*avisos, "-u", str(servidor), "--transport", "stdio"],
            env={nombre: os.environ[nombre] for nombre in VARIABLES_SERVIDOR if nombre in os.environ},
        )
        with start_blocking_portal() as portal:
            with portal.wrap_async_context_manager(_sesion(parametros)) as sesion:
                yield cls(portal, sesion)

    async def _llamar(self, nombre: str, argumentos: dict) -> dict:
        with fail_after(30):
            resultado = await self._sesion.call_tool(nombre, arguments=argumentos)
        contenido = getattr(resultado, "structured_content", getattr(resultado, "structuredContent", None))
        error = getattr(resultado, "is_error", getattr(resultado, "isError", False))
        if contenido is None and len(resultado.content) == 1 and resultado.content[0].type == "text":
            try:
                contenido = json.loads(resultado.content[0].text)
            except json.JSONDecodeError:
                pass
        if isinstance(contenido, dict) and (not error or {"error", "detalle"} <= contenido.keys()):
            return contenido
        return {
            "error": "ERROR_MCP" if error else "RESPUESTA_MCP_INVALIDA",
            "detalle": f"El servidor no devolvió un resultado de herramienta válido para {nombre}",
        }

    def query_padron(self, hash_id: str) -> dict:
        return self._portal.call(self._llamar, "query_padron", {"hash_id": hash_id})

    def check_subsidio(
        self, hash_id: str, hash_alt: str | None = None, ventana_meses: int = 6,
    ) -> dict:
        argumentos = {"hash_id": hash_id, "ventana_meses": ventana_meses}
        if hash_alt is not None:
            argumentos["hash_alt"] = hash_alt
        return self._portal.call(self._llamar, "check_subsidio", argumentos)

    def get_stock(self, almacen: str) -> dict:
        return self._portal.call(self._llamar, "get_stock", {"almacen": almacen})

    def reserve_stock(
        self, item_id: int, cantidad: int, exp_id: str, hash_id: str,
        idempotency_key: str, confirm_token: str,
    ) -> dict:
        return self._portal.call(self._llamar, "reserve_stock", {
            "item_id": item_id, "cantidad": cantidad, "exp_id": exp_id, "hash_id": hash_id,
            "idempotency_key": idempotency_key, "confirm_token": confirm_token,
        })
