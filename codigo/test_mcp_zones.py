"""
test_mcp_zones.py — Pruebas de integración de las zonas de privilegio (pytest).

Cubre los indicadores del OE2 (Matriz de consistencia): 0 escrituras desde la Zona A,
idempotencia de reserve_stock(), rechazo de PII y trazabilidad sin PII.
Ejecutar:  pytest -q test_mcp_zones.py
"""
import json
import sqlite3
import threading

import pytest

import welfare_common as wc

VALID_HASH = "ab" * 16


@pytest.fixture()
def env(tmp_path, monkeypatch):
    monkeypatch.setenv("WELFARE_HMAC_KEY", "k-test")
    monkeypatch.setenv("WELFARE_SUPERVISOR_KEY", "k-sup")
    monkeypatch.setenv("WELFARE_AUDIT_KEY", "k-aud")
    db = tmp_path / "w.db"
    monkeypatch.setenv("WELFARE_DB", str(db))
    monkeypatch.setenv("WELFARE_AUDIT_LOG", str(tmp_path / "audit.jsonl"))
    monkeypatch.setenv("WELFARE_FECHA_REF", "2026-09-01")
    con = sqlite3.connect(db)
    con.executescript(wc.SCHEMA)
    elegible = ("a" * 32, "b" * 32)          # ingreso bajo -> elegible
    no_eleg = ("c" * 32, "d" * 32)           # ingreso alto -> no elegible
    con.execute("INSERT INTO beneficiarios_anon VALUES (?,?,?,?,?,?,?)", (*elegible, 1, 400.0, 5, 0, "Sector_Sur"))
    con.execute("INSERT INTO beneficiarios_anon VALUES (?,?,?,?,?,?,?)", (*no_eleg, 5, 5000.0, 2, 0, "Sector_Sur"))
    con.execute("INSERT INTO almacen_inventario VALUES (101,'Canasta',3,'Sector_Sur')")
    con.commit(); con.close()
    import mcp_server
    return mcp_server, elegible[0], no_eleg[0], tmp_path


def token(exp, h, item=101, q=1):
    return wc.make_confirm_token(exp, h, item, q, key=b"k-sup")


# ---------------------------------------------------------------- Zona A
def test_zona_a_no_puede_escribir(env):
    m, h, _, _ = env
    with pytest.raises(sqlite3.OperationalError):
        con = m.ro_conn()
        con.execute("UPDATE almacen_inventario SET stock_disponible = 0")
    with pytest.raises(m.ToolError) as e:
        m.ro_select("DELETE FROM almacen_inventario")
    assert e.value.code == "ZONA_A_SOLO_LECTURA"


def test_zona_a_lectura_funciona(env):
    m, h, _, _ = env
    assert m.core_query_padron(h)["encontrado"] is True
    assert m.core_get_stock("Sector_Sur")["items"][0]["stock_disponible"] == 3
    assert m.core_check_subsidio(h)["subsidio_vigente"] is False


@pytest.mark.parametrize("valor", ["12345678", "juan@example.org", "987654321", "a" * 31, "A" * 32, ""])
def test_rechaza_pii_y_formatos_invalidos(env, valor):
    m, *_ = env
    with pytest.raises(m.ToolError):
        m.core_query_padron(valor)


def test_rechaza_pii_en_campos_de_texto(env):
    m, *_ = env
    with pytest.raises(m.ToolError) as e:
        m.core_get_stock("Sector_12345678")
    assert e.value.code in ("PII_RECHAZADO", "ARGUMENTO_INVALIDO")


def test_hash_con_ocho_digitos_no_es_falso_positivo(env):
    m, *_ = env
    assert m.core_query_padron("12345678" + "ab" * 12)["encontrado"] is False   # formato válido, no hallado


def test_check_subsidio_detecta_por_hash_alt(env, tmp_path):
    m, h, _, _ = env
    con = sqlite3.connect(m.db_path())
    con.execute("INSERT INTO padron_historico (hash_id,hash_alt,programa_nombre,fecha_otorgamiento,estado_subsidio)"
                " VALUES (?,?,?,?,?)", ("e" * 32, "f" * 32, "X", "2026-06-01", "ACTIVO"))
    con.commit(); con.close()
    assert m.core_check_subsidio(h)["subsidio_vigente"] is False
    assert m.core_check_subsidio(h, "f" * 32)["subsidio_vigente"] is True      # duplicado con DNI errado
    assert m.core_check_subsidio(h, "f" * 32, ventana_meses=1)["subsidio_vigente"] is False


# ---------------------------------------------------------------- Zona B
def test_reserve_ok_e_idempotente(env):
    m, h, _, _ = env
    args = dict(item_id=101, cantidad=1, exp_id="EXP-0001", hash_id=h,
                idempotency_key="1" * 32, confirm_token=token("EXP-0001", h))
    r1 = m.core_reserve_stock(**args)
    r2 = m.core_reserve_stock(**args)                       # reintento
    assert r1["status"] == "CONFIRMED" and r1["idempotente"] is False
    assert r2["reserva_id"] == r1["reserva_id"] and r2["idempotente"] is True
    assert m.core_get_stock("Sector_Sur")["items"][0]["stock_disponible"] == 2   # descontó una sola vez


def test_token_invalido(env):
    m, h, _, _ = env
    with pytest.raises(m.ToolError) as e:
        m.core_reserve_stock(101, 1, "EXP-0001", h, "1" * 32, "0" * 64)
    assert e.value.code == "TOKEN_INVALIDO"


def test_token_de_otro_expediente_no_sirve(env):
    m, h, _, _ = env
    with pytest.raises(m.ToolError) as e:
        m.core_reserve_stock(101, 1, "EXP-0002", h, "1" * 32, token("EXP-0001", h))
    assert e.value.code == "TOKEN_INVALIDO"


def test_revalidacion_bloquea_no_elegible_aun_con_token_valido(env):
    m, _, h_no, _ = env
    with pytest.raises(m.ToolError) as e:
        m.core_reserve_stock(101, 1, "EXP-0003", h_no, "2" * 32, token("EXP-0003", h_no))
    assert e.value.code == "REVALIDACION_FALLIDA"
    assert m.core_get_stock("Sector_Sur")["items"][0]["stock_disponible"] == 3   # sin escritura


def test_un_expediente_una_reserva(env):
    m, h, _, _ = env
    m.core_reserve_stock(101, 1, "EXP-0001", h, "1" * 32, token("EXP-0001", h))
    with pytest.raises(m.ToolError) as e:
        m.core_reserve_stock(101, 1, "EXP-0001", h, "3" * 32, token("EXP-0001", h))
    assert e.value.code == "EXPEDIENTE_YA_RESERVADO"


def test_clave_idempotencia_reutilizada_en_otro_expediente(env):
    m, h, _, _ = env
    m.core_reserve_stock(101, 1, "EXP-0001", h, "1" * 32, token("EXP-0001", h))
    with pytest.raises(m.ToolError) as e:
        m.core_reserve_stock(101, 1, "EXP-0002", h, "1" * 32, token("EXP-0002", h))
    assert e.value.code == "IDEMPOTENCY_CONFLICT"


def test_stock_nunca_negativo_bajo_concurrencia(env):
    m, h, _, tmp = env
    con = sqlite3.connect(m.db_path()); con.execute("UPDATE almacen_inventario SET stock_disponible=3"); con.commit(); con.close()
    resultados = []

    def worker(i):
        exp = f"EXP-{100 + i:04d}"
        try:
            resultados.append(m.core_reserve_stock(101, 1, exp, h, f"{i:032x}", token(exp, h))["status"])
        except m.ToolError as ex:
            resultados.append(ex.code)

    hilos = [threading.Thread(target=worker, args=(i,)) for i in range(10)]
    [t.start() for t in hilos]; [t.join() for t in hilos]
    assert resultados.count("CONFIRMED") == 3 and resultados.count("SIN_STOCK") == 7
    assert m.core_get_stock("Sector_Sur")["items"][0]["stock_disponible"] == 0


# ---------------------------------------------------------------- trazabilidad
def test_bitacora_firmada_sin_pii(env):
    m, h, _, tmp = env
    m.query_padron(h)
    m.reserve_stock(101, 1, "EXP-0001", h, "1" * 32, token("EXP-0001", h))
    lineas = [json.loads(l) for l in open(tmp / "audit.jsonl")]
    assert len(lineas) == 2 and {l["zona"] for l in lineas} == {"A", "B"}
    texto = (tmp / "audit.jsonl").read_text()
    assert h not in texto and "EXP-0001" not in texto            # solo digest de argumentos
    assert all(len(l["firma"]) == 64 for l in lineas)
