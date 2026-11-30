"""Línea base D-7 sobre el expediente declarado y el padrón histórico."""

import argparse
import csv
import json
import sqlite3
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path
from time import perf_counter

from orchestrator.state import SolicitudAnonima
from welfare_common import elegible_normativo, score_vulnerabilidad


def ejecutar(data: Path, fecha_ref: date | None = None) -> list[dict]:
    if fecha_ref is None:
        manifest = json.loads((data / "dataset_manifest.json").read_text(encoding="utf-8"))
        fecha_ref = date.fromisoformat(manifest["parametros"]["fecha_ref"])
    corte = (fecha_ref - timedelta(days=180)).isoformat()
    fin = fecha_ref.isoformat()
    uri = (data / "welfare.db").resolve().as_uri() + "?mode=ro"
    resultados = []
    vistos = set()
    with closing(sqlite3.connect(uri, uri=True)) as base, (
        data / "expedientes_anon.jsonl"
    ).open(encoding="utf-8") as expedientes:
        for linea in expedientes:
            if not linea.strip():
                continue
            solicitud = SolicitudAnonima.model_validate_json(linea)
            if solicitud.exp_id in vistos:
                raise ValueError("El lote contiene exp_id repetidos")
            vistos.add(solicitud.exp_id)
            inicio = perf_counter()
            duplicado = base.execute(
                """
                SELECT 1 FROM padron_historico
                WHERE hash_id = ?
                  AND estado_subsidio = 'ACTIVO'
                  AND fecha_otorgamiento BETWEEN ? AND ?
                LIMIT 1
                """,
                (solicitud.hash_id, corte, fin),
            ).fetchone()
            if duplicado:
                decision = "RECHAZADO_DUPLICADO"
            else:
                puntaje = score_vulnerabilidad(
                    solicitud.ingreso_mensual_declarado,
                    solicitud.integrantes,
                    solicitud.discapacidad,
                )
                decision = "APROBADO" if elegible_normativo(puntaje) else "RECHAZADO_NO_ELEGIBLE"
            resultados.append({
                "exp_id": solicitud.exp_id,
                "t_base_s": perf_counter() - inicio,
                "base_decision": decision,
            })
    if not resultados:
        raise ValueError("El lote no contiene expedientes")
    return resultados


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--fecha-ref", type=date.fromisoformat, help="Predeterminada: fecha del manifiesto")
    args = parser.parse_args()
    resultados = ejecutar(args.data, args.fecha_ref)
    with args.out.open("x", encoding="utf-8", newline="") as salida:
        writer = csv.DictWriter(salida, fieldnames=list(resultados[0]))
        writer.writeheader()
        writer.writerows(resultados)
    print(f"Decisiones de línea base: {len(resultados)}")


if __name__ == "__main__":
    main()
