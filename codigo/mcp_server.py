#!/usr/bin/env python3
"""
mcp_server.py — Servidor MCP `social-welfare-mcp-server` (Integrante 4).

Dos zonas de privilegio (informe v3, secciones 3.12, 4.3 y 4.5):

  Zona A — Inspección y consulta (SOLO LECTURA ESTRICTA)
      query_padron(hash_id)
      check_subsidio(hash_id, hash_alt=None, ventana_meses=6)
      get_stock(almacen)
    Conexión SQLite abierta con `mode=ro` + `PRAGMA query_only=ON`; SQL parametrizado.

  Zona B — Ejecución transaccional (ESCRITURA ACID, idempotente, doble confirmación)
      reserve_stock(item_id, cantidad, exp_id, hash_id, idempotency_key, confirm_token)
    1.ª confirmación: `confirm_token` = HMAC emitido por el Supervisor (welfare_common.make_confirm_token).
    2.ª confirmación: el servidor REVALIDA por su cuenta elegibilidad normativa y ausencia de
    subsidio vigente antes de escribir. Idempotencia por `idempotency_key`; una reserva por `exp_id`.
    Deja traza firmada (HMAC) sin PII en `reservas_log`.

Defensa de PII: todo argumento se valida contra una lista blanca de formatos (hash hexadecimal,
EXP-nnnn, Sector_xxx…) y se rechaza cualquier cadena con forma de DNI, correo o teléfono.
Cada llamada se registra en una bitácora JSONL firmada (sin argumentos en claro: solo su digest).

Uso:
  export WELFARE_DB=data/welfare.db WELFARE_AUDIT_LOG=data/audit_log.jsonl
  export WELFARE_SUPERVISOR_KEY=... WELFARE_AUDIT_KEY=...
  python mcp_server.py                         # stdio
  python mcp_server.py --transport sse --port 8765
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import re
import sqlite3
import time
import uuid
from contextlib import closing
from datetime import date, datetime, timedelta, timezone

import welfare_common as wc

try:                                            # SDK MCP 2.x
    from mcp.server.mcpserver import MCPServer as _Server
except ImportError:                             # SDK MCP 1.x
    from mcp.server.fastmcp import FastMCP as _Server

# ------------------------------------------------------------------ configuración
def db_path() -> str:
    return os.environ.get("WELFARE_DB", "data/welfare.db")

def audit_path() -> str:
    return os.environ.get("WELFARE_AUDIT_LOG", "data/audit_log.jsonl")

def fecha_ref() -> date:
    return date.fromisoformat(os.environ.get("WELFARE_FECHA_REF", "2026-09-01"))

# ------------------------------------------------------------------ validación (lista blanca)
RE_HASH = re.compile(r"^[0-9a-f]{32}$")
RE_EXP = re.compile(r"^EXP-\d{4,6}$")
RE_ALMACEN = re.compile(r"^Sector_[A-Za-z]{2,20}$")
RE_IDEM = re.compile(r"^[0-9a-f]{16,64}$")
RE_TOKEN = re.compile(r"^[0-9a-f]{64}$")
RE_PII = [re.compile(r"(?<!\d)\d{8}(?!\d)"),                       # DNI
          re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),                   # correo
          re.compile(r"(?<!\d)9\d{8}(?!\d)")]                       # móvil

class ToolError(Exception):
    def __init__(self, code: str, msg: str = ""):
        super().__init__(f"{code}: {msg}")
        self.code, self.msg = code, msg

def _check(value, pattern: re.Pattern, name: str, scan_pii: bool = True) -> str:
    if not isinstance(value, str):
        raise ToolError("ARGUMENTO_INVALIDO", f"{name} debe ser texto")
    # Los campos hexadecimales (hashes, tokens) se validan solo por formato: un hash legítimo
    # puede contener por azar 8 dígitos seguidos y no debe confundirse con un DNI.
    if scan_pii:
        for p in RE_PII:
            if p.search(value):
                raise ToolError("PII_RECHAZADO", f"{name} contiene un patrón de dato personal")
    if not pattern.match(value):
        raise ToolError("ARGUMENTO_INVALIDO", f"{name} no cumple el formato permitido")
    return value

def _check_int(value, name: str, lo: int, hi: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not lo <= value <= hi:
        raise ToolError("ARGUMENTO_INVALIDO", f"{name} debe ser entero en [{lo}, {hi}]")
    return value

# ------------------------------------------------------------------ conexiones
def ro_conn() -> sqlite3.Connection:
    """Zona A: conexión de solo lectura (a nivel de URI y de PRAGMA)."""
    con = sqlite3.connect(f"file:{os.path.abspath(db_path())}?mode=ro", uri=True)
    con.execute("PRAGMA query_only=ON")
    con.row_factory = sqlite3.Row
    return con

def rw_conn() -> sqlite3.Connection:
    """Zona B: conexión separada con escritura; se usa únicamente en reserve_stock()."""
    con = sqlite3.connect(os.path.abspath(db_path()), isolation_level=None, timeout=10)
    con.execute("PRAGMA busy_timeout=10000")
    con.row_factory = sqlite3.Row
    return con

def ro_select(sql: str, params: tuple = ()) -> list[sqlite3.Row]:
    if not sql.lstrip().upper().startswith("SELECT"):
        raise ToolError("ZONA_A_SOLO_LECTURA", "solo se permiten consultas SELECT")
    with closing(ro_conn()) as con:
        return con.execute(sql, params).fetchall()

# ------------------------------------------------------------------ bitácora firmada
def audit(tool: str, zona: str, args: dict, outcome: str) -> None:
    digest = hashlib.sha256(json.dumps(args, sort_keys=True).encode()).hexdigest()[:16]
    rec = {"ts": datetime.now(timezone.utc).isoformat(), "tool": tool, "zona": zona,
           "args_digest": digest, "outcome": outcome}
    rec["firma"] = hmac.new(wc.audit_key(), json.dumps(rec, sort_keys=True).encode(),
                            hashlib.sha256).hexdigest()
    with open(audit_path(), "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")

# ------------------------------------------------------------------ lógica de herramientas
def _subsidio_activo(hash_id: str, h_alt: str | None, ventana_meses: int) -> dict:
    limite = (fecha_ref() - timedelta(days=30 * ventana_meses)).isoformat()
    if h_alt:
        rows = ro_select("SELECT fecha_otorgamiento FROM padron_historico WHERE estado_subsidio='ACTIVO' "
                         "AND fecha_otorgamiento >= ? AND (hash_id = ? OR hash_alt = ?) "
                         "ORDER BY fecha_otorgamiento DESC", (limite, hash_id, h_alt))
    else:
        rows = ro_select("SELECT fecha_otorgamiento FROM padron_historico WHERE estado_subsidio='ACTIVO' "
                         "AND fecha_otorgamiento >= ? AND hash_id = ? "
                         "ORDER BY fecha_otorgamiento DESC", (limite, hash_id))
    return {"vigente": bool(rows), "ultimo": rows[0]["fecha_otorgamiento"] if rows else None,
            "n": len(rows)}

def core_query_padron(hash_id: str) -> dict:
    h = _check(hash_id, RE_HASH, "hash_id", scan_pii=False)
    rows = ro_select("SELECT quintil_pobreza, ingreso_mensual_estimado, carga_familiar, "
                     "discapacidad_flag, zona_geografica FROM beneficiarios_anon WHERE hash_id = ?", (h,))
    if not rows:
        return {"encontrado": False}
    r = rows[0]
    return {"encontrado": True, "quintil_pobreza": r["quintil_pobreza"],
            "ingreso_mensual_estimado": r["ingreso_mensual_estimado"],
            "carga_familiar": r["carga_familiar"], "discapacidad_flag": r["discapacidad_flag"],
            "zona_geografica": r["zona_geografica"]}

def core_check_subsidio(hash_id: str, hash_alt: str | None = None, ventana_meses: int = 6) -> dict:
    h = _check(hash_id, RE_HASH, "hash_id", scan_pii=False)
    ha = _check(hash_alt, RE_HASH, "hash_alt", scan_pii=False) if hash_alt else None
    v = _check_int(ventana_meses, "ventana_meses", 1, 36)
    s = _subsidio_activo(h, ha, v)
    prof = ro_select("SELECT ingreso_mensual_estimado, carga_familiar, discapacidad_flag "
                     "FROM beneficiarios_anon WHERE hash_id = ?", (h,))
    elegible = None
    if prof:
        sc = wc.score_vulnerabilidad(prof[0]["ingreso_mensual_estimado"], prof[0]["carga_familiar"],
                                     prof[0]["discapacidad_flag"])
        elegible = wc.elegible_normativo(sc)
    return {"subsidio_vigente": s["vigente"], "ultimo_beneficio_fecha": s["ultimo"],
            "coincidencias": s["n"], "elegible_normativa": elegible, "infracciones": 0}

def core_get_stock(almacen: str) -> dict:
    a = _check(almacen, RE_ALMACEN, "almacen")
    rows = ro_select("SELECT item_id, tipo_recurso, stock_disponible FROM almacen_inventario "
                     "WHERE almacen_distrital = ?", (a,))
    return {"almacen": a, "items": [{"item_id": r["item_id"], "item": r["tipo_recurso"],
                                      "stock_disponible": r["stock_disponible"]} for r in rows]}

def _firma_reserva(reserva_id: str, exp_id: str, hash_id: str, item_id: int, cantidad: int) -> str:
    msg = f"{reserva_id}|{exp_id}|{hash_id}|{item_id}|{cantidad}".encode()
    return hmac.new(wc.audit_key(), msg, hashlib.sha256).hexdigest()

def core_reserve_stock(item_id: int, cantidad: int, exp_id: str, hash_id: str,
                       idempotency_key: str, confirm_token: str) -> dict:
    # --- validación estricta de entrada
    it = _check_int(item_id, "item_id", 1, 10**9)
    q = _check_int(cantidad, "cantidad", 1, 10)
    e = _check(exp_id, RE_EXP, "exp_id")
    h = _check(hash_id, RE_HASH, "hash_id", scan_pii=False)
    k = _check(idempotency_key, RE_IDEM, "idempotency_key", scan_pii=False)
    t = _check(confirm_token, RE_TOKEN, "confirm_token", scan_pii=False)

    # --- 1.ª confirmación: token firmado por el Supervisor
    esperado = wc.make_confirm_token(e, h, it, q)
    if not hmac.compare_digest(esperado, t):
        raise ToolError("TOKEN_INVALIDO", "confirm_token no corresponde a esta solicitud")

    # --- 2.ª confirmación: revalidación independiente en el servidor (lectura)
    prof = ro_select("SELECT hash_alt, ingreso_mensual_estimado, carga_familiar, discapacidad_flag "
                     "FROM beneficiarios_anon WHERE hash_id = ?", (h,))
    if not prof:
        raise ToolError("REVALIDACION_FALLIDA", "hogar no registrado")
    sc = wc.score_vulnerabilidad(prof[0]["ingreso_mensual_estimado"], prof[0]["carga_familiar"],
                                 prof[0]["discapacidad_flag"])
    if not wc.elegible_normativo(sc):
        raise ToolError("REVALIDACION_FALLIDA", "no elegible según baremo")
    if _subsidio_activo(h, prof[0]["hash_alt"], wc.VENTANA_MESES)["vigente"]:
        raise ToolError("REVALIDACION_FALLIDA", "subsidio vigente en la ventana")

    # --- transacción ACID, idempotente
    con = rw_conn()
    try:
        con.execute("BEGIN IMMEDIATE")
        previa = con.execute("SELECT reserva_id, exp_id, estado, firma_hmac FROM reservas_log "
                             "WHERE idempotency_key = ?", (k,)).fetchone()
        if previa:
            con.execute("ROLLBACK")
            if previa["exp_id"] != e:
                raise ToolError("IDEMPOTENCY_CONFLICT", "la clave ya se usó en otro expediente")
            return {"reserva_id": previa["reserva_id"], "status": previa["estado"],
                    "firma": previa["firma_hmac"], "idempotente": True}
        otra = con.execute("SELECT reserva_id FROM reservas_log WHERE exp_id = ?", (e,)).fetchone()
        if otra:
            con.execute("ROLLBACK")
            raise ToolError("EXPEDIENTE_YA_RESERVADO", "el expediente ya tiene una reserva")
        cur = con.execute("UPDATE almacen_inventario SET stock_disponible = stock_disponible - ? "
                          "WHERE item_id = ? AND stock_disponible >= ?", (q, it, q))
        if cur.rowcount == 0:
            con.execute("ROLLBACK")
            raise ToolError("SIN_STOCK", "stock insuficiente o item inexistente")
        rid = "RES-" + uuid.uuid4().hex[:8].upper()
        firma = _firma_reserva(rid, e, h, it, q)
        con.execute("INSERT INTO reservas_log VALUES (?,?,?,?,?,?,?,?,?)",
                    (rid, k, e, h, it, q, firma, "CONFIRMED", datetime.now(timezone.utc).isoformat()))
        con.execute("COMMIT")
        return {"reserva_id": rid, "status": "CONFIRMED", "firma": firma, "idempotente": False}
    except sqlite3.Error as ex:
        try:
            con.execute("ROLLBACK")
        except sqlite3.Error:
            pass
        raise ToolError("ERROR_TRANSACCION", type(ex).__name__)
    finally:
        con.close()

# ------------------------------------------------------------------ envoltorio común
def _run(tool: str, zona: str, args: dict, fn):
    t0 = time.perf_counter()
    try:
        res = fn()
        audit(tool, zona, args, "OK")
        return res
    except ToolError as ex:
        audit(tool, zona, args, f"ERROR:{ex.code}")
        return {"error": ex.code, "detalle": ex.msg}
    finally:
        pass

# ------------------------------------------------------------------ servidor MCP
mcp = _Server("social-welfare-mcp-server")

@mcp.tool()
def query_padron(hash_id: str) -> dict:
    """[Zona A, solo lectura] Perfil socioeconómico anonimizado de un hogar, por hash_id."""
    return _run("query_padron", "A", {"hash_id": hash_id}, lambda: core_query_padron(hash_id))

@mcp.tool()
def check_subsidio(hash_id: str, hash_alt: str | None = None, ventana_meses: int = 6) -> dict:
    """[Zona A, solo lectura] Verifica si existe subsidio ACTIVO en la ventana (por hash_id o hash_alt)."""
    return _run("check_subsidio", "A", {"hash_id": hash_id, "hash_alt": hash_alt, "v": ventana_meses},
                lambda: core_check_subsidio(hash_id, hash_alt, ventana_meses))

@mcp.tool()
def get_stock(almacen: str) -> dict:
    """[Zona A, solo lectura] Stock disponible de un almacén distrital (p. ej. 'Sector_Sur')."""
    return _run("get_stock", "A", {"almacen": almacen}, lambda: core_get_stock(almacen))

@mcp.tool()
def reserve_stock(item_id: int, cantidad: int, exp_id: str, hash_id: str,
                  idempotency_key: str, confirm_token: str) -> dict:
    """[Zona B, escritura ACID] Reserva stock para un expediente. Idempotente; requiere confirm_token."""
    return _run("reserve_stock", "B",
                {"item_id": item_id, "cantidad": cantidad, "exp_id": exp_id, "hash_id": hash_id,
                 "idem": idempotency_key},
                lambda: core_reserve_stock(item_id, cantidad, exp_id, hash_id, idempotency_key,
                                           confirm_token))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--transport", choices=["stdio", "sse", "streamable-http"], default="stdio")
    ap.add_argument("--port", type=int, default=8765)
    a = ap.parse_args()
    if a.transport == "stdio":
        mcp.run()
    else:
        os.environ.setdefault("FASTMCP_PORT", str(a.port))
        mcp.run(transport=a.transport)
