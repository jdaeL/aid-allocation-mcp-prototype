"""Contrato de herramientas y acceso directo al núcleo del servidor MCP."""

from typing import Protocol

import mcp_server


class ToolClient(Protocol):
    """Interfaz que usa el orquestador para leer el padrón y reservar stock."""

    def query_padron(self, hash_id: str) -> dict: ...

    def check_subsidio(
        self, hash_id: str, hash_alt: str | None = None, ventana_meses: int = 6
    ) -> dict: ...

    def get_stock(self, almacen: str) -> dict: ...

    def reserve_stock(
        self, item_id: int, cantidad: int, exp_id: str, hash_id: str,
        idempotency_key: str, confirm_token: str,
    ) -> dict: ...


class DirectClient:
    """Ejecuta las funciones core con la bitácora y los errores del servidor."""

    def query_padron(self, hash_id: str) -> dict:
        return mcp_server._run(
            "query_padron", "A", {"hash_id": hash_id},
            lambda: mcp_server.core_query_padron(hash_id),
        )

    def check_subsidio(
        self, hash_id: str, hash_alt: str | None = None, ventana_meses: int = 6
    ) -> dict:
        return mcp_server._run(
            "check_subsidio", "A",
            {"hash_id": hash_id, "hash_alt": hash_alt, "v": ventana_meses},
            lambda: mcp_server.core_check_subsidio(hash_id, hash_alt, ventana_meses),
        )

    def get_stock(self, almacen: str) -> dict:
        return mcp_server._run(
            "get_stock", "A", {"almacen": almacen},
            lambda: mcp_server.core_get_stock(almacen),
        )

    def reserve_stock(
        self, item_id: int, cantidad: int, exp_id: str, hash_id: str,
        idempotency_key: str, confirm_token: str,
    ) -> dict:
        return mcp_server._run(
            "reserve_stock", "B",
            {"item_id": item_id, "cantidad": cantidad, "exp_id": exp_id,
             "hash_id": hash_id, "idem": idempotency_key},
            lambda: mcp_server.core_reserve_stock(
                item_id, cantidad, exp_id, hash_id, idempotency_key, confirm_token,
            ),
        )
