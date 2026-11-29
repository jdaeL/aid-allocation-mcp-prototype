# PLAN DE EJECUCIÓN HASTA EL LUNES — GESITI (5 integrantes, cada uno con su agente de IA)

**Versión:** v1 (planificación) · **Sustituye en fechas y reparto a:** `plan_de_accion_entrega_final_gesiti.md`
**Se apoya en:** `plan_iteracion_1_datos_reales_y_traspaso.md` (fases I0 a I6, alternativas de datos, carpeta legible por agentes)

> **Supuesto de fecha (confirmar):** entrega el **lunes 7 de diciembre de 2026** y arranque el **lunes 30 de noviembre**. Son 8 días. Si hoy es domingo 29, ese día se usa para I0. Si la entrega fuera el lunes 30, ver la sección 8.

---

## 1. Cómo trabajamos: cinco carriles, cada uno persona + agente

La unidad de trabajo es la **fase**, y cada fase la ejecuta un carril: una persona que dirige y revisa, con su agente que produce. Los cinco carriles corren en paralelo, comunicándose solo por los **contratos de archivos** (iteración 1, sección 2.4).

| Carril | Persona *(propuesta)* | Fases | Qué produce |
| :--- | :--- | :--- | :--- |
| **L1 Datos** | Santiago | I1 | `perfiles_real.csv`, dataset de la fuente C, manifiesto y `DATOS.md` |
| **L2 Orquestación** | Piero | I2 (grafo) | Grafo con modelo simulado y guardarraíl; modelo real si hay hardware |
| **L3 Servidor, PII e ingesta** | Gabriel | I2 (cliente MCP), I3 (PII) | `mcp_client.py`, auditoría de PII, herramienta de anonimización en origen |
| **L4 Línea base y corridas** | Paolo (Antigravity) | F0, I3 (línea base), I4 | Prueba de hardware, `run_batch.py`, `results_S.csv`, `results_C.csv` |
| **L5 Terreno, vía A e informe** | Joe | I0, I6, I5 | Paquete de traspaso, envíos al docente y entidades, integración del informe y diapositivas |

**Interfaz que evita esperas.** Piero no espera el cliente MCP: el grafo usa una **interfaz de herramientas** con dos implementaciones, una directa (las funciones del servidor, como en `run_smoke.py`) y otra por stdio (la que entrega Gabriel). Se cambia una por otra sin tocar el grafo.

### 1.1 Rutina de cada carril (ciclo de trabajo)

1. Actualizar el repositorio y leer `00_INDICE.md` y `ESTADO.md`.
2. Abrir el agente con el prompt de la fase y trabajar **en su rama** (`fase/I1-datos`, etc.).
3. **La persona ejecuta el criterio de salida** en su propia máquina; el agente no se da por aprobado solo.
4. Guardar la salida en `04_Evidencia/<fase>/` y actualizar `ESTADO.md`.
5. Pedir la integración al carril L5 (un solo integrador).
6. Si algo bloquea: `BLOQUEOS.md` y aviso al canal; no se improvisan cambios de alcance.

### 1.2 Reglas que valen para todos los agentes

- No ven ni muestran `.env`, claves ni datos reales; no tocan `99_privado/`.
- No envían correos: solo los redactan.
- No inventan cifras; lo no ejecutado se marca `[POR EJECUTAR]`.
- No modifican `ground_truth.csv` ni las pruebas existentes sin aprobación humana.
- Sesiones cortas y contexto en archivos: **los planes de uso de cada herramienta tienen límites** *(verificar los de cada cuenta)*, y un carril que se quede sin cupo debe poder retomarse desde los archivos por otro agente.

---

## 2. Calendario por día y puertas de control

| Día | L1 Datos | L2 Orquestación | L3 Servidor y PII | L4 Línea base y corridas | L5 Terreno e informe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Lun 30** | **Descarga manual de la ENAHO** (H1); revisar diccionario | Especificación F1 y interfaz de herramientas | Reverificar ambiente (19 passed, 984/1000) | F0: prueba de hardware y de modelo | Paquete de traspaso (I0); envíos al docente y a las municipalidades (H5); consulta sobre la oficina de la UNSA |
| **Mar 1** | `perfiles_real.csv`; go o no-go de la fuente D | Nodos con el adaptador directo y modelo simulado | Cliente MCP por stdio | Línea base de reglas | Prueba de lectura del traspaso con un agente nuevo |
| **Mié 2** | Dataset C con `generate_dataset.py --source` | Grafo de punta a punta | Cliente MCP con 984/1000 | `run_batch.py` | Seguimiento de respuestas; esqueleto del informe v5 |
| **Jue 3** | Manifiesto de C y `DATOS.md` | Grafo con 984/1000 sobre S; modelo real si H3 lo permite | Auditoría de PII y prueba de control | Corrida de prueba sobre S | Secciones 1, 7, 9 y resumen (borrador) |
| **Vie 4** | Apoyo a L4 en resultados | **Congelamiento del código** | PII corrida sobre el lote | Corrida sobre S y C | Revisión cruzada de las secciones del jueves |
| **Sáb 5** | Tablas de 5.1 y 5.4 por fuente | Sección 4 actualizada | Secciones 4.4, 4.7 y 5.2 | `results_S.csv`, `results_C.csv` y evidencia; sección 5.3 | Integración del informe v5; diapositivas |
| **Dom 6** | Revisión de secciones ajenas | Revisión | Revisión | Revisión | Informe completo; ensayo de la demostración |
| **Lun 7** | Entrega | Entrega | Entrega | Entrega | **Entrega** |

### 2.1 Puertas de control

| Puerta | Cuándo | Qué debe cumplirse | Si no se cumple |
| :--- | :--- | :--- | :--- |
| **G0** | Fin del lunes 30 | Los 5 reportaron la verificación del ambiente; la prueba de lectura del traspaso funciona; la ENAHO está descargada | Quien no tenga ambiente trabaja con otro integrante en pareja; si la descarga falla, L1 pasa a la alternativa R7 *(no verificada)* o a una muestra manual |
| **G1** | Fin del miércoles 2 | Perfiles y cliente MCP listos; F1 cerrada | Se pasa el modelo real a opcional y se refuerza C con otro agente |
| **G2** | Fin del viernes 4 | Código congelado; PII corrida; resultados preliminares de S y C | Se entrega con lo que esté verificado y se declara el resto |
| **G3** | Fin del domingo 6 | Informe v5 sin marcadores pendientes salvo los declarados | El lunes se corrigen detalles; no se agrega alcance |

---

## 3. Qué se entrega el lunes (mínimo y recortes)

| Prioridad | Elemento |
| :--- | :--- |
| **Obligatorio** | Ambiente verificado · fuente C (hogares reales de la ENAHO con identidad sintética) · grafo con modelo simulado y guardarraíl · cliente MCP · auditoría de PII con prueba de control · línea base y resultados de S y C · informe v5 con tabla de transparencia, secciones 6, 7 y 9 · diapositivas |
| **Deseable** | Modelo de lenguaje real · fuente D (CadÚnico, solo si la descarga está confirmada el martes) · adenda con datos de una entidad (solo si llegan antes del sábado) |
| **Diferido** | Borrado de las 4 referencias y limpieza de «verificar» *(1 hora el domingo, si hay holgura)*, búsqueda sistemática, pruebas de carga |

**Orden de recorte si hay retraso:** primero la fuente D y la adenda, luego el modelo real, luego el pulido de las diapositivas. **No se recorta** la verificación de propiedades, la fuente C ni la transparencia.

---

## 4. Decisiones que necesito de ti hoy *(si no hay veto, se toman por defecto)*

| # | Decisión | Por defecto |
| :-- | :--- | :--- |
| 1 | Fecha de entrega | Lunes 7 de diciembre |
| 2 | Cartera de datos | C obligatoria; D opcional con go o no-go el martes; A en paralelo y como adenda |
| 3 | Carriles L1 a L5 | Los de la sección 1 |
| 4 | Integrador único | Joe |
| 5 | Descarga manual de la ENAHO | Santiago, hoy |
| 6 | Envíos al docente y a las municipalidades | Joe, hoy (mensajes ya redactados) |
| 7 | Agente de cada carril y sus permisos | Cada uno el suyo; se documenta en `ENTORNO.md` |

---

## 5. Puntos de parada humanos (siguen vigentes)

H1 descarga de datos y términos de uso · H2 aprobar fuente y mapeo · H3 hardware y modelo · H4 uso de datos reales · H5 envío de correos · H6 aprobación de la entrega.

---

## 6. Riesgos propios de trabajar con agentes en una semana

| Riesgo | Efecto | Mitigación |
| :--- | :--- | :--- |
| El agente declara «terminado» sin estarlo | Resultado falso en el informe | El criterio de salida lo ejecuta la persona; sin salida en `04_Evidencia/`, no cuenta |
| Dos agentes modifican lo mismo | Conflictos | Una rama y un directorio por carril; un solo integrador |
| Límite de uso de una cuenta a mitad de semana | Carril detenido | Contexto en archivos, sesiones cortas y un plan de relevo entre carriles |
| Lo generado por el agente contradice el diseño | Retrabajo | Prompts con límites y criterios; revisión cruzada en las puertas |
| Descarga de datos bloqueada o con términos restrictivos | Sin fuente C | Alternativa R7 o muestra manual; decidir en G0 |
| Contratiempos como los de la semana pasada | Se acorta el plazo | Puertas diarias y recortes definidos de antemano |
| El docente espera expedientes reales y C solo cubre perfiles reales | Observación repetida | Mensaje al docente, intentos documentados y adenda |
| Fuga de datos reales a un agente | Incumple privacidad | Regla 1.2: ningún dato real en agentes; `99_privado/` fuera de alcance |

---

## 7. Qué se prepara en la siguiente iteración

1. **Paquete de traspaso** (iteración 1, sección 3.2): `AGENTS.md`/`CLAUDE.md`, `00_INDICE`, `ESTADO`, `BACKLOG_POR_FASE`, `DECISIONES`, `DATOS`, `ENTORNO`, `BLOQUEOS`, contratos y prompts de arranque por fase y por carril.
2. **Prueba de lectura** con un agente nuevo.
3. Tablero con las puertas G0 a G3.

---

## 8. Si el plazo real es el lunes 30 (menos de 48 horas)

No cabe el plan completo. El recorte de emergencia sería:

1. Entregar con la **fuente S verificada** (19 de 19 y 984/1000), el servidor MCP, la ruta determinista y la **fuente C solo si la ENAHO se descarga y procesa hoy**.
2. El grafo y el cliente MCP pasan a **trabajo en curso**, declarados como pendientes con su plan por fases.
3. Informe con la estructura v5, las tablas de S llenas y las demás con marcadores declarados, y el mensaje al docente explicando las vías de datos reales.

Es una entrega más débil; conviene pedir al docente una extensión corta antes de aceptarla.
