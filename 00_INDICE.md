# 00_INDICE — Mapa de la carpeta GESITI

**Entrega:** lunes 7 de diciembre de 2026 · **Fase actual:** ver `ESTADO.md`

## Orden de lectura para un agente nuevo
`AGENTS.md` → `ESTADO.md` → `BACKLOG_POR_FASE.md` (tu fase) → `DATOS.md` / `contratos/CONTRATOS.md` → `ENTORNO.md`

## Archivos de gobierno (raíz)
| Archivo | Para qué |
| :--- | :--- |
| `AGENTS.md` (y `CLAUDE.md`) | Reglas permanentes y límites del agente |
| `ESTADO.md` | Qué está verificado, qué está en curso, qué falta |
| `BACKLOG_POR_FASE.md` | Tareas I0 a I5 con criterio de salida |
| `DECISIONES.md` | Decisiones tomadas y abiertas |
| `DATOS.md` | Fuentes, transparencia, mapeo y política de datos |
| `ENTORNO.md` | Docker, comandos, versiones y tropiezos conocidos |
| `BLOQUEOS.md` | Lo que un agente no pudo resolver |
| `contratos/CONTRATOS.md` | Formatos de los archivos que pasan entre fases |
| `prompts/PROMPTS.md` | Prompts de arranque por carril y por fase |

## Carpetas
| Carpeta | Contenido | ¿La lee el agente? |
| :--- | :--- | :--- |
| `codigo/` | Scripts, Docker, pruebas | Sí |
| `01_Informe/` | `vigente/` (informe v4.1) · `en_trabajo/` · `historial/` | Sí |
| `02_Plan/` | Planes y guion de exposición | Sí |
| `03_Datos_publicos/` | ENAHO (y CadÚnico) **descargadas por una persona** | Sí |
| `04_Evidencia/<fase>/` | Salidas de comandos con fecha y commit | Sí (y escribe) |
| `05_Referencias/` | PDF de las fuentes | Opcional |
| `06_Docente_Entidades/` | Borradores de mensajes; registro de intentos | Solo borradores |
| `07_Presentacion/` | Diapositivas y guion | Sí |
| `08_Insumos_docente/` | Plantilla oficial del artículo, informe preliminar | Sí |
| `99_privado/` | Reservada (vacía; sin uso mientras la vía A esté bloqueada) | **No** |

## Documentos de referencia que deben estar en la carpeta
| Archivo | Ubicación | Estado |
| :--- | :--- | :--- |
| `informe_gesiti_v4_1.md` | `01_Informe/vigente/` | Existe |
| `plan_prototipo_gesiti.md` | `02_Plan/` | Existe |
| `plan_iteracion_1_datos_reales_y_traspaso.md` | `02_Plan/` | Existe |
| `plan_ejecucion_hasta_el_lunes_gesiti.md` | `02_Plan/` | Existe |
| `guion_exposicion_avance_gesiti.md` | `07_Presentacion/` | Existe |
| `paquete_via_A_gesiti.md` | `06_Docente_Entidades/` | Existe; **vía A bloqueada** (trabajo futuro) |
| `memoria_de_estado_gesiti_v3.md`, `plan_de_accion_entrega_final_gesiti.md` | `02_Plan/historial/` | Existen; **desactualizados** |
| Plantilla oficial del artículo (docente) | `08_Insumos_docente/` | Debe colocarla una persona |
