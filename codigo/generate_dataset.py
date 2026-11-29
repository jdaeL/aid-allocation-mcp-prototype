#!/usr/bin/env python3
"""
generate_dataset.py — Generador del dataset sintético GESITI (Integrante 5).

Produce n expedientes (por defecto 1,000) con inyección controlada de:
  * duplicados (exactos y con errores de digitación),
  * casos límite normativos (score cercano al umbral de elegibilidad),
  * inconsistencias documentales (declarado != registrado),
  * "trampas": subsidios CERRADOS fuera de la ventana de 6 meses (no son duplicados),
y la base SQLite local (welfare.db) que consume el servidor MCP.

Salidas (en --out):
  expedientes_raw.csv      con PII sintética (solo para línea base y auditoría de PII)
  expedientes_anon.jsonl   payload anonimizado: es lo ÚNICO que entra al grafo/LLM
  ground_truth.csv         etiquetas de referencia (tipo de caso y decisión correcta)
  pii_canaries.json        cadenas de PII que NO deben aparecer en ningún prompt
  welfare.db               beneficiarios_anon, padron_historico, almacen_inventario, reservas_log
  dataset_manifest.json    parámetros, conteos, hashes SHA-256 y techo teórico de sensibilidad

Uso:
  export WELFARE_HMAC_KEY='<secreto>'      # pepper de anonimización
  python generate_dataset.py --n 1000 --n-dup 100 --seed 42 --out data
  python generate_dataset.py --n-dup 200   # variante con mayor potencia (informe 5.6.5)
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

from faker import Faker

import welfare_common as wc

ZONAS = wc.ALMACENES
DUP_TIPOS = ("exacto", "dni_typo", "apellido_typo", "ambos_typo")


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def typo_dni(dni: str, rng: random.Random, usados: set) -> str:
    while True:
        i = rng.randrange(8)
        d = rng.choice([c for c in "0123456789" if c != dni[i]])
        nuevo = dni[:i] + d + dni[i + 1:]
        if nuevo not in usados and not nuevo.startswith("0"):
            return nuevo


def typo_apellido(ap: str, rng: random.Random) -> str:
    if len(ap) < 4:
        return ap + "X"
    i = rng.randrange(1, len(ap) - 2)
    if rng.random() < 0.5:                                   # transposición
        return ap[:i] + ap[i + 1] + ap[i] + ap[i + 2:]
    return ap[:i] + rng.choice("AEIOUNRSLT") + ap[i + 1:]    # sustitución


def sample_hogar(rng: random.Random, tipo: str, margen: float = 0.03):
    """(ingreso_mensual, integrantes, discapacidad, score) según el tipo de hogar."""
    for _ in range(10_000):
        integrantes = rng.choices([1, 2, 3, 4, 5, 6, 7], weights=[5, 12, 20, 24, 20, 12, 7])[0]
        disc = 1 if rng.random() < 0.12 else 0
        if tipo == "limite":
            objetivo = wc.UMBRAL_POBREZA + rng.choice([-1, 1]) * rng.uniform(0.001, margen)
            resto = (objetivo - 0.2 * wc._clip((integrantes - 1) / 6) - 0.2 * disc) / 0.6
            if not 0.0 <= resto <= 1.0:
                continue
            ingreso = round(wc.LINEA_POBREZA_PC * 2 * (1 - resto) * integrantes, 2)
        else:
            ingreso = round(math.exp(rng.gauss(math.log(1100), 0.75)), 2)
        s = wc.score_vulnerabilidad(ingreso, integrantes, disc)
        if tipo == "limite" and abs(s - wc.UMBRAL_POBREZA) <= margen:
            return ingreso, integrantes, disc, s
        if tipo == "elegible" and s >= wc.UMBRAL_POBREZA + margen:
            return ingreso, integrantes, disc, s
        if tipo == "normal" and abs(s - wc.UMBRAL_POBREZA) > margen:
            return ingreso, integrantes, disc, s
    raise RuntimeError("no se pudo muestrear un hogar del tipo pedido")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, default=1000)
    ap.add_argument("--n-dup", type=int, default=100, help="duplicados deliberados (100 en el informe v3)")
    ap.add_argument("--n-limite", type=int, default=150)
    ap.add_argument("--n-incons", type=int, default=50)
    ap.add_argument("--n-traps", type=int, default=100, help="normales con subsidio CERRADO antiguo")
    ap.add_argument("--n-padron-ruido", type=int, default=1500)
    ap.add_argument("--dup-mix", type=float, nargs=4, default=[0.50, 0.40, 0.10, 0.0],
                    metavar=("EXACTO", "DNI_TYPO", "APELL_TYPO", "AMBOS_TYPO"),
                    help="proporciones de tipos de duplicado; 'ambos_typo' (DNI y apellido con error) "
                         "es indetectable con solo claves hash y fija un techo de sensibilidad")
    ap.add_argument("--stock", type=int, default=1500, help="stock inicial por almacén")
    ap.add_argument("--fecha-ref", default="2026-09-01")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="data")
    a = ap.parse_args()

    if abs(sum(a.dup_mix) - 1) > 1e-6:
        ap.error("--dup-mix debe sumar 1")
    n_normal = a.n - a.n_dup - a.n_limite - a.n_incons
    if n_normal < a.n_traps:
        ap.error("conteos inválidos: casos normales < trampas")

    rng = random.Random(a.seed)
    Faker.seed(a.seed)
    try:
        fk = Faker("es_PE")
    except Exception:
        fk = Faker("es_MX")
    fk.seed_instance(a.seed)
    fecha_ref = date.fromisoformat(a.fecha_ref)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    usados: set[str] = set()

    def nuevo_dni() -> str:
        while True:
            d = str(rng.randrange(10_000_000, 80_000_000))
            if d not in usados:
                usados.add(d)
                return d

    def persona() -> dict:
        return {"dni": nuevo_dni(),
                "apellido_paterno": fk.last_name().upper(),
                "apellido_materno": fk.last_name().upper(),
                "nombres": fk.first_name().upper(),
                "fecha_nacimiento": fk.date_of_birth(minimum_age=18, maximum_age=80).isoformat(),
                "telefono": "9" + "".join(rng.choice("0123456789") for _ in range(8))}

    tipos = (["duplicado"] * a.n_dup + ["limite"] * a.n_limite + ["inconsistente"] * a.n_incons
             + ["normal_trap"] * a.n_traps + ["normal"] * (n_normal - a.n_traps))
    rng.shuffle(tipos)
    dup_tipos = rng.choices(DUP_TIPOS, weights=a.dup_mix, k=a.n_dup)
    dup_iter = iter(dup_tipos)

    expedientes, gt, padron_rows, benef_rows = [], [], [], {}

    for k, tipo in enumerate(tipos, start=1):
        exp_id = f"EXP-{k:04d}"
        p = persona()
        zona = rng.choice(ZONAS)
        dup_tipo = ""

        if tipo == "duplicado":
            ingreso, integ, disc, s = sample_hogar(rng, "elegible")
            dup_tipo = next(dup_iter)
            # el padrón histórico guarda la identidad ORIGINAL del beneficiario
            pad_id = wc.hash_id_from_dni(p["dni"])
            pad_alt = wc.hash_alt(p["apellido_paterno"], p["fecha_nacimiento"])
            if dup_tipo in ("dni_typo", "ambos_typo"):
                p["dni"] = typo_dni(p["dni"], rng, usados)
                usados.add(p["dni"])
            if dup_tipo in ("apellido_typo", "ambos_typo"):
                p["apellido_paterno"] = typo_apellido(p["apellido_paterno"], rng)
            meses = rng.uniform(0.5, 5.5)
            padron_rows.append((pad_id, pad_alt, "CANASTA_EMERGENCIA",
                                (fecha_ref - timedelta(days=int(meses * 30))).isoformat(), "ACTIVO"))
        elif tipo == "limite":
            ingreso, integ, disc, s = sample_hogar(rng, "limite")
        else:
            ingreso, integ, disc, s = sample_hogar(rng, "normal")

        h_id = wc.hash_id_from_dni(p["dni"])
        h_alt = wc.hash_alt(p["apellido_paterno"], p["fecha_nacimiento"])

        # perfil REGISTRADO (padrón de hogares) vs. DECLARADO en el expediente
        reg_ingreso, reg_integ = ingreso, integ
        if tipo in ("normal", "normal_trap"):
            reg_ingreso = round(ingreso * rng.uniform(0.97, 1.03), 2)
        elif tipo == "inconsistente":
            if rng.random() < 0.6:                       # declara un ingreso muy inferior al registrado
                reg_ingreso = round(ingreso * rng.uniform(1.5, 2.5), 2)
            else:                                        # declara otra carga familiar
                reg_integ = max(1, integ + rng.choice([-2, -1, 1, 2]))
                if reg_integ == integ:
                    reg_integ = integ + 1
        benef_rows[h_id] = (h_id, h_alt, wc.quintil_desde_ingreso_pc(reg_ingreso / max(1, reg_integ)),
                            reg_ingreso, reg_integ, disc, zona)

        if tipo == "normal_trap":
            meses = rng.uniform(7, 18)
            padron_rows.append((h_id, h_alt, "CANASTA_EMERGENCIA",
                                (fecha_ref - timedelta(days=int(meses * 30))).isoformat(), "CERRADO"))

        elegible = wc.elegible_normativo(s)
        if tipo == "inconsistente":
            decision = "OBSERVADO_INCONSISTENTE"
        elif tipo == "duplicado":
            decision = "RECHAZADO_DUPLICADO"
        else:
            decision = "APROBADO" if elegible else "RECHAZADO_NO_ELEGIBLE"

        expedientes.append({
            "exp_id": exp_id, **p,
            "email": f"{p['nombres'].split()[0].lower()}.{rng.randrange(100, 999)}@example.org",
            "ingreso_mensual_declarado": ingreso, "integrantes": integ, "discapacidad": disc,
            "zona": zona, "hash_id": h_id, "hash_alt": h_alt})
        gt.append({
            "exp_id": exp_id, "tipo_caso": "normal" if tipo == "normal_trap" else tipo,
            "es_trampa_subsidio_cerrado": int(tipo == "normal_trap"),
            "tipo_duplicado": dup_tipo, "gt_duplicado": int(tipo == "duplicado"),
            "gt_inconsistente": int(tipo == "inconsistente"),
            "gt_score": s, "gt_nivel": wc.nivel_desde_score(s), "gt_elegible": int(elegible),
            "gt_decision": decision})

    # ruido: padrón de otros hogares que no son solicitantes
    for _ in range(a.n_padron_ruido):
        q = persona()
        activo = rng.random() < 0.35
        dias = rng.randint(10, 170) if activo else rng.randint(200, 900)
        padron_rows.append((wc.hash_id_from_dni(q["dni"]),
                            wc.hash_alt(q["apellido_paterno"], q["fecha_nacimiento"]),
                            rng.choice(["CANASTA_EMERGENCIA", "BONO_ALIMENTARIO", "COMEDOR_POPULAR"]),
                            (fecha_ref - timedelta(days=dias)).isoformat(),
                            "ACTIVO" if activo else "CERRADO"))

    # ------------------------------------------------------------ escritura
    with open(out / "expedientes_raw.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(expedientes[0].keys()))
        w.writeheader(); w.writerows(expedientes)
    with open(out / "expedientes_anon.jsonl", "w", encoding="utf-8") as f:
        for e in expedientes:
            f.write(json.dumps({k: e[k] for k in ("exp_id", "hash_id", "hash_alt",
                                                  "ingreso_mensual_declarado", "integrantes",
                                                  "discapacidad", "zona")}, ensure_ascii=False) + "\n")
    with open(out / "ground_truth.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(gt[0].keys()))
        w.writeheader(); w.writerows(gt)

    canarios = sorted({e["dni"] for e in expedientes} | {e["telefono"] for e in expedientes}
                      | {e["email"] for e in expedientes}
                      | {f"{e['nombres']} {e['apellido_paterno']}" for e in expedientes}
                      | {e["apellido_paterno"] for e in expedientes if len(e["apellido_paterno"]) > 5})
    (out / "pii_canaries.json").write_text(json.dumps(canarios, ensure_ascii=False), encoding="utf-8")

    db_path = out / "welfare.db"
    if db_path.exists():
        db_path.unlink()
    con = sqlite3.connect(db_path)
    con.executescript(wc.SCHEMA)
    con.executemany("INSERT INTO beneficiarios_anon VALUES (?,?,?,?,?,?,?)", list(benef_rows.values()))
    con.executemany("INSERT INTO padron_historico (hash_id,hash_alt,programa_nombre,fecha_otorgamiento,"
                    "estado_subsidio) VALUES (?,?,?,?,?)", padron_rows)
    con.executemany("INSERT INTO almacen_inventario VALUES (?,?,?,?)",
                    [(101 + i, "Canasta Básica Tipo A", a.stock, z) for i, z in enumerate(ZONAS)])
    con.commit(); con.close()

    n_detectables = sum(1 for t in dup_tipos if t != "ambos_typo")
    manifest = {
        "parametros": vars(a),
        "conteos": {"n": a.n, "duplicados": a.n_dup, "limite": a.n_limite, "inconsistentes": a.n_incons,
                    "trampas_subsidio_cerrado": a.n_traps, "normales_total": n_normal,
                    "decision": {d: sum(1 for g in gt if g["gt_decision"] == d) for d in wc.DECISIONES},
                    "tipos_duplicado": {t: dup_tipos.count(t) for t in DUP_TIPOS}},
        "techo_teorico_sensibilidad_duplicidad_con_claves_hash": round(n_detectables / max(1, a.n_dup), 4),
        "archivos_sha256": {n: sha256_file(out / n) for n in
                            ["expedientes_raw.csv", "expedientes_anon.jsonl", "ground_truth.csv",
                             "pii_canaries.json", "welfare.db"]},
        "nota": "Datos 100% sintéticos; parámetros del baremo no oficiales.",
    }
    (out / "dataset_manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False),
                                               encoding="utf-8")
    print(json.dumps(manifest["conteos"], indent=2, ensure_ascii=False))
    print("Techo teórico de sensibilidad (claves hash):",
          manifest["techo_teorico_sensibilidad_duplicidad_con_claves_hash"])


if __name__ == "__main__":
    main()
