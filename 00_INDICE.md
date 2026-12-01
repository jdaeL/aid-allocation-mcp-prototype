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
| `01_Informe/` | Informe v4.1 en raíz (`2_NOV_informe_gesiti_v4_1.*`) y `en_trabajo/` (`informe_gesiti_v5.md`, aportes `L1`–`L5`) | Sí |
| `02_Plan/` | Planes, especificación F1, guion de exposición y `historial/` | Sí |
| `03_Datos_publicos/` | ENAHO (y CadÚnico) **descargadas por una persona** *(local; ignorada en Git)* | Sí |
| `04_Evidencia/<fase>/` | Salidas de comandos con fecha y commit (`I0`–`I5`, `G2`) | Sí (y escribe) |
| `05_Referencias/` | `refs.md` (referencias IEEE) | Opcional |
| `06_Docente_Entidades/` | Reservada para borradores de mensajes *(aún no creada en el repositorio)* | Solo borradores |
| `07_Presentacion/` | Estructura de contenido para diapositivas (`estructura_contenido_gesiti.md`) | Sí |
| `08_Insumos_docente/` | Plantilla oficial del artículo (`Estructura articulo Plantilla GESITI.md`) | Sí |
| `99_privado/` | Reservada *(ignorada en Git; sin uso mientras la vía A esté bloqueada)* | **No** |

## Documentos de referencia en la carpeta
| Archivo | Ubicación | Estado |
| :--- | :--- | :--- |
| `2_NOV_informe_gesiti_v4_1.md` / `.docx` | `01_Informe/` | Existen (vigentes v4.1) |
| `informe_gesiti_v5.md` y aportes `L1`–`L5` | `01_Informe/en_trabajo/` | Existen (en integración/revisión) |
| `especificacion_F1_gesiti.md` | `02_Plan/` | Existe (v1.1) |
| `plan_prototipo_gesiti.md` | `02_Plan/` | Existe |
| `plan_iteracion_1_datos_reales_y_traspaso.md` | `02_Plan/` | Existe |
| `plan_ejecucion_hasta_el_lunes_gesiti.md` | `02_Plan/` | Existe |
| `guion_exposicion_avance_gesiti.md` | `02_Plan/` | Existe |
| `memoria_de_estado_gesiti_v3.md`, `plan_de_accion_entrega_final_gesiti.md` | `02_Plan/historial/` | Existen; **desactualizados** |
| `estructura_contenido_gesiti.md` | `07_Presentacion/` | Existe (guion de 8 diapositivas) |
| `Estructura articulo Plantilla GESITI.md` | `08_Insumos_docente/` | Existe |
| `paquete_via_A_gesiti.md` | `06_Docente_Entidades/` *(no versionado aquí)* | **Vía A bloqueada** (trabajo futuro, AD-02) |
