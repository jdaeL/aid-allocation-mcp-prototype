# G2 — Registro del congelamiento del código

**Estado:** conforme L2 (Piero) y L4 (Paolo) · preparado el 29 de noviembre de 2026; conformidad L4 registrada el 30 de noviembre de 2026

## Qué se congela

- **Commit:** `411019885c6b0a1164636249febd77e7c2f533d3` (I3-3), fusionado a `main` en `31e9f8d` (PR #2). Entre ambos no hay cambios en `codigo/`.
- **Alcance:** todo `codigo/` en ese commit, es decir:
  - el servidor MCP y el generador;
  - el orquestador (`tools`, `state`, `llm`, `nodes`, `graph`, `mcp_client`, `pii_audit`);
  - `run_graph.py`, `run_batch.py` y `baseline/`.
- **Agregado después:** solo `codigo/analisis_descriptivo.py` (I4-3). Lee los CSV y no participa en las corridas.
- **Agregado después, propuesta del 1 de diciembre de 2026 (rama `fase/V2-articulo`, pendiente de la conformidad de Paolo):** `codigo/analisis_focalizacion.py` (V2-1). Lee el ZIP de la ENAHO y escribe agregados; no participa en las corridas. Entre `4110198` y la rama solo difieren estos dos scripts de análisis (`git diff --stat 4110198 HEAD -- codigo/`).
- **Configuración de las corridas:** Python 3.11.18, MCP 2.3.0, LangGraph 1.2.24, `MockLLM`, cliente MCP por `stdio` y tolerancia de ingreso 0.10.

## Corridas hechas con este commit

| Fuente | Evidencia | Línea base | Prototipo | PII (tokens) | `results` SHA-256 | Auditoría SHA-256 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S | [I4-1](../I4/I4-1.txt) | 900/1000 | 984/1000 | 0/31.684 | `af61043be3002e72394ac023e9c66289601eeaec1075a349d5ca9bdf1dcb7c54` | `c1c0f15fd3d80a0f95a2630397dfbb612140757528ccc00b276e67f3d4f842d2` |
| C | [I4-2](../I4/I4-2.txt) | 900/1000 | 986/1000 | 0/26.662 | `e5b67800dc6f886e09f04c40e9eb3be7822ccf0a01de048ef04e3d836970629c` | `81d8c0a267cd88c6f1df1c8b05fb87984d77021d4436f0be605c5d3cef65b1cc` |

En ninguna de las dos fuentes hubo decisiones `ERROR` ni discrepancias entre el modelo y el guardarraíl.

## Reproducción en un segundo equipo

La corrida S se repitió en el equipo de Piero con el mismo código y las mismas versiones ([G2-1](G2-1_reproduccion_S_piero.txt)):
- Coincidencias y distribución de decisiones iguales a I4-1: línea base 900/1000 y prototipo 984/1000.
- 0 `ERROR`, 0 discrepancias y la misma auditoría de PII (0/31.684).

El hash del CSV es distinto por dos razones:
- los tiempos por expediente cambian en cada corrida;
- el lote se generó con las claves de desarrollo de `.env.example`, distintas de las usadas en I4-1.

La fuente C no se reprodujo, porque requiere los datos de la ENAHO, que no están en el repositorio.

La corrida S también se reprodujo en el equipo de Paolo (WSL2 Ubuntu Linux, Python 3.12.3, MCP 2.3.0, LangGraph 1.2.24, Pydantic 2.14.2, [G2-3](G2-3_reproduccion_S_paolo.txt)) tras verificar que entre `4110198` y `HEAD` únicamente se añadió `codigo/analisis_descriptivo.py`:
- Coincidencias y distribución de decisiones iguales a I4-1 y G2-1: línea base `900/1000` y prototipo `984/1000`.
- `0 ERROR`, `0` discrepancias, `0/31.684` tokens de PII, `ground_truth.csv` bit a bit idéntico (`ffc1fcb58b364d484cdd035d1654e70d113bf53283f1d191aca7941f869f327f`) y tablas descriptivas iguales a `04_Evidencia/I4/tablas_S.md`.
- La fuente C no se reprodujo por no estar los microdatos ENAHO en el repositorio.

## Regla desde este registro

- Un cambio en `codigo/` que afecte las corridas **invalida I4-1 e I4-2**. Obliga a repetir ambas corridas y a registrar un congelamiento nuevo. Esto aplica a todo `codigo/` menos `analisis_descriptivo.py` y los cambios solo de documentación.
- Las observaciones del autor sobre F1 se resolvieron sin cambiar código: ver `02_Plan/especificacion_F1_gesiti.md`, versión 1.1, en la rama `fase/I2-nucleo`.

## Pendientes que no bloquean G2

- **D-8:** `codigo/requirements.txt` pide `mcp>=1.2`, pero las corridas usaron la 2.3.0. Hay que fijarla con I0-4 (`requirements.lock`).
- **`contratos/CONTRATOS.md`:** debe admitir `ERROR` en `proto_decision`. Hubo 0 casos en S y en C.
- **`.gitignore` de la raíz:** ignora `codigo/`. Un archivo nuevo en esa carpeta no entra con un `git add` normal.

## Conformidad

| Carril | Persona | Conformidad | Fecha |
| :--- | :--- | :--- | :--- |
| L2 | Piero | Conforme, sin cambios | 2026-11-29 |
| L4 | Paolo | Conforme, sin cambios | 2026-11-30 |
