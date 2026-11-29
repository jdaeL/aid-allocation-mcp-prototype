# MEMORIA DE ESTADO — PROYECTO GESITI (v3)

**Uso:** pegar o adjuntar este documento al inicio de una conversación nueva, junto con los archivos de la sección 4.
**Corte:** 2 de noviembre de 2026
**Reemplaza a:** `memoria_de_estado_gesiti_v2.md` (corte del 28 de septiembre de 2026)

---

## 1. Objetivo, contexto y alcance vigente

- **Curso:** Gestión de Sistemas y Tecnologías de Información (GESITI, X semestre), EPIS, Universidad Nacional de San Agustín de Arequipa. **Docente:** Dr. R. Fabrizio Calienes Rodriguez.
- **Entregable:** artículo científico de investigación aplicada (*Design Science Research*) con prototipo funcional; plantilla oficial (~14 páginas), notación LaTeX, citas IEEE.
- **Título propuesto (cambió respecto de la v2, a validar):** *Arquitectura Multiagente Basada en Model Context Protocol para la Focalización y Asignación de Recursos en Programas de Asistencia Social: Diseño, Implementación y Validación Funcional de un Prototipo*.
- **Alcance redefinido y aprobado por el equipo (octubre de 2026):**
  - **Dentro:** diseño, implementación y **validación funcional** del prototipo (propiedades de privacidad, integridad y trazabilidad, indicadores V1 a V9), comportamiento operativo descriptivo y caracterización de la problemática con una línea base de reglas (indicadores C1 a C4), sobre 1,000 expedientes sintéticos.
  - **Trabajo futuro:** evaluación cuasiexperimental inferencial (t pareada, McNemar, Holm), línea base humana, datos reales, Locust, SUS, *fuzzy matching*, k-anonimato, PostgreSQL. El protocolo completo está en 8.2 del informe.
- **Pendiente de confirmar con el docente:** que acepta el nuevo alcance, el título y mantener 5.6 como análisis descriptivo.
- **Rol que se le pidió a Claude:** asesor senior de investigación y coautor metodológico.

**Modos de trabajo**

| Modo | Contenido | Estado |
| :--- | :--- | :--- |
| 1 | Informe integral | **Hecho:** `informe_gesiti_v4_1.md` (vigente) |
| 2 | Scripts experimentales | **Hecho** y ampliado con `run_smoke.py` y entorno Docker |
| 3 | Contenido de 8 diapositivas | **Pendiente:** conviene hacerlo sobre la v4.1 y con resultados reales |
| 4 | Implementación del prototipo (fases F0 a F7 de `plan_prototipo_gesiti.md`) | **En curso:** servidor MCP verificado y prueba de humo hecha; falta cliente MCP, grafo y modelo |

## 2. Equipo y roles

| # | Integrante | Rol | Secciones |
| :-- | :--- | :--- | :--- |
| 1 | Joe Flores Choquehuanca | Project Lead y fundamentación | Sec. 1, matriz de consistencia, consolidación |
| 2 | Santiago Callocondo Garay | Estado del arte y metodología | Sec. 2 y 3.1–3.4 |
| 3 | Piero Mejía Ramos | IA y orquestación multiagente | 4.1, 4.2, 4.3, 4.5, 4.6 |
| 4 | Gabriel Llerena Morón | Protocolo MCP y persistencia | 4.4, 4.7, 4.8 |
| 5 | Paolo Ramirez Melendres | Pruebas, rendimiento y resultados | 3.5–3.12 y 5.1–5.6 |

El reparto de tareas del prototipo (sección 7) es una **propuesta**, aún no acordada.

## 3. Decisiones tomadas

- **Stack:** LangGraph (grafo acíclico), MCP SDK sobre JSON-RPC (stdio), SQLite, dataset sintético $n = 1{,}000$ (Faker, semilla 42), pytest, SciPy y statsmodels. **LLM local: decisión pendiente (F0)**; el 70B a 4 bits del diseño original depende de hardware aún no evaluado.
- **Correcciones obligatorias de la v3 (se mantienen):** placeholders para $p$-values; Exactitud Global separada de Sensibilidad de duplicidad; herramientas MCP en dos zonas (A de solo lectura: `query_padron`, `check_subsidio`, `get_stock`; B transaccional: `reserve_stock`, ACID, idempotente, doble confirmación).
- **Cambios de diseño del código (validar con el equipo):** `hash_id` = HMAC-SHA256 con secreto; `reserve_stock()` recibe `hash_id` y revalida por su cuenta; `check_subsidio()` acepta `hash_alt`; tabla `reservas_log` y bitácora JSONL firmada sin PII; familia de Holm de cinco contrastes; decisión de referencia en 4 clases.
- **Rol del LLM (propuesta, D-2):** tres funciones acotadas (elegir y parametrizar herramientas, redactar la justificación, señalar inconsistencias) y un **guardarraíl**: el Supervisor recalcula la decisión por la ruta determinista y, si el modelo la contradice, prevalece la determinista y se registra la discrepancia.
- **Orden de la ruta determinista:** inconsistencia, duplicidad, elegibilidad y asignación (implementado en `run_smoke.py`).
- **Cifras eliminadas del informe** por no tener medición ni fuente: 14.5 min, 12.8 %, 87.2 %, 9.4 %, 1.24 s, 98.4 %, 98.0 %, 1.1 %, 99.86 %, 4.1 y 2,900 exp/s. No reincorporarlas sin respaldo.

## 4. Recursos

### 4.1 Documentos

| Archivo | Descripción |
| :--- | :--- |
| `informe_gesiti_v4_1.md` | **Versión vigente del informe** (sección 5 con datos reales de 5.2 y 5.2.1; el resto con marcadores `[POR EJECUTAR]`) |
| `informe_gesiti_v4.md`, `informe_gesiti_v3.md` | Versiones anteriores, solo historial |
| `plan_prototipo_gesiti.md` | Plan de implementación: decisiones D-1 a D-9, fases F0 a F7, arquitectura, pruebas, riesgos |
| `memoria_de_estado_gesiti_v3.md` | Este documento |
| `revision_estado_del_arte_gesiti.md` | Revisión exploratoria del estado del arte (de la sesión anterior; volver a adjuntarla si se necesita) |
| Adjuntos originales | Informe preliminar, plantilla oficial del docente, memoria inicial y diagramas Mermaid |

### 4.2 Scripts existentes (repositorio `Scripts-experimentales-GESITI`)

| Archivo | Función | Estado |
| :--- | :--- | :--- |
| `welfare_common.py` | Esquema SQL, baremo sintético, HMAC y token de confirmación | Hecho |
| `generate_dataset.py` | Dataset sintético, `welfare.db`, ground truth, canarios de PII y manifiesto | Hecho; ejecutado en Docker |
| `mcp_server.py` | Servidor MCP con Zona A y Zona B | Hecho; **19 de 19 pruebas aprobadas** en Docker (2-nov-2026) |
| `test_mcp_zones.py` | 19 pruebas de zonas, PII, idempotencia, concurrencia y bitácora | Hecho |
| `statistical_test.py` | Protocolo inferencial de 8.2 (t pareada, McNemar, binomial exacta, bootstrap, Holm); modo `--demo` | Hecho; **trabajo futuro** |
| `run_smoke.py` | Prueba de humo de la ruta determinista sin LLM, sobre una copia de la base; deja `smoke_results.csv` | **Nuevo**; ejecutado: 984 de 1,000 |
| `README.md`, `requirements.txt` | Puesta en marcha y dependencias (cotas mínimas) | Hecho |

### 4.3 Infraestructura

| Archivo | Función |
| :--- | :--- |
| `Dockerfile` | Imagen `python:3.11-slim` con las dependencias |
| `docker-compose.yml` | Servicio `app` (monta `./` en `/app` y `./data` en `/data`); servicio opcional `ollama` en el perfil `llm` |
| `.env` / `.env.example` | Claves `WELFARE_HMAC_KEY`, `WELFARE_SUPERVISOR_KEY`, `WELFARE_AUDIT_KEY`; el `.env` no se versiona y todos deben usar las mismas claves de desarrollo |
| `.gitignore` | Debe incluir `.env`, `data/`, `.pytest_cache/`, `__pycache__/`, `smoke_results.csv` |

### 4.4 Scripts planificados (aún no existen)

| Archivo | Fase | Función |
| :--- | :--- | :--- |
| `orchestrator/mcp_client.py` | F2 | Cliente MCP por stdio y adaptadores de herramientas |
| `orchestrator/state.py`, `nodes.py`, `graph.py` | F1, F3 | Estado tipado, nodos y grafo de LangGraph con Supervisor y guardarraíl |
| `orchestrator/llm.py` | F3, F4 | Interfaz de LLM: *mock*, modelo local y, si se acepta, API |
| `orchestrator/pii_audit.py` | F5 | Registro de *prompts* y auditor de canarios (`pii.json`) |
| `baseline/run_baseline.py` | F6 | Línea base de reglas con cotejo exacto |
| `run_batch.py` | F6, F7 | Corrida sobre los 1,000 expedientes y generación de `results.csv` |

## 5. Estado del trabajo

**Verificado con ejecución real (2 de noviembre de 2026, Docker en Windows; resultados idénticos en Linux)**

- 19 de 19 pruebas del servidor aprobadas.
- Dataset generado con `--n 1000 --n-dup 100 --seed 42 --dup-mix 0.4 0.3 0.1 0.2`: 447 aprobados, 403 no elegibles, 100 duplicados, 50 inconsistentes; tipos de duplicado 40, 33, 10 y 17; techo teórico de sensibilidad $0.83$.
- `run_smoke.py`: **984 de 1,000** coincidencias con el ground truth. Normales 700/700, límite 150/150, inconsistentes 50/50, duplicados exactos 40/40, con DNI erróneo 33/33, con apellido erróneo 10/10 y con DNI y apellido erróneos **1/17**.

**Cómo leerlo.** Confirma la integración del flujo, pero **no es un resultado del artículo**: no hay LLM, la referencia es circular (el ground truth sale del mismo baremo) y la tolerancia de inconsistencia del 10 % es una propuesta. Los 16 errores son duplicados indetectables por hash. El 98.4 % coincide numéricamente con una meta antigua por casualidad.

**Observación por confirmar.** El único duplicado «ambos con error» detectado (EXP-0563) tenía el `hash_alt` coincidente. Hipótesis: `typo_apellido` a veces sustituye una letra por la misma. Si se confirma, el techo real de detección es algo mayor que $0.83$.

**Sin ejecutar todavía:** cliente MCP por stdio, grafo y Supervisor, modelo local, auditoría de PII sobre *prompts*, línea base, `results.csv`, corrida final y cualquier métrica C1 a C4 o V4 a V9.

**Informe v4.1:** estructura completa hasta la sección 10, anexos y mapa de estado. Faltan las secciones 6 y 7 (esqueleto), el estado del arte sistemático, las fuentes de 1.3 y las cifras de 5.1, 5.3 y 5.4.

## 6. Entorno y cómo reproducir (Windows, `cmd`)

```bat
docker compose build
docker compose run --rm app python generate_dataset.py --n 1000 --n-dup 100 --seed 42 --out /data --dup-mix 0.4 0.3 0.1 0.2
docker compose run --rm app pytest -q test_mcp_zones.py
docker compose run --rm app python run_smoke.py --data /data --limit 50
docker compose run --rm app python run_smoke.py --data /data
```

**Tropiezos ya encontrados (evitarlos)**

- `mkdir -p` no existe en `cmd` (creó una carpeta `-p`); usar `mkdir data` o dejar que Docker la cree.
- La barra `\` de continuación de línea es de bash; en `cmd` el comando va en **una sola línea** (o con `^`).
- `python mcp_server.py` por stdio se queda esperando entrada: es lo normal, se cierra con `Ctrl+C` y no hace falta lanzarlo a mano.
- Un archivo guardado como `run_smoke,py` (con coma) no lo encuentra Python; renombrar con `ren "run_smoke,py" run_smoke.py`.
- Si las claves difieren entre integrantes, los hashes y el dataset salen distintos; comparar los hashes de `dataset_manifest.json`.
- Mantener el repositorio dentro de WSL si se usa Docker Desktop, para evitar lentitud en los volúmenes.

## 7. Reparto propuesto (no acordado)

| Integrante | Prototipo | Informe |
| :--- | :--- | :--- |
| Joe | Coordinar decisiones, consultas al docente y tablero | Consolidar, Resumen, secciones 7 y 9, diapositivas |
| Santiago | Regla de la línea base con Paolo (D-7) | Búsqueda sistemática con PRISMA, marcas «[verificar]», fuentes de 1.3, secciones 2 y 3 |
| Piero | F1, F3 y F4 (ruta crítica) | 4.5, 4.6 y 4.9 |
| Gabriel | F2 (cliente MCP), F5 (auditoría de PII), fijar versión del SDK, confirmar la hipótesis de `typo_apellido` | 4.4, 4.7 y 4.8 |
| Paolo | F6 y F7 | Sección 5 y 8.2; coherencia de cifras |

**Revisión cruzada:** Joe con Santiago; Gabriel con Piero; Joe y Santiago revisan la 5.6 de Paolo. **F0 (hardware y modelo)** necesita responsable: quien tenga acceso a la GPU, con Paolo de apoyo.

## 8. Decisiones abiertas

| ID | Decisión | Estado |
| :--- | :--- | :--- |
| D-1 | Hardware y modelo de lenguaje | **Abierta** (F0); datos de GPU, RAM y acceso a laboratorio pendientes |
| D-2 | Rol del LLM y guardarraíl | Propuesta; ratificar |
| D-3 | Mezcla de duplicados `0.4 0.3 0.1 0.2` | **Adoptada de forma provisional** en la prueba de humo; ratificar |
| D-4 | Cantidad de duplicados (100) | Propuesta de mantener |
| D-5 | Tolerancia de inconsistencia (10 %) | Usada en `run_smoke.py`: 900/900 en normales, límite e inconsistentes; ratificar |
| D-6 | Precedencia de reglas | Implementada en `run_smoke.py`; ratificar |
| D-7 | Regla de la línea base (cotejo exacto) | **Abierta** |
| D-8 | Versión del SDK de MCP | Docker usa la rama 2.x; **registrar la versión exacta** |
| D-9 | El LLM no es la fuente de la decisión final | Propuesta; ratificar |

**Consultas al docente:** aceptación del nuevo alcance y del título; LLM local frente a API; aceptabilidad del dataset sintético y necesidad de SUS.

## 9. Siguientes pasos

1. **Ahora:** subir al repositorio `informe_gesiti_v4_1.md` y esta memoria; confirmar que los demás integrantes reproducen 984/1000.
2. **Segundo paso acordado:** cliente MCP por stdio (F2), para que cada llamada viaje por el protocolo al servidor real, con la misma prueba de humo como referencia.
3. Después: grafo con LLM *mock* (F3), F0 en paralelo, auditoría de PII (F5), línea base y `results.csv` (F6), corrida final (F7).
4. Informe: completar secciones 5 a 7 con resultados reales, quitar los marcadores y preparar las diapositivas (MODO 3).

## 10. Cómo retomar en una conversación nueva

1. Adjuntar esta memoria, `informe_gesiti_v4_1.md`, `plan_prototipo_gesiti.md` y, si se trabaja el código, `welfare_common.py`, `generate_dataset.py`, `mcp_server.py`, `test_mcp_zones.py`, `run_smoke.py` y los archivos de Docker.
2. Indicar la tarea: por ejemplo «cliente MCP por stdio (F2)», «grafo con LLM mock (F3)» o «MODO 3: diapositivas».
3. **Reglas que se mantienen:** notación LaTeX; ningún valor $p$ ni cifra de resultados inventados (solo marcadores `[POR EJECUTAR]` hasta que exista la corrida); cifras provisionales marcadas †; no afirmar ausencia de literatura sin búsqueda sistemática; todo comando probado se reporta con su salida real y lo no probado se marca como no ejecutado.
