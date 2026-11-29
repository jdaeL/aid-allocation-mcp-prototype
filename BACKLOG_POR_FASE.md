# BACKLOG POR FASE

Carriles: **L1** Datos · **L2** Orquestación · **L3** Servidor, PII e ingesta · **L4** Línea base y corridas · **L5** Terreno e informe.
`(a crear)` = el archivo o comando aún no existe. Todos los comandos van en una línea; en Docker, ver `ENTORNO.md`.

## I0 — Terreno (L5 y todos)
| ID | Tarea | Criterio de salida |
| :--- | :--- | :--- |
| I0-1 | Colocar en la carpeta los archivos del traspaso y los documentos de referencia (`00_INDICE.md`) | Todos los archivos del índice existen |
| I0-2 | Cada integrante ejecuta la verificación del ambiente y reporta (`ENTORNO.md`) | Reporte de los 5 con `19 passed` y `984/1000`; salida archivada en `04_Evidencia/I0/` |
| I0-3 | Prueba de lectura: sesión nueva de un agente resume el estado y la siguiente tarea | El resumen coincide con `ESTADO.md` |
| I0-4 | Generar `requirements.lock` con `pip freeze` y anotar versiones en `ENTORNO.md` | Archivo creado y versiones registradas |

## I1 — Datos, fuente C (L1)
| ID | Tarea | Criterio de salida |
| :--- | :--- | :--- |
| I1-1 | **[H1]** Una persona descarga la ENAHO a `03_Datos_publicos/enaho/<año>/` y anota año, módulos, URL y fecha | Archivos presentes y registro en `DATOS.md` |
| I1-2 | **[H2]** Leer el diccionario y completar el mapeo de variables de `DATOS.md` | Mapeo aprobado por una persona |
| I1-3 | `codigo/build_perfiles.py`: produce `perfiles_real.csv` según el contrato | Faltantes conservados en el CSV, marco de muestreo completo en ingreso, integrantes y discapacidad, resumen estadístico guardado y filtros documentados |
| I1-4 | `generate_dataset.py --perfiles-csv <ruta>` (a crear): usa los perfiles como entrada y conserva la inyección de duplicados, límites e inconsistencias | Genera 1,000 expedientes; manifiesto con `fuente: C`; **`pytest` sigue en 19 passed** |
| I1-5 | Procedencia y cita IEEE en `DATOS.md` | Sección completa |
| I1-6 | *(opcional)* Fuente D (CadÚnico): go o no-go el martes 1 dic | Decisión anotada en `DECISIONES.md` |

## I2 — Núcleo (L2 y L3)
| ID | Tarea | Carril | Criterio de salida |
| :--- | :--- | :--- | :--- |
| I2-1 | `orchestrator/tools.py` (a crear): interfaz `ToolClient` + `DirectClient` (envuelve las funciones `core_*` del servidor) | L2 | Reproduce `run_smoke.py`: 984/1000 |
| I2-2 | `orchestrator/state.py` (Pydantic) y `llm.py` (interfaz + modelo simulado) | L2 | Importables; pruebas unitarias del esquema |
| I2-3 | `nodes.py` y `graph.py` (LangGraph) con Supervisor y guardarraíl | L2 | `run_graph.py --llm mock` (a crear): 984/1000 y 0 discrepancias |
| I2-4 | Prueba del guardarraíl: un modelo simulado que se equivoca a propósito | L2 | Prevalece la ruta determinista; la discrepancia se cuenta |
| I2-5 | `orchestrator/mcp_client.py` (a crear): `StdioClient` con la misma interfaz | L3 | El grafo con `StdioClient` da 984/1000 |
| I2-6 | **[H3]** Modelo real tras la interfaz *(opcional)* | L2, L4 | Tasa de salida válida y tiempos medidos; si no, el modelo simulado se declara como limitación |

## I3 — Controles (L3 y L4)
| ID | Tarea | Carril | Criterio de salida |
| :--- | :--- | :--- | :--- |
| I3-1 | `orchestrator/pii_audit.py` (a crear): registra prompts y argumentos y busca canarios | L3 | Un canario inyectado a propósito **se detecta**; `pii.json` generado |
| I3-2 | `baseline/run_baseline.py` (a crear): cotejo exacto por identificador | L4 | Decisiones para los 1,000 expedientes |
| I3-3 | `run_batch.py` (a crear): produce `results_<fuente>.csv` | L4 | Columnas del contrato; todos los `exp_id` presentes |
| I3-4 | F0: prueba de hardware y de 1 o 2 modelos | L4 | Tabla de decisión con VRAM, tiempos y JSON válido en 20 llamadas |

## I4 — Corridas y resultados (L4 y L1)
| ID | Tarea | Criterio de salida |
| :--- | :--- | :--- |
| I4-1 | Corrida sobre S | `results_S.csv` y evidencia |
| I4-2 | Corrida sobre C | `results_C.csv` y evidencia |
| I4-3 | `analisis_descriptivo.py` (a crear, L1): tablas 5.1 y 5.4 con intervalos exactos y matrices de confusión **por fuente** | Tablas en Markdown generadas desde los CSV |

## I5 — Informe y diapositivas (L5 integra; todos redactan)
| ID | Tarea | Criterio de salida |
| :--- | :--- | :--- |
| I5-1 | Cada carril redacta su sección en `01_Informe/en_trabajo/` | Archivo por sección |
| I5-2 | Tabla de transparencia en 3.4 | Coincide con `DATOS.md` |
| I5-3 | Sustituir todos los `[POR EJECUTAR]` con cifras de `04_Evidencia/` | Ningún marcador pendiente salvo los declarados |
| I5-4 | Secciones 6, 7 y 9; Resumen; matriz y ficha | Texto completo |
| I5-5 | Declarar la vía A como trabajo futuro | En 1.11, 8 y 9.2 |
| I5-6 | Diapositivas (8) | Archivo en `07_Presentacion/` |
| I5-7 | Revisión cruzada y ensayo | Observaciones resueltas |

## Fuera de alcance (no tocar)
Vía A (entidad) · evaluación inferencial · línea base humana · pruebas de carga · coincidencia difusa.
