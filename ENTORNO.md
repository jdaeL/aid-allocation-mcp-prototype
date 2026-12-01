# ENTORNO — Docker, comandos y tropiezos conocidos

## Stack
Python 3.11 (imagen `python:3.11-slim`), Docker Compose, `pytest` 9.2.0, SDK de MCP rama 2.x *(registrar versión exacta con `docker compose run --rm app pip freeze`)*, Faker, NumPy, pandas, SciPy, statsmodels, Pydantic 2.14.2 (I2-2) y LangGraph 1.2.24 (I2-3).

I2-5 usa AnyIO 4.16.0 para adaptar el cliente asíncrono del SDK a `ToolClient`. La prueba por stdio usó el SDK de MCP 2.3.0.

`codigo/requirements.lock` registra las versiones exactas de la imagen Linux de las corridas con Python 3.11.18, MCP 2.3.0 y LangGraph 1.2.24. Para recrear las dependencias de ese entorno, usar `python -m pip install -r requirements.lock` desde `codigo/` dentro de Linux con Python 3.11. [Captura y verificación](04_Evidencia/I0/I0-4.txt)

## Variables de entorno (solo nombres; los valores están en `.env`, que no se lee ni se sube)
`WELFARE_HMAC_KEY` · `WELFARE_SUPERVISOR_KEY` · `WELFARE_AUDIT_KEY` · en Docker: `WELFARE_DB=/data/welfare.db`, `WELFARE_AUDIT_LOG=/data/audit_log.jsonl`

## Volúmenes
`./` → `/app` · `./data` → `/data`

## Comandos (Windows `cmd`, **una sola línea**)
```bat
copy .env.example .env
if not exist data mkdir data
docker compose build
docker compose run --rm app python generate_dataset.py --n 1000 --n-dup 100 --seed 42 --out /data --dup-mix 0.4 0.3 0.1 0.2
docker compose run --rm app pytest -q test_mcp_zones.py
docker compose run --rm app python run_smoke.py --data /data
docker compose run --rm app python run_graph.py --llm mock --client stdio --data /data/I1-4/S
docker compose run --rm app python run_graph.py --llm mock --client stdio --data /data/I1-4/S --pii-dir /data/I3-1/S
docker compose run --rm app python -m baseline.run_baseline --data /data/I1-4/S --out /data/base_results_S.csv
docker compose run --rm app python run_batch.py --fuente S --data /data/I1-4/S --client stdio --out /data/I4 --pii-dir /data/I4/pii/S
docker compose run --rm app python run_batch.py --fuente C --data /data/I1-4/C --client stdio --out /data/I4 --pii-dir /data/I4/pii/C
docker compose run --rm app python demo_bitacora.py --data /data
```

## Salidas esperadas
| Comando | Debe mostrar |
| :--- | :--- |
| `generate_dataset.py` | 447 / 403 / 100 / 50; duplicados 40/33/10/17; `Techo teórico... 0.83` |
| `pytest` | `19 passed` |
| `run_smoke.py` | `984/1000 (98.4%)`; 16 duplicados aprobados por error |
| `demo_bitacora.py` | `CONFIRMED`, luego `idempotente: true`; `TOKEN_INVALIDO`; error ante `12345678`; «¿Aparece el hash_id o el exp_id en claro...? NO» |

## Tropiezos conocidos
| Síntoma | Causa | Qué hacer |
| :--- | :--- | :--- |
| `unrecognized arguments: \` | Barra de continuación de bash en `cmd` | Comando en una sola línea |
| `mkdir -p` crea carpeta `-p` | `-p` es de Linux | `if not exist data mkdir data` |
| `can't open file '/app/run_smoke.py'` | Archivo ausente o mal nombrado (`run_smoke,py`) | Renombrar |
| `python mcp_server.py` se queda esperando | Servidor stdio espera entrada | `Ctrl+C`; no hace falta lanzarlo a mano |
| Resultados distintos entre integrantes | Claves o versiones distintas | Mismas tres claves y mismas versiones; comparar `dataset_manifest.json` |
| `docker compose run` lento | Repositorio en carpeta de Windows con WSL2 | Mantener el repositorio dentro de WSL |

## Reglas para agentes
- Cada ejecución destructiva (`rm`, borrar `data/`) requiere confirmación humana.
- `smoke_results.csv`, `data/`, `.env` y `.pytest_cache/` van en `.gitignore`.
- Los agentes con red limitada no pueden descargar la ENAHO: la descarga la hace una persona (H1).
