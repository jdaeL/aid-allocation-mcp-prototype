# AGENTS.md — Instrucciones permanentes para agentes de IA (proyecto GESITI)

> Copia este archivo también como `CLAUDE.md` si la herramienta lo exige. No tienes memoria de conversaciones anteriores: todo lo que necesitas está en los archivos de esta carpeta.

## 1. El proyecto en 6 líneas
- Curso GESITI (EPIS, Universidad Nacional de San Agustín de Arequipa). Artículo científico + prototipo bajo *Design Science Research*.
- Prototipo: arquitectura multiagente (LangGraph) que accede por MCP a una base local para **focalizar y asignar recursos** en programas de asistencia social.
- **Alcance vigente:** diseño, implementación y **validación funcional**; caracterización de la problemática con una línea base de reglas.
- **Fuera de alcance (trabajo futuro):** evaluación inferencial, línea base humana, pruebas de carga, coincidencia difusa, y **datos reales de una entidad (vía A: bloqueada)**.
- **Datos:** fuente S (sintética) y fuente C (hogares reales de la ENAHO con identidad sintética), siempre reportadas por separado. Fuente D (CadÚnico) solo opcional.
- **Entrega: lunes 7 de diciembre de 2026.** El tiempo manda: no agregues alcance.

## 2. Lee en este orden
1. `00_INDICE.md` · 2. `ESTADO.md` · 3. `BACKLOG_POR_FASE.md` (solo tu fase) · 4. `DATOS.md` y `contratos/CONTRATOS.md` si tocas datos · 5. `ENTORNO.md` si ejecutas algo.

## 3. Reglas que no se rompen
1. **Secretos:** nunca leas, imprimas, copies ni subas `.env` ni claves. No ejecutes `docker compose config` (puede imprimir variables).
2. **Datos reales:** no existe ningún dato real de personas en este proyecto. Si encuentras uno, detente y avisa. No toques `99_privado/`.
3. **No envíes** correos, mensajes ni solicitudes. Solo redáctalos en `06_Docente_Entidades/` para que una persona los envíe.
4. **No inventes cifras.** Toda cifra que entre al informe sale de un archivo en `04_Evidencia/`. Lo no ejecutado se marca `[POR EJECUTAR]`.
5. **No modifiques** sin aprobación humana: `ground_truth.csv`, `test_mcp_zones.py`, `welfare_common.py` (esquema y baremo) ni los archivos de otras fases.
6. **No cambies el alcance** ni el diseño acordado (`DECISIONES.md`). Si crees que hay que cambiarlo, escribe la propuesta en `BLOQUEOS.md` y detente.
7. **Una rama por fase** (`fase/I1-datos`, `fase/I2-nucleo`, …) y commits pequeños con el prefijo de la tarea (`I2-3: ...`).
8. **Dos fallos seguidos** en la misma tarea: escribe en `BLOQUEOS.md` (qué intentaste, qué falló, qué necesitas) y detente.
9. **Honestidad:** separa «lo ejecuté y vi esta salida» de «supongo que…». Nunca declares una tarea terminada sin haber ejecutado su criterio de salida.

## 4. Cómo cierras una tarea
1. Ejecuta el **criterio de salida** de la tarea (está en `BACKLOG_POR_FASE.md`).
2. Guarda la salida completa en `04_Evidencia/<fase>/<tarea>.txt` con: comando, fecha, commit y resultado.
3. Actualiza `ESTADO.md`: mueve la tarea a «Verificado» **solo si hay evidencia**; si no, déjala en «En curso».
4. Entrega un resumen corto: qué hiciste, qué verificaste, qué no pudiste verificar y qué necesita una persona.

## 5. Puntos de parada humanos (detente y pide a una persona)
- **H1** descargar datos externos (ENAHO, CadÚnico) y aceptar sus términos de uso.
- **H2** aprobar la fuente y el mapeo de variables.
- **H3** decidir hardware y modelo de lenguaje.
- **H5** enviar cualquier correo o solicitud.
- **H6** aprobar la entrega.
*(H4, uso de datos reales de una entidad, queda en suspenso: la vía A está bloqueada.)*

## 6. Convenciones
- Idioma: **español**. Informe en Markdown con notación LaTeX.
- Marcadores en el informe: `†` provisional · `[POR EJECUTAR]` · `[PENDIENTE-FUENTE]` · `[TF]` trabajo futuro · `[BORRADOR]`.
- Código: Python 3.11 dentro de Docker; semilla 42. Toda dependencia nueva se anota en `requirements.txt` y en `ENTORNO.md`.
- Los comandos de `ENTORNO.md` son para Windows (`cmd`, una sola línea). Adáptalos a tu entorno sin cambiar su efecto.
