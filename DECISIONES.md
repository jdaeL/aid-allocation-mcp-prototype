# DECISIONES

Estado: **A** aprobada · **P** propuesta (pendiente de ratificar) · **X** cerrada o sustituida

## Decisiones del equipo
| ID | Decisión | Estado |
| :--- | :--- | :--- |
| AD-01 | Fuentes de datos: **S** (sintética) y **C** (hogares reales de la ENAHO con identidad sintética), siempre por separado y con tabla de transparencia. **D** (CadÚnico) opcional | A |
| AD-02 | **Vía A (datos reales de una entidad): bloqueada.** Pasa a trabajo futuro. No se esperan datos | A |
| AD-03 | Custodio de datos reales: no aplica mientras la vía A esté bloqueada | X |
| AD-04 | Ningún dato real de personas en Claude ni en Antigravity | A |
| AD-05 | Trabajo por **carriles** (persona + agente) y por fases; integrador único del informe: Joe | A |
| AD-07 | Mínimo defendible y recortes: ver `plan_ejecucion_hasta_el_lunes_gesiti.md`, sección 3 | A |
| AD-09 | **Entrega: lunes 7 de diciembre de 2026** | A |
| AD-10 | Referencias a borrar y cifras sin fuente de 1.3: diferidas (1 hora el domingo si hay holgura) | A |

## Decisiones técnicas heredadas
| ID | Tema | Propuesta | Estado |
| :--- | :--- | :--- | :--- |
| D-1 | Hardware y modelo de lenguaje | Decidir con la prueba F0 (L4). Base: modelo local de 7B a 9B; 70B opcional. Evaluación F0 en equipo L4 (MX110 2 GB VRAM, 8 GB RAM): inviable localmente; se mantiene `MockLLM` y modelo real pasa a TF8 salvo aporte de GPU >= 8 GB | Abierta (cerrada en equipo L4) |
| D-2 | Rol del LLM | Tres funciones acotadas (elegir herramientas, justificar, señalar inconsistencias) + guardarraíl determinista | P |
| D-3 | Mezcla de duplicados | `--dup-mix 0.4 0.3 0.1 0.2` | A (provisional) |
| D-4 | Cantidad de duplicados | 100 | P |
| D-5 | Tolerancia de inconsistencia | 10 % en ingreso o diferencia de integrantes | A (provisional) |
| D-6 | Precedencia | Inconsistencia → duplicidad → elegibilidad → asignación | A (implementada en `run_smoke.py`) |
| D-7 | Línea base | Cotejo exacto por identificador, sin comparar declarado con registrado | P |
| D-8 | SDK de MCP | Fijar la versión de Docker y registrarla (corridas verificadas con MCP 2.3.0; falta `requirements.lock` desde Docker) | Abierta |
| D-9 | El LLM no es la fuente de la decisión final | Prevalece la ruta determinista | P |

## Trabajo futuro (declarado en el informe)
Vía A con datos reales de una entidad · evaluación inferencial (`statistical_test.py`) · línea base humana · coincidencia difusa · k-anonimato · pruebas de carga · usabilidad · PostgreSQL.
