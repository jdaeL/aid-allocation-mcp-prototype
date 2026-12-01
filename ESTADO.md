# ESTADO — Proyecto GESITI

**Última actualización:** 30 de noviembre de 2026, revisión del estado tras integrar el PR #6 en `main` (`6b624a0`) · **Fase técnica actual:** I5 (informe v5 y cierre de puertas) · **Entrega:** lunes 7 de diciembre de 2026

> Regla: una tarea solo pasa a «Verificado» con evidencia en `04_Evidencia/`.

## Verificado

| Tarea | Resultado | Evidencia |
| :--- | :--- | :--- |
| I0-1: actualización de `00_INDICE.md` (apoyo técnico) | Índice alineado con la estructura real del repositorio | [00_INDICE.md](00_INDICE.md) |
| I0-4: versiones del entorno Docker | `codigo/requirements.lock` generado desde la imagen de las corridas; `pip check` sin conflictos | [I0-4.txt](04_Evidencia/I0/I0-4.txt) |
| I0-2 (Paolo): verificación de ambiente | Dataset S `447/403/100/50`, `19 passed`, `run_smoke.py` `984/1000`, `demo_bitacora.py` sin PII (en WSL2 Ubuntu Linux; sin Docker en el equipo) | [I0-2_paolo.txt](04_Evidencia/I0/I0-2_paolo.txt) |
| I0-2 (Piero): verificación de ambiente | `19 passed`, `984/1000` y demostración de bitácora; evidencia incorporada desde `c0c3e7c` | [I0-2_piero.txt](04_Evidencia/I0/I0-2_piero.txt) |
| I0-3: prueba de lectura del traspaso | El resumen de la sesión coincide con este estado | [I0-3.txt](04_Evidencia/I0/I0-3.txt) |
| I1-1: descarga de ENAHO 2025 (H1) | Archivos presentes y procedencia registrada | [I1-1.txt](04_Evidencia/I1/I1-1.txt) |
| I1-2: mapeo de ENAHO 2025 (H2) | Aprobado por el responsable; conteo previo ejecutado | [I1-2.txt](04_Evidencia/I1/I1-2.txt) |
| I1-3: construcción de perfiles ENAHO 2025 | CSV y resumen generados; contrato y conteo previo comprobados | [I1-3.txt](04_Evidencia/I1/I1-3.txt) |
| I1-4: generación de la fuente C | 1.000 expedientes y manifiesto C; 19 pruebas MCP aprobadas; conteos de S reproducidos | [I1-4.txt](04_Evidencia/I1/I1-4.txt) |
| I1-5: procedencia y citas IEEE de ENAHO 2025 | Sección completa en DATOS.md | [I1-5.txt](04_Evidencia/I1/I1-5.txt) |
| I2-1: interfaz de herramientas y cliente directo | 984/1000 coincidencias sobre S; formato de error comprobado en las cuatro herramientas | [I2-1.txt](04_Evidencia/I2/I2-1.txt) |
| I2-2: esquema del orquestador y modelo simulado | Importaciones verificadas y 16 pruebas unitarias aprobadas | [I2-2.txt](04_Evidencia/I2/I2-2.txt) |
| I2-3: grafo LangGraph, Supervisor y guardarraíl | 984/1000 coincidencias en S, 0 discrepancias modelo/guardarraíl y 35 pruebas aprobadas | [I2-3.txt](04_Evidencia/I2/I2-3.txt) |
| I2-4: prueba del guardarraíl con desacuerdo deliberado | 4/4 discrepancias registradas; se preservaron las decisiones y la autorización deterministas | [I2-4.txt](04_Evidencia/I2/I2-4.txt) |
| I2-5: cliente MCP por stdio | 984/1000 en S, 0 discrepancias y paridad por expediente con el cliente directo | [I2-5.txt](04_Evidencia/I2/I2-5.txt) |
| I3-1: auditoría de PII con canarios | S: 0/31.684 tokens léxicos coincidentes; control positivo: 1 detectado; `pii.json` generado | [I3-1.txt](04_Evidencia/I3/I3-1.txt) |
| I3-2: línea base D-7 por identificador exacto | 1.000 decisiones con cobertura completa y cotejo exacto comprobado en cada fuente | [I3-2.txt](04_Evidencia/I3/I3-2.txt) |
| I3-3: ejecutor por lote | CSV con contrato y 1.000 identificadores únicos comprobados por fuente; auditoría opcional integrada | [I3-3.txt](04_Evidencia/I3/I3-3.txt) |
| I3-4 / F0 (Paolo): evaluación de hardware | Windows 11, i7-8565U, 8 GB RAM, MX110 (2.048 MiB VRAM); inviable para 7B–70B local; se mantiene `MockLLM` (H3) | [I3-4_hardware_paolo.txt](04_Evidencia/I3/I3-4_hardware_paolo.txt) |
| I4-1: corrida sobre S | CSV verificado; línea base 900/1000, prototipo 984/1000; 0/31.684 tokens coinciden con canarios | [I4-1.txt](04_Evidencia/I4/I4-1.txt) |
| I4-2: corrida sobre C | CSV verificado; línea base 900/1000, prototipo 986/1000; 0/26.662 tokens coinciden con canarios | [I4-2.txt](04_Evidencia/I4/I4-2.txt) |
| I4-3: análisis descriptivo | Tablas 5.1 y 5.4 con intervalos exactos; dos matrices verificadas por fuente | [I4-3.txt](04_Evidencia/I4/I4-3.txt), [S](04_Evidencia/I4/tablas_S.md), [C](04_Evidencia/I4/tablas_C.md) |
| I4-4 / V5 (Paolo): trazabilidad firmada en S | 2.876/2.876 llamadas MCP con firma HMAC válida y 0 PII; 463/463 reservas en `reservas_log`; alcance de C declarado | [I4-4_trazabilidad_V5_paolo.txt](04_Evidencia/I4/I4-4_trazabilidad_V5_paolo.txt) |
| G2 (Paolo): reproducción de S y conformidad L4 | 36 passed; línea base `900/1000`, prototipo `984/1000`, `0 ERROR`, `0/31.684` PII; conformidad firmada en G2-2 | [G2-3](04_Evidencia/G2/G2-3_reproduccion_S_paolo.txt), [G2-2](04_Evidencia/G2/G2-2_registro_congelamiento.md) |
| I5-1: aportes por carril | Cinco borradores en `01_Informe/en_trabajo/` con referencias verificadas; revisión pendiente | [I5-1.txt](04_Evidencia/I5/I5-1.txt) |
| I5-2: tabla de transparencia | Sección 3.4 del borrador v5 verificada contra `DATOS.md` | [I5-2.txt](04_Evidencia/I5/I5-2.txt) |
| I5-3: integrar resultados en v5 | Tablas y medidas por fuente contrastadas; pendientes de V5, V8, V9 y hardware declarados | [I5-3.txt](04_Evidencia/I5/I5-3.txt) |
| I5-4: secciones de cierre | Resumen y abstract, discusión, conclusiones, borrador de declaraciones, matriz y ficha redactados; confirmaciones de autoría pendientes | [I5-4.txt](04_Evidencia/I5/I5-4.txt) |
| I5-5: vía A como trabajo futuro | Alcance, trabajo futuro y ética coherentes con AD-02 | [I5-5.txt](04_Evidencia/I5/I5-5.txt) |
| I5-6: presentación | Ocho diapositivas editables con notas, renderizadas y verificadas | [I5-6.txt](04_Evidencia/I5/I5-6.txt) |
| I5-7 (revisión Paolo): informe v5, V5/V8/V9, F0 y declaraciones | Secciones 3.9, 4.9, 5.2, 5.3, 9 (Paolo), Matriz y Ficha revisadas y enlazadas; pendientes de otros carriles listados | [I5-7_revision_paolo.txt](04_Evidencia/I5/I5-7_revision_paolo.txt) |

## Resultados previos reportados (2 de noviembre de 2026, Docker en Windows)
| Qué | Resultado | Evidencia |
| :--- | :--- | :--- |
| Pruebas del servidor MCP (`test_mcp_zones.py`) | **19 passed** | Salida de la terminal del equipo (pendiente de archivar en `04_Evidencia/I0/`) |
| Dataset S: `--n 1000 --n-dup 100 --seed 42 --dup-mix 0.4 0.3 0.1 0.2` | 447 aprobados, 403 no elegibles, 100 duplicados, 50 inconsistentes; tipos de duplicado 40/33/10/17; techo teórico de sensibilidad 0.83 | Idem |
| `run_smoke.py --data /data` (ruta determinista, sin LLM) | **984 de 1,000** coinciden con el ground truth; los 16 errores son duplicados con DNI y apellido erróneos | Idem |

**Lectura correcta del 984/1000:** confirma la integración del flujo. **No** es un resultado del artículo (sin modelo, referencia circular, tolerancia de inconsistencia del 10 % es una propuesta).

## En curso
| Tarea | Carril | Nota |
| :--- | :--- | :--- |
| I0-2: verificación de ambiente | Todos | Piero y Paolo verificados. Joe tiene una ejecución asistida pendiente de ratificación. Gabriel y Santiago: conformes para continuar por instrucción de coordinación, con evidencia individual pendiente de archivo. |
| I5-7: revisión cruzada y ensayo | Todos | Revisión de Paolo integrada. Quedan las observaciones de los demás carriles y el ensayo con el guion. |

## Pendientes de cierre

- **I5-7:** [presentación con la paleta UNSA](07_Presentacion/presentacion_gesiti.pptx) y [guion por integrante](07_Presentacion/guion.md) listos. [Demostración técnica verificada](04_Evidencia/I5/I5-7_demostracion.txt); ensayo oral del equipo pendiente.
- **I0-2:** el reporte de Piero queda incorporado en la rama de cierre y el de Paolo está archivado en `main`. La [verificación asistida del equipo de coordinación](04_Evidencia/I0/I0-2_entorno_coordinacion.txt) reprodujo los resultados esperados en Docker; falta que Joe ratifique su reporte. El 30 de noviembre la coordinación indicó registrar a Gabriel y Santiago como conformes para avanzar. Sus salidas de terminal quedan pendientes de archivo.
- **H6:** aprobación humana del paquete final.

## Hallazgos por confirmar
- El único duplicado «ambos con error» que se detectó (EXP-0563) tenía el `hash_alt` coincidente: hipótesis, la función `typo_apellido` a veces sustituye una letra por la misma. Si se confirma, el techo real de detección es algo mayor que 0.83.
- Las corridas de I4 y la reproducción de G2 usaron MCP 2.3.0, fijado en `codigo/requirements.lock` para el entorno de las corridas. El archivo `requirements.txt` conserva el rango de desarrollo (D-8).

## Puertas de control
| Puerta | Fin de | Condición | Estado |
| :--- | :--- | :--- | :--- |
| G0 | Lun 30 nov | 5/5 verificaron el ambiente; ENAHO descargada; prueba de lectura del traspaso OK | Descarga y prueba de lectura verificadas. Ambiente: 2/5 con reporte individual, 1 ejecución asistida pendiente de ratificación y 2 conformidades asumidas para avanzar. Cierre documental pendiente. |
| G1 | Mié 2 dic | Perfiles C y cliente MCP listos; F1 cerrada | **Cerrada el 30 nov.** [Perfiles C](04_Evidencia/I1/I1-3.txt) y [cliente MCP](04_Evidencia/I2/I2-5.txt) verificados; [F1 v1.1](02_Plan/especificacion_F1_gesiti.md#verificación-y-aprobación) aprobada tras la revisión cruzada de Gabriel y Santiago, según confirmó la coordinación. |
| G2 | Vie 4 dic | Código congelado; PII corrida; resultados preliminares de S y C | **Cerrada (conforme Piero L2 y Paolo L4):** corridas S y C con commit `4110198`; S reproducida por Piero ([G2-1](04_Evidencia/G2/G2-1_reproduccion_S_piero.txt)) y por Paolo ([G2-3](04_Evidencia/G2/G2-3_reproduccion_S_paolo.txt)); [registro del congelamiento](04_Evidencia/G2/G2-2_registro_congelamiento.md) firmado |
| G3 | Dom 6 dic | Informe v5 completo | En curso: F0, V5 en S, V8/V9 y revisión de Paolo integrados. Se retiraron las cifras sin respaldo de 1.3 y se actualizó la bibliografía. Quedan la revisión cruzada, las confirmaciones de Joe, Santiago, Piero y Gabriel, y el ensayo. |
