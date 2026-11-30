"""Registro local y conteo de canarios en las entradas del orquestador."""

import json
import re
import unicodedata
from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path
from typing import TextIO


TOKEN = re.compile(r"\w+(?:[.@+-]\w+)*")


def _tokens(texto: str) -> tuple[str, ...]:
    return tuple(TOKEN.findall(unicodedata.normalize("NFKC", texto).casefold()))


def _valores(valor) -> Iterator[str]:
    if isinstance(valor, dict):
        for campo in valor.values():
            yield from _valores(campo)
    elif isinstance(valor, list):
        for item in valor:
            yield from _valores(item)
    elif isinstance(valor, (str, int, float)):
        yield str(valor)


class AuditoriaPII:
    """Registra entradas sin copiar la credencial de confirmación."""

    def __init__(self, salida: TextIO):
        self.salida = salida

    def registrar(self, tipo: str, operacion: str, entrada: dict) -> None:
        contenido = {campo: valor for campo, valor in entrada.items() if campo != "confirm_token"}
        registro = {"tipo": tipo, "operacion": operacion, "entrada": contenido}
        self.salida.write(json.dumps(registro, ensure_ascii=False, allow_nan=False) + "\n")


def auditar(registro: Path, canarios: Path) -> dict[str, int]:
    """Cuenta posiciones únicas de tokens que coinciden con canarios, por valor."""
    corpus = json.loads(canarios.read_text(encoding="utf-8"))
    if not isinstance(corpus, list) or not corpus or not all(isinstance(x, str) for x in corpus):
        raise ValueError("El corpus de canarios debe ser una lista no vacía de cadenas")
    indice = defaultdict(set)
    for canario in corpus:
        tokens = _tokens(canario)
        if tokens:
            indice[tokens[0]].add(tokens)
    if not indice:
        raise ValueError("El corpus de canarios no contiene tokens")

    pii = total = 0
    with registro.open(encoding="utf-8") as entradas:
        for linea in entradas:
            for valor in _valores(json.loads(linea)["entrada"]):
                tokens = _tokens(valor)
                total += len(tokens)
                posiciones = set()
                for inicio, token in enumerate(tokens):
                    for patron in indice.get(token, ()):
                        fin = inicio + len(patron)
                        if tokens[inicio:fin] == patron:
                            posiciones.update(range(inicio, fin))
                pii += len(posiciones)
    if not total:
        raise ValueError("El registro de auditoría no contiene tokens")
    return {"tokens_pii": pii, "tokens_total": total}
