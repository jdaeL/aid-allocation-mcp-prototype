# Scripts experimentales GESITI (MODO 2)

| Archivo | Función |
| :--- | :--- |
| `welfare_common.py` | Esquema SQL, baremo sintético, HMAC de anonimización, token de confirmación |
| `generate_dataset.py` | Dataset sintético (n = 1,000) + `welfare.db` + ground truth |
| `mcp_server.py` | Servidor MCP: Zona A (solo lectura) y Zona B (`reserve_stock` ACID, idempotente) |
| `test_mcp_zones.py` | 19 pruebas pytest de zonas, PII, idempotencia, concurrencia y bitácora |
| `statistical_test.py`| Sección 5.6: t pareada, McNemar, binomial exacta, bootstrap, Holm |

## Puesta en marcha

```bash
pip install -r requirements.txt
export WELFARE_HMAC_KEY='...' WELFARE_SUPERVISOR_KEY='...' WELFARE_AUDIT_KEY='...'   # secretos distintos
python generate_dataset.py --n 1000 --n-dup 100 --seed 42 --out data
pytest -q test_mcp_zones.py
WELFARE_DB=data/welfare.db WELFARE_AUDIT_LOG=data/audit_log.jsonl python mcp_server.py   # stdio
```

Sin las variables de clave los módulos usan claves de desarrollo y emiten una advertencia.

## Cómo conecta el orquestador

El grafo recibe solo `expedientes_anon.jsonl` (nunca el CSV con PII). El Supervisor emite el token
solo si Clasificador y Auditor aprobaron:

```python
from welfare_common import make_confirm_token
token = make_confirm_token(exp_id, hash_id, item_id, cantidad)
# luego: reserve_stock(item_id, cantidad, exp_id, hash_id, idempotency_key, confirm_token=token)
```

Las herramientas devuelven `{"error": "<CODIGO>", ...}` ante validación fallida, token inválido,
revalidación fallida, falta de stock, etc.; no lanzan excepciones al LLM.

## Formato de `results.csv` (entrada de `statistical_test.py`)

`exp_id, t_base_s, base_decision, t_proto_s, proto_decision`, con decisiones en
`APROBADO | RECHAZADO_NO_ELEGIBLE | RECHAZADO_DUPLICADO | OBSERVADO_INCONSISTENTE`.
**Los ejecutores de la línea base y del grafo (no incluidos aquí) deben producir este archivo**, midiendo
con `time.perf_counter()` el mismo lote de 1,000 expedientes. Opcional: `pii.json` con
`{"tokens_pii": k, "tokens_total": N}` de la auditoría de prompts (comparar contra `pii_canaries.json`).

```bash
python statistical_test.py --results results.csv --gt data/ground_truth.csv --pii pii.json
python statistical_test.py --gt data/ground_truth.csv --demo      # SOLO prueba del script (datos sintéticos)
```

## Decisiones de implementación que el equipo debe validar

1. **`hash_id` = HMAC-SHA256 con secreto** (truncado a 32 hex), no SHA-256 simple.
2. **`reserve_stock()` recibe además `hash_id`**, para que el servidor revalide elegibilidad y ausencia de subsidio por su cuenta (segunda confirmación). El informe v3 ya refleja este cambio.
3. **`check_subsidio()` acepta `hash_alt`** (HMAC de apellido paterno normalizado + fecha de nacimiento) para detectar duplicados con DNI mal digitado.
4. **Decisiones de referencia (4 clases)** en el ground truth; la *Exactitud Global* es la proporción de expedientes con decisión correcta.
5. **Mezcla de duplicados por defecto** (50 % exacto, 40 % DNI con error, 10 % apellido con error, 0 % ambos con error): con solo claves hash, el auditor detecta **100/100 duplicados sin falsos positivos** en el dataset de prueba (semilla 42). Es decir, el 98.0 % del informe no sería un resultado informativo con este diseño. Opciones: `--dup-mix 0.4 0.3 0.1 0.2` (incluye duplicados con DNI y apellido erróneos, indetectables por hash), o agregar una herramienta de coincidencia difusa. `dataset_manifest.json` informa el techo teórico.
6. **Duplicados:** por defecto 100 (informe v3). Para respaldar «> 95 %» con 98 % observado hacen falta unos 200 (`--n-dup 200`; informe 5.6.5).
7. **Baremo sintético**: línea de pobreza S/ 500 per cápita y umbrales 0.50/0.75 son parámetros de simulación, no oficiales.
8. **Familia de Holm** = 5 contrastes (C1–C5); la tasa de exclusión errónea se reporta como exploratoria.
9. Esta entrega **no incluye** el ejecutor de la línea base, el grafo LangGraph ni el cálculo de *throughput* (Locust).
