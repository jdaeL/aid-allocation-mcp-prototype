#!/usr/bin/env python3
"""
demo_bitacora.py — Demo corta para la exposición: llama a las herramientas MCP reales
(con su envoltorio de auditoría) sobre UNA copia de la base y muestra la bitácora firmada.

  python demo_bitacora.py --data /data
"""
import argparse, hashlib, json, os, shutil, tempfile
from pathlib import Path
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--data", default="data")
a = ap.parse_args()

tmp = Path(tempfile.mkdtemp(prefix="gesiti_demo_"))
shutil.copy(Path(a.data) / "welfare.db", tmp / "welfare.db")
os.environ["WELFARE_DB"] = str(tmp / "welfare.db")
os.environ["WELFARE_AUDIT_LOG"] = str(tmp / "audit_log.jsonl")

import welfare_common as wc
import mcp_server as m

gt = pd.read_csv(Path(a.data) / "ground_truth.csv")
exp = gt[(gt.tipo_caso == "normal") & (gt.gt_decision == "APROBADO")].iloc[0]["exp_id"]
e = next(json.loads(l) for l in open(Path(a.data) / "expedientes_anon.jsonl") if exp in l)
h = e["hash_id"]

def show(titulo, r):
    print(f"\n>> {titulo}\n   {json.dumps(r, ensure_ascii=False)}")

print(f"Expediente de la demo: {exp} (hash_id {h[:8]}…)")
show("Zona A  query_padron(hash_id)", m.query_padron(h))
show("Zona A  check_subsidio(hash_id, hash_alt)", m.check_subsidio(h, e["hash_alt"]))
item = m.get_stock(e["zona"])["items"][0]["item_id"]
show(f"Zona A  get_stock({e['zona']})", m.get_stock(e["zona"]))
show("Defensa de PII: query_padron('12345678') (parece un DNI)", m.query_padron("12345678"))
tok = wc.make_confirm_token(exp, h, item, 1)
idem = hashlib.sha256(exp.encode()).hexdigest()[:32]
show("Zona B  reserve_stock (1.ª vez, con token)", m.reserve_stock(item, 1, exp, h, idem, tok))
show("Zona B  reserve_stock (reintento, misma clave)", m.reserve_stock(item, 1, exp, h, idem, tok))
show("Zona B  reserve_stock con token falso", m.reserve_stock(item, 1, "EXP-9999", h, "a" * 32, "0" * 64))
show("Zona A  get_stock tras reservar (stock bajó una sola vez)", m.get_stock(e["zona"]))

print("\n=== Bitácora firmada (audit_log.jsonl): solo digest de argumentos, sin PII ===")
texto = (tmp / "audit_log.jsonl").read_text()
for l in texto.splitlines():
    r = json.loads(l)
    print(f"{r['ts'][11:19]}  zona {r['zona']}  {r['tool']:<15} {r['outcome']:<28} digest {r['args_digest']}  firma {r['firma'][:12]}…")
print(f"\n¿Aparece el hash_id o el exp_id en claro en la bitácora? {'SÍ (¡revisar!)' if (h in texto or exp in texto) else 'NO'}")
shutil.rmtree(tmp, ignore_errors=True)
