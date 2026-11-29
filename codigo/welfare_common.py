"""
welfare_common.py — utilidades compartidas del prototipo GESITI.

Contiene: esquema SQLite, baremo normativo sintético, funciones de anonimización
perimetral (HMAC-SHA256) y firma del token de confirmación de reserve_stock().

IMPORTANTE (datos sintéticos): los parámetros del baremo NO son los oficiales del
SISFOH/MIDIS; son parámetros de simulación documentados en el artículo (sección 3.4).
"""
from __future__ import annotations

import hashlib
import hmac
import os
import re
import unicodedata
import warnings

# ---------------------------------------------------------------- parámetros
LINEA_POBREZA_PC = 500.0       # S/ por persona-mes (parámetro sintético)
UMBRAL_POBREZA = 0.50          # score >= umbral  -> elegible normativo
UMBRAL_EXTREMA = 0.75          # score >= umbral  -> POBREZA_EXTREMA
VENTANA_MESES = 6
ALMACENES = ["Sector_Sur", "Sector_Norte", "Sector_Este", "Sector_Oeste", "Sector_Centro"]

DECISIONES = ("APROBADO", "RECHAZADO_NO_ELEGIBLE", "RECHAZADO_DUPLICADO", "OBSERVADO_INCONSISTENTE")

# ---------------------------------------------------------------- esquema SQL
SCHEMA = """
CREATE TABLE IF NOT EXISTS beneficiarios_anon (
    hash_id TEXT PRIMARY KEY,
    hash_alt TEXT NOT NULL,
    quintil_pobreza INTEGER NOT NULL,
    ingreso_mensual_estimado REAL NOT NULL,
    carga_familiar INTEGER NOT NULL,
    discapacidad_flag INTEGER NOT NULL,
    zona_geografica TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS padron_historico (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hash_id TEXT NOT NULL,
    hash_alt TEXT NOT NULL,
    programa_nombre TEXT NOT NULL,
    fecha_otorgamiento TEXT NOT NULL,          -- ISO YYYY-MM-DD
    estado_subsidio TEXT NOT NULL              -- ACTIVO | CERRADO
);
CREATE INDEX IF NOT EXISTS ix_padron_hash ON padron_historico(hash_id);
CREATE INDEX IF NOT EXISTS ix_padron_alt  ON padron_historico(hash_alt);
CREATE TABLE IF NOT EXISTS almacen_inventario (
    item_id INTEGER PRIMARY KEY,
    tipo_recurso TEXT NOT NULL,
    stock_disponible INTEGER NOT NULL CHECK (stock_disponible >= 0),
    almacen_distrital TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS reservas_log (
    reserva_id TEXT PRIMARY KEY,
    idempotency_key TEXT NOT NULL UNIQUE,
    exp_id TEXT NOT NULL UNIQUE,               -- una reserva por expediente
    hash_id TEXT NOT NULL,
    item_id INTEGER NOT NULL,
    cantidad INTEGER NOT NULL CHECK (cantidad > 0),
    firma_hmac TEXT NOT NULL,
    estado TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""

# ---------------------------------------------------------------- claves
def _key(env: str, default: bytes) -> bytes:
    val = os.environ.get(env)
    if val:
        return val.encode()
    warnings.warn(f"{env} no definida: se usa una clave de DESARROLLO. "
                  f"No usar así fuera del laboratorio.", stacklevel=2)
    return default

def hmac_key() -> bytes:          # anonimización perimetral (pepper)
    return _key("WELFARE_HMAC_KEY", b"dev-only-hmac-key")

def supervisor_key() -> bytes:    # firma de confirm_token (la emite el Supervisor)
    return _key("WELFARE_SUPERVISOR_KEY", b"dev-only-supervisor-key")

def audit_key() -> bytes:         # firma de bitácora y de reservas
    return _key("WELFARE_AUDIT_KEY", b"dev-only-audit-key")

# ---------------------------------------------------------------- anonimización
def _norm(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Z]", "", t.upper())

def hash_id_from_dni(dni: str, key: bytes | None = None) -> str:
    """Identificador seudónimo: HMAC-SHA256 con secreto (no SHA-256 simple: un DNI de
    8 dígitos tiene solo 1e8 combinaciones y se revertiría por fuerza bruta)."""
    key = key or hmac_key()
    return hmac.new(key, f"dni:{dni}".encode(), hashlib.sha256).hexdigest()[:32]

def hash_alt(apellido_paterno: str, fecha_nacimiento: str, key: bytes | None = None) -> str:
    """Clave de bloqueo tolerante a errores de digitación del DNI."""
    key = key or hmac_key()
    base = f"alt:{_norm(apellido_paterno)}|{fecha_nacimiento}"
    return hmac.new(key, base.encode(), hashlib.sha256).hexdigest()[:32]

def make_confirm_token(exp_id: str, hash_id: str, item_id: int, cantidad: int,
                       key: bytes | None = None) -> str:
    """El Supervisor de LangGraph emite este token solo si Clasificador y Auditor aprobaron."""
    key = key or supervisor_key()
    msg = f"{exp_id}|{hash_id}|{int(item_id)}|{int(cantidad)}".encode()
    return hmac.new(key, msg, hashlib.sha256).hexdigest()

# ---------------------------------------------------------------- baremo sintético
def _clip(x: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return max(lo, min(hi, x))

def score_vulnerabilidad(ingreso_mensual: float, integrantes: int, discapacidad: int) -> float:
    pc = ingreso_mensual / max(1, integrantes)
    s = (0.6 * _clip(1 - pc / (2 * LINEA_POBREZA_PC))
         + 0.2 * _clip((integrantes - 1) / 6)
         + 0.2 * (1 if discapacidad else 0))
    return round(s, 4)

def nivel_desde_score(s: float) -> str:
    if s >= UMBRAL_EXTREMA:
        return "POBREZA_EXTREMA"
    if s >= UMBRAL_POBREZA:
        return "POBRE"
    return "NO_POBRE"

def elegible_normativo(s: float) -> bool:
    return s >= UMBRAL_POBREZA

def quintil_desde_ingreso_pc(pc: float) -> int:
    cortes = [0.5, 0.9, 1.4, 2.2]          # múltiplos de la línea de pobreza (sintético)
    r = pc / LINEA_POBREZA_PC
    return 1 + sum(r > c for c in cortes)
