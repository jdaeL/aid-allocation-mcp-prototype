#!/usr/bin/env python3
"""
run_smoke.py — Prueba de humo de punta a punta, SIN LLM (ruta determinista).

Recorre los expedientes anonimizados, llama a las funciones de las herramientas MCP
(Zona A y Zona B) y compara la decisión con el ground truth.

IMPORTANTE: trabaja sobre una COPIA temporal de welfare.db, así que no consume el stock de
la base original y se puede repetir las veces que haga falta.

Uso (dentro del contenedor o del venv, con las 3 claves definidas):
  python run_smoke.py --data /data --limit 50
  python run_smoke.py --data /data            # los 1,000 expedientes
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--data", default="data", help="carpeta con welfare.db, expedientes_anon.jsonl y ground_truth.csv")
ap.add_argument("--limit", type=int, default=0, help="procesar solo los primeros N (0 = todos)")
ap.add_argument("--tol-ingreso", type=float, default=0.10, help="tolerancia relativa declarado/registrado (D-5)")
ap.add_argument("--out", default="smoke_results.csv")
a = ap.parse_args()

data = Path(a.data)
tmp = tempfile.mkdtemp(prefix="gesiti_smoke_")
shutil.copy(data / "welfare.db", Path(tmp) / "welfare.db")
os.environ["WELFARE_DB"] = str(Path(tmp) / "welfare.db")
os.environ["WELFARE_AUDIT_LOG"] = str(Path(tmp) / "audit_log.jsonl")

import welfare_common as wc          # noqa: E402  (después de fijar el entorno)
from orchestrator.tools import DirectClient, ToolClient  # noqa: E402


def decidir(e: dict, cliente: ToolClient) -> tuple[str, str]:
    """Devuelve (decisión, motivo). Orden: inconsistencia -> duplicidad -> elegibilidad -> reserva."""
    h, ha = e["hash_id"], e["hash_alt"]

    reg = cliente.query_padron(h)
    if "error" in reg:
        return "ERROR", f"query_padron: {reg['error']}"
    if not reg["encontrado"]:
        return "OBSERVADO_INCONSISTENTE", "hogar no registrado"
    dif = abs(reg["ingreso_mensual_estimado"] - e["ingreso_mensual_declarado"]) / e["ingreso_mensual_declarado"]
    if dif > a.tol_ingreso or reg["carga_familiar"] != e["integrantes"]:
        return "OBSERVADO_INCONSISTENTE", f"declarado != registrado (dif ingreso {dif:.0%})"

    subsidio = cliente.check_subsidio(h, ha)
    if "error" in subsidio:
        return "ERROR", f"check_subsidio: {subsidio['error']}"
    if subsidio["subsidio_vigente"]:
        return "RECHAZADO_DUPLICADO", "subsidio vigente en la ventana"

    s = wc.score_vulnerabilidad(e["ingreso_mensual_declarado"], e["integrantes"], e["discapacidad"])
    if not wc.elegible_normativo(s):
        return "RECHAZADO_NO_ELEGIBLE", f"score {s}"

    stock = cliente.get_stock(e["zona"])
    if "error" in stock:
        return "ERROR", f"get_stock: {stock['error']}"
    items = stock["items"]
    if not items:
        return "ERROR", "almacén sin items"
    item = items[0]["item_id"]
    idem = hashlib.sha256(e["exp_id"].encode()).hexdigest()[:32]
    tok = wc.make_confirm_token(e["exp_id"], h, item, 1)
    reserva = cliente.reserve_stock(item, 1, e["exp_id"], h, idem, tok)
    if "error" in reserva:
        return "ERROR", f"reserve_stock: {reserva['error']}"
    return "APROBADO", "reserva confirmada"


casos = [json.loads(l) for l in open(data / "expedientes_anon.jsonl", encoding="utf-8")]
if a.limit:
    casos = casos[: a.limit]

cliente = DirectClient()
filas, t0 = [], time.perf_counter()
for e in casos:
    t1 = time.perf_counter()
    d, motivo = decidir(e, cliente)
    filas.append({"exp_id": e["exp_id"], "decision": d, "motivo": motivo,
                  "t_s": round(time.perf_counter() - t1, 4)})
total = time.perf_counter() - t0

res = pd.DataFrame(filas)
gt = pd.read_csv(data / "ground_truth.csv")
df = res.merge(gt, on="exp_id")
df["ok"] = df["decision"] == df["gt_decision"]
df.to_csv(a.out, index=False)

print(f"\nProcesados: {len(df)} en {total:.2f} s ({df['t_s'].mean()*1000:.1f} ms por expediente, sin LLM)")
print(f"Coinciden con el ground truth: {df['ok'].sum()}/{len(df)} ({df['ok'].mean():.1%})")
print("\nMatriz de confusión (filas = ground truth, columnas = decisión):")
print(pd.crosstab(df["gt_decision"], df["decision"]).to_string())
print("\nAciertos por tipo de caso / tipo de duplicado:")
print(df.groupby(["tipo_caso", df["tipo_duplicado"].fillna("")])["ok"].agg(["sum", "count"]).to_string())
print(f"\nDetalle en {a.out}")
shutil.rmtree(tmp, ignore_errors=True)
sys.exit(0)
