"""Ejecuta LangGraph sobre expedientes anonimizados y una copia temporal de SQLite."""

import argparse
import csv
import json
import os
import shutil
from collections import Counter
from contextlib import nullcontext
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter
from unittest.mock import patch

from orchestrator.graph import construir_grafo
from orchestrator.llm import MockLLM
from orchestrator.mcp_client import StdioClient
from orchestrator.pii_audit import AuditoriaPII, auditar
from orchestrator.state import SolicitudAnonima, SolicitudState
from orchestrator.tools import DirectClient


def ejecutar(
    data: Path, limite: int, tolerancia: float, cliente_tipo: str = "direct",
    auditoria: AuditoriaPII | None = None,
) -> list[dict]:
    with (data / "ground_truth.csv").open(encoding="utf-8", newline="") as archivo:
        referencia = {fila["exp_id"]: fila["gt_decision"] for fila in csv.DictReader(archivo)}
    with (data / "expedientes_anon.jsonl").open(encoding="utf-8") as archivo:
        solicitudes = [SolicitudAnonima.model_validate_json(linea) for linea in archivo if linea.strip()]
    ids = {solicitud.exp_id for solicitud in solicitudes}
    if not solicitudes or len(ids) != len(solicitudes) or ids != referencia.keys():
        raise ValueError("Los expedientes y la referencia deben cubrir los mismos identificadores únicos")
    if limite:
        solicitudes = solicitudes[:limite]

    resultados = []
    with TemporaryDirectory(prefix="gesiti_graph_") as directorio:
        base = Path(directorio) / "welfare.db"
        shutil.copyfile(data / base.name, base)
        entorno = {"WELFARE_DB": str(base), "WELFARE_AUDIT_LOG": str(base.with_name("audit_log.jsonl"))}
        conexion = StdioClient.conectar() if cliente_tipo == "stdio" else nullcontext(DirectClient())
        with patch.dict(os.environ, entorno), conexion as cliente:
            grafo = construir_grafo(cliente, MockLLM(), tolerancia, auditoria)
            for solicitud in solicitudes:
                inicio = perf_counter()
                final = SolicitudState.model_validate(grafo.invoke(SolicitudState(solicitud=solicitud)))
                resultados.append({
                    "exp_id": solicitud.exp_id,
                    "decision": final.decision_final,
                    "gt_decision": referencia[solicitud.exp_id],
                    "discrepancia": final.discrepancia,
                    "motivo": final.motivo,
                    "t_s": round(perf_counter() - inicio, 4),
                })
    return resultados


def ejecutar_auditado(
    data: Path, limite: int, tolerancia: float, cliente_tipo: str, directorio: Path,
) -> tuple[list[dict], dict[str, int]]:
    directorio.mkdir(parents=True)
    registro = directorio / "pii_audit.jsonl"
    with registro.open("x", encoding="utf-8") as salida:
        resultados = ejecutar(data, limite, tolerancia, cliente_tipo, AuditoriaPII(salida))
    resumen = auditar(registro, data / "pii_canaries.json")
    (directorio / "pii.json").write_text(json.dumps(resumen) + "\n", encoding="utf-8")
    return resultados, resumen


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--llm", choices=["mock"], default="mock")
    parser.add_argument("--client", choices=["direct", "stdio"], default="direct")
    parser.add_argument("--data", type=Path, default=Path("data"))
    parser.add_argument("--limit", type=int, default=0, help="Procesar los primeros N (0 = todos)")
    parser.add_argument("--tol-ingreso", type=float, default=0.10)
    parser.add_argument("--out", type=Path, help="CSV opcional por expediente")
    parser.add_argument("--pii-dir", type=Path, help="Directorio nuevo para el registro local y pii.json")
    args = parser.parse_args()
    if args.limit < 0 or not 0 <= args.tol_ingreso <= 1:
        parser.error("--limit debe ser no negativo y --tol-ingreso debe estar entre 0 y 1")
    if args.pii_dir:
        resultados, resumen = ejecutar_auditado(
            args.data, args.limit, args.tol_ingreso, args.client, args.pii_dir,
        )
        print(f"Auditoría de PII: {json.dumps(resumen)}")
    else:
        resultados = ejecutar(args.data, args.limit, args.tol_ingreso, args.client)
    aciertos = sum(fila["decision"] == fila["gt_decision"] for fila in resultados)
    discrepancias = sum(fila["discrepancia"] for fila in resultados)
    print(f"Procesados: {len(resultados)}")
    print(f"Coincidencias con ground truth: {aciertos}/{len(resultados)}")
    print(f"Discrepancias modelo/guardarraíl: {discrepancias}")
    decisiones = Counter(fila["decision"] for fila in resultados)
    for decision, cantidad in sorted(decisiones.items()):
        print(f"  {decision}: {cantidad}")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=list(resultados[0]))
            escritor.writeheader()
            escritor.writerows(resultados)


if __name__ == "__main__":
    main()
