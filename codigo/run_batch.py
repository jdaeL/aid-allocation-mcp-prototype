"""Ejecuta la línea base y el prototipo sobre un lote S o C."""

import argparse
import csv
import json
import math
import os
from datetime import date
from pathlib import Path
from unittest.mock import patch

from baseline.run_baseline import ejecutar as ejecutar_base
from run_graph import ejecutar as ejecutar_grafo, ejecutar_auditado
from welfare_common import DECISIONES


COLUMNAS = ("exp_id", "t_base_s", "base_decision", "t_proto_s", "proto_decision")


def combinar(base: list[dict], prototipo: list[dict], cantidad: int) -> list[dict]:
    por_expediente = {fila["exp_id"]: fila for fila in prototipo}
    ids_base = {fila["exp_id"] for fila in base}
    if not cantidad or len(base) != len(ids_base) or len(prototipo) != len(por_expediente):
        raise ValueError("El lote está vacío o hay identificadores repetidos")
    if len(ids_base) != cantidad or ids_base != por_expediente.keys():
        raise ValueError("Las rutas deben cubrir exactamente los expedientes del manifiesto")

    filas = []
    for fila in base:
        exp_id = fila["exp_id"]
        resultado = por_expediente[exp_id]
        if fila["base_decision"] not in DECISIONES or resultado["decision"] not in DECISIONES:
            raise ValueError(f"Decisión fuera del contrato en {exp_id}")
        tiempos = (fila["t_base_s"], resultado["t_s"])
        if not all(math.isfinite(tiempo) and tiempo >= 0 for tiempo in tiempos):
            raise ValueError(f"Tiempo inválido en {exp_id}")
        filas.append({
            "exp_id": exp_id, "t_base_s": tiempos[0], "base_decision": fila["base_decision"],
            "t_proto_s": tiempos[1], "proto_decision": resultado["decision"],
        })
    return filas


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True, help="Directorio del lote con manifiesto")
    parser.add_argument("--fuente", choices=["S", "C"], required=True)
    parser.add_argument("--out", type=Path, required=True, help="Directorio de results_<fuente>.csv")
    parser.add_argument("--client", choices=["direct", "stdio"], default="stdio")
    parser.add_argument("--tol-ingreso", type=float, default=0.10)
    parser.add_argument("--pii-dir", type=Path, help="Directorio nuevo para auditoría del lote")
    args = parser.parse_args()
    if not 0 <= args.tol_ingreso <= 1:
        parser.error("--tol-ingreso debe estar entre 0 y 1")

    manifiesto = json.loads((args.data / "dataset_manifest.json").read_text(encoding="utf-8"))
    if manifiesto.get("fuente", "S") != args.fuente:
        parser.error("--fuente no coincide con el manifiesto del lote")
    fecha = date.fromisoformat(manifiesto["parametros"]["fecha_ref"])
    archivo = args.out / f"results_{args.fuente}.csv"
    if archivo.exists():
        parser.error(f"Ya existe {archivo}; usa otro directorio de salida")

    base = ejecutar_base(args.data, fecha)
    with patch.dict(os.environ, {"WELFARE_FECHA_REF": fecha.isoformat()}):
        if args.pii_dir:
            prototipo, resumen = ejecutar_auditado(
                args.data, 0, args.tol_ingreso, args.client, args.pii_dir,
            )
            print(f"Auditoría de PII: {json.dumps(resumen)}")
        else:
            prototipo = ejecutar_grafo(args.data, 0, args.tol_ingreso, args.client)
    filas = combinar(base, prototipo, manifiesto["conteos"]["n"])
    args.out.mkdir(parents=True, exist_ok=True)
    with archivo.open("x", encoding="utf-8", newline="") as salida:
        writer = csv.DictWriter(salida, fieldnames=COLUMNAS)
        writer.writeheader()
        writer.writerows(filas)
    print(f"{args.fuente}: {len(filas)} expedientes; salida en {archivo}")
    discrepancias = sum(resultado["discrepancia"] for resultado in prototipo)
    print(f"Discrepancias modelo/guardarraíl: {discrepancias}")


if __name__ == "__main__":
    main()
