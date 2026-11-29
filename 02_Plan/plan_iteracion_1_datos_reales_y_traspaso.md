# PLAN DE LA ITERACIÓN 1 — DATOS REALES, TRASPASO A UN AGENTE Y CONTENIDO DE LA CARPETA

**Proyecto:** GESITI · **Versión:** v1 (planificación; **no se ejecuta nada en esta iteración**)
**Contexto:** las actividades programadas no se realizaron. Este plan **no depende de fechas**: está organizado por **fases** con criterios de salida verificables, para que lo retome un agente (por ejemplo Claude Code u otro con acceso a la carpeta) con revisión humana en puntos concretos.
**Fecha límite vigente:** [por confirmar; la anterior era el 30 de noviembre]
**Convención:** *(verificado)* = comprobado en una búsqueda para este documento · *(no verificado)* = hay que comprobarlo antes de depender de ello · *(propuesta)* = recomendación mía.

---

## PARTE 1 — Alternativas viables para usar datos reales

### 1.1 Lo que ninguna alternativa pública resuelve

Ninguna fuente pública da **expedientes con duplicados reales y decisión correcta etiquetada**. Por eso, salvo la vía de una entidad (A), en todas las alternativas siguen siendo sintéticos: la inyección de duplicados e inconsistencias, la identidad y la decisión de referencia. Lo que las fuentes públicas aportan es **realismo de los perfiles y de la estructura**, y eso es lo que se debe decir con transparencia.

### 1.2 Criterios de evaluación

| Criterio | Pregunta |
| :--- | :--- |
| Qué es real | ¿Qué parte del dato es real: perfiles, registros administrativos, estructura? |
| Nivel | ¿Hogares de una encuesta, o registros de un padrón de programa? |
| Acceso | ¿Se puede descargar hoy, o requiere trámite? |
| Riesgo legal | ¿Contiene datos personales o dependemos de autorización? |
| Encaje | ¿Cuánto se parece a `beneficiarios_anon`, `padron_historico` y `expedientes_anon`? |
| Esfuerzo | Horas de adaptación (estimación mía) |

### 1.3 Alternativas

| ID | Alternativa | Qué es real | Acceso | Riesgo | Encaje | Esfuerzo | Veredicto |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **R1** | **ENAHO (INEI), microdatos de hogares** | Perfil del hogar: ingreso, integrantes, discapacidad, zona y participación en programas. *(verificado: el portal de microdatos del INEI es de acceso público; la numeración de módulos y variables está pendiente de verificar en el diccionario)* | Inmediato, descarga manual | Bajo (anónimo); términos de uso *(no verificado)* | Alto en perfil; **no trae historial ni fechas de subsidios** | 6 a 8 h | **Núcleo. Fuente C** |
| **R2** | **CadÚnico (Brasil, MDS), microdatos desidentificados** | Registros administrativos reales de familias inscritas en programas sociales (ingreso per cápita, composición, discapacidad, municipio). *(parcialmente verificado: una publicación académica cita una muestra desidentificada de familias y de personas del portal del MDS para diciembre de 2018; **la disponibilidad actual y la licencia no están verificadas**)* | Descarga, si sigue disponible | Bajo si es desidentificada | Medio-alto: es lo más parecido a un padrón real accesible; otro país y baremo, idioma portugués | 8 a 12 h | **Complemento deseable. Fuente D**, solo si la descarga está confirmada |
| **R3** | **Datos abiertos agregados de programas (InfoMIDIS, informes INEI)** | Cobertura por distrito y programa *(verificado: InfoMIDIS muestra cobertura por distrito, en agregado)* | Inmediato | Ninguno | Bajo: no hay registros | 2 h | **Apoyo.** Calibrar la proporción de hogares con programa y contrastar el realismo |
| **R4** | **Estructura real de expediente** (formatos S100, D100 y Ficha Socioeconómica Única del SISFOH) | Los campos y el formato reales *(verificado: existen y se mencionan en la normativa y los trámites del SISFOH; los campos exactos están por revisar)* | Documentos públicos | Ninguno | Alto en estructura: da realismo al «expediente» | 4 a 6 h | **Apoyo.** Hace que el expediente sintético se parezca al real |
| **R5** | **Vía A: entidad (municipalidad, unidad local de empadronamiento, programa)** | Todo, anonimizado en origen | Trámite; llegada incierta | Medio; depende de autorización | Alto | Depende | **Paralela, no bloqueante** (paquete ya preparado) |
| **R6** | **Alternativa interna: oficina de bienestar o servicio social de la UNSA** (becas, comedor, ayudas con ficha socioeconómica) | Expedientes reales de un programa de asistencia en la propia universidad | Depende del docente y de la autorización | Medio-alto; son datos de estudiantes | Medio: otro tipo de beneficio, pero la lógica de elegibilidad y duplicidad es análoga | Depende | *(hipótesis no verificada)* Preguntar al docente si existe y si es posible |
| **R7** | Otras encuestas de hogares de la región | Perfiles | Públicas, varían | Bajo | Bajo-medio | 6 a 8 h | *(no verificado)* Solo si R1 falla |
| **R8** | Listados publicados de beneficiarios con nombres (padrones en portales municipales) | Todo, **con datos personales** | Públicos | **Alto:** que sea público no elimina las obligaciones de la Ley 29733 | Alto | — | **Descartar.** Contradice el principio de minimización |
| **R9** | Sintético calibrado con marginales reales | Solo las distribuciones | Inmediato | Ninguno | Alto | Ya existe como fuente S | **Mantener como línea base (fuente S)** |

### 1.4 Cartera recomendada *(propuesta)*

| Prioridad | Qué | Cómo se presenta en el informe |
| :--- | :--- | :--- |
| **Obligatorio** | R1 → **fuente C**; R9 → fuente S | Tabla de transparencia con S y C, siempre por separado |
| **Deseable** | R4 (estructura real de expediente) y R3 (calibración) | Sección 3.4: cómo se construyó el expediente y con qué realismo |
| **Si se confirma la descarga** | R2 → **fuente D** (registro administrativo real, de otro país) | Fuente adicional, aclarando país, baremo y límites |
| **En paralelo** | R5 y R6 | Registro de intentos; si llegan datos, **adenda** |
| **Descartado** | R8 | Mencionar la razón en limitaciones |

### 1.5 Cómo se moldean al esquema del prototipo

| Campo del prototipo | ENAHO (R1) | CadÚnico (R2) | Qué se sintetiza |
| :--- | :--- | :--- | :--- |
| `ingreso_mensual_estimado` | Ingreso del hogar, desde la sumaria *(verificar variable y unidad)* | Renta per cápita × integrantes *(verificar)* | La conversión de unidades y moneda |
| `carga_familiar` / integrantes | Miembros del hogar | Composición familiar | — |
| `discapacidad_flag` | Limitaciones permanentes *(verificar módulo)* | Indicador de deficiencia *(verificar)* | Si falta, se asigna con la tasa observada y se declara |
| `zona_geografica` | Departamento o ubigeo (Arequipa o nacional) | Municipio | Mapeo a almacenes `Sector_*` |
| `padron_historico` (programa, fecha, estado) | Participación en programas, **sin fechas** | Marca de programa y fecha de actualización | Fechas dentro o fuera de la ventana de 6 meses |
| `hash_id`, `hash_alt` | No existen identificadores | Código familiar | **Identidad sintética** (DNI, apellido, nacimiento) |
| Duplicados e inconsistencias | No existen | No hay etiquetas | **Se inyectan**, igual que en S |
| Decisión de referencia | Baremo sintético | Baremo sintético | Sigue siendo circular (se declara) |

### 1.6 Puntos de verificación humana de esta parte

1. Descargar manualmente la ENAHO y confirmar año, módulos y variables en el diccionario.
2. Confirmar si la muestra de CadÚnico sigue disponible y bajo qué licencia.
3. Revisar los términos de uso y fijar la cita IEEE de cada fuente.
4. Decidir con el docente si basta C (+D) más intentos documentados de A.

---

## PARTE 2 — Preparar el traspaso a un agente, por fases

### 2.1 Principios de diseño

1. **Por fases, no por persona.** Cada fase tiene entradas, salidas y un criterio de salida que se comprueba con un comando. Quién la ejecuta (agente o persona) es secundario.
2. **El agente no recuerda esta conversación.** Todo lo necesario debe estar escrito en archivos pequeños y autosuficientes.
3. **Contratos entre fases.** Si dos fases corren en paralelo, se comunican solo por archivos con formato fijado (sección 2.4), sin depender de código ajeno.
4. **Puntos de parada humanos.** El agente se detiene y pregunta donde hay riesgo legal, de privacidad o de alcance.
5. **Nada de cifras sin evidencia.** Toda cifra que entre al informe sale de un archivo guardado en `evidencia/`.

### 2.2 Fases

| Fase | Objetivo | Entradas | Salidas | Criterio de salida (verificable) | Depende de | Esfuerzo *(estimación mía)* |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **I0** Terreno | Carpeta legible por un agente y ambiente verificado | Carpeta actual | Archivos de la sección 3 (índice, instrucciones, estado, backlog) | El agente lee `00_INDICE` y resume el estado sin errores; los 3 comandos de verificación dan 19 passed y 984/1000 | — | 2 a 3 h |
| **I1** Datos | Fuente C (y D si procede) lista | ENAHO descargada a mano | `perfiles_real.csv`, dataset C, manifiesto, `DATOS.md` | Mismo esquema que S; `dataset_manifest.json` de C con hashes; transparencia documentada | I0 y descarga humana | 6 a 8 h (+ 8 a 12 h para D) |
| **I2** Núcleo | Cliente MCP y grafo con modelo simulado y guardarraíl | Servidor MCP, `run_smoke.py` | `mcp_client.py`, `orchestrator/*` | El grafo reproduce la ruta determinista: **984/1000 sobre S** | I0 | 10 a 14 h |
| **I3** Controles | Auditoría de PII, línea base y corredor | I2 (para prompts), dataset | `pii_audit.py`, `baseline/`, `run_batch.py` | Canario inyectado detectado; `results_S.csv` válido | I2 (PII); línea base solo necesita I0 | 6 a 8 h |
| **I4** Corridas | Resultados por fuente | I1, I2, I3, y modelo si hay hardware | `results_S.csv`, `results_C.csv`, evidencia | Todas las celdas `[POR EJECUTAR]` tienen archivo de origen | I1, I3 | 3 a 4 h |
| **I5** Informe | Informe v5, matriz, diapositivas | I4 | `informe_gesiti_v5.md`, diapositivas | Sin marcadores pendientes salvo los declarados; revisión cruzada hecha | I4 | 8 a 10 h |
| **I6** Adenda real | Vía A, R6 y fuente D si llegan | Respuestas de entidades | Registro de intentos; adenda | No bloquea I5; si llega algo, pasa por la política de datos reales | I0 | 2 a 3 h + espera |

**Paralelismo posible:** I1, I2 e I6 pueden avanzar a la vez. I3 empieza con la línea base mientras I2 termina. I4 e I5 son secuenciales.

**Total orientativo:** unas 40 a 55 horas de trabajo combinado entre agente y personas. Si la fecha límite es corta, el recorte se hace en este orden: primero D y la adenda (I6), luego el modelo real, y por último la calidad de las diapositivas. **No** se recorta la verificación de propiedades ni la transparencia.

### 2.3 Puntos de parada humanos (obligatorios)

| Punto | Qué decide la persona | Fase |
| :--- | :--- | :--- |
| H1 | Descargar la ENAHO (y CadÚnico) y confirmar términos de uso | I1 |
| H2 | Aprobar la fuente y el esquema de mapeo | I1 |
| H3 | Hardware y modelo de lenguaje | I2 |
| H4 | Cualquier uso de datos reales (A, R6): autorización y custodio | I6 |
| H5 | Envío de correos o solicitudes a entidades y al docente | I6 |
| H6 | Aprobar el informe y la entrega | I5 |

### 2.4 Contratos de datos entre fases *(a fijar en I0)*

| Contrato | Quién lo produce | Quién lo consume | Campos mínimos |
| :--- | :--- | :--- | :--- |
| `perfiles_real.csv` | I1 | `generate_dataset.py --source` | `perfil_id`, `ingreso_mensual`, `integrantes`, `discapacidad`, `zona`, `participa_programa`, `peso`, `fuente`, `anio` |
| `expedientes_anon.jsonl` | I1 (ya existe para S) | I2, I3 | `exp_id`, `hash_id`, `hash_alt`, `ingreso_mensual_declarado`, `integrantes`, `discapacidad`, `zona` |
| `ground_truth.csv` | I1 | I3, I4 | `exp_id`, `tipo_caso`, `tipo_duplicado`, `gt_decision` |
| `results_<fuente>.csv` | I3 / I4 | I4, I5 | `exp_id`, `t_base_s`, `base_decision`, `t_proto_s`, `proto_decision` |
| `pii.json` | I3 | I5 | `{"tokens_pii": k, "tokens_total": N}` |
| `evidencia/<fase>/…` | Todas | I5 | Salida del comando, fecha, versión del código |

### 2.5 Consideraciones para un agente aparte

**Qué necesita para empezar sin contexto**
- Un archivo de instrucciones en la raíz (nombre que lea la herramienta: `AGENTS.md` o `CLAUDE.md`, con el otro como copia o enlace).
- Un estado actual, un backlog por fase y las decisiones registradas, todo en archivos cortos.
- Un conjunto de comandos de verificación con la salida esperada.

**Límites que se le imponen**
- No leer ni mostrar `.env` ni claves.
- No tocar `99_privado/` ni ningún dato real; no subir datos a servicios externos.
- No enviar correos ni mensajes; solo redactarlos.
- No inventar cifras ni resultados; si algo no se ejecutó, se dice.
- No modificar los archivos de verdad de referencia (`ground_truth.csv`) ni las pruebas existentes sin aprobación.
- Trabajar en una rama o carpeta de la fase, con commits pequeños.

**Entorno**
- Los agentes pueden tener restricciones de red. **Descargar la ENAHO y el CadÚnico lo hace una persona** y deja los archivos en `03_Datos_publicos/`.
- Docker y los comandos están pensados para Windows (`cmd`, una sola línea); el agente debe usar las formas equivalentes del entorno donde corra.
- Fijar versiones (`requirements.lock`) para que dos agentes obtengan el mismo resultado.
- Configurar permisos del agente (rutas permitidas y denegadas). *(Verificar en la documentación de la herramienta cómo se configura.)*

**Cómo se evita el choque entre agentes**
- Un directorio y una rama por fase.
- Un solo integrador del informe.
- Cada fase actualiza `ESTADO.md` al cerrar, con el comando y la salida que respaldan el avance.

**Qué hace el agente cuando se bloquea:** escribe en `BLOQUEOS.md` qué intentó, qué falló y qué necesita; se detiene y avisa. No improvisa una solución que cambie el alcance.

**Prompt de arranque por fase:** una instrucción corta que apunta al índice, nombra la fase, enumera sus criterios de salida y repite los límites. Se crean en la siguiente iteración.

---

## PARTE 3 — Qué debe tener la carpeta para que un agente la lea

### 3.1 Estructura propuesta

```
GESITI/
├── AGENTS.md (y CLAUDE.md)        instrucciones permanentes
├── 00_INDICE.md                   mapa y orden de lectura (≤ 1 pantalla)
├── ESTADO.md                      estado actual verificado
├── BACKLOG_POR_FASE.md            tareas I0 a I6 con criterios de salida
├── DECISIONES.md                  D-1..D-9 y AD-01..AD-12 con su estado
├── DATOS.md                       fuentes, transparencia y política de datos
├── ENTORNO.md                     Docker, comandos y tropiezos conocidos
├── BLOQUEOS.md                    lo que el agente no pudo resolver
├── contratos/                     formatos de los archivos entre fases
├── prompts/                       arranque de cada fase
├── 01_Informe/                    vigente · en_trabajo · historial
├── 02_Plan/                       planes y guion
├── 03_Datos_publicos/             ENAHO/CadÚnico descargadas por una persona
├── 04_Evidencia/<fase>/           salidas con fecha y versión
├── 05_Referencias/
├── 06_Docente_Entidades/          mensajes, cartas, registro de intentos
├── 07_Presentacion/
├── codigo/                        scripts, Docker, pruebas
└── 99_privado/                    NO lo lee el agente (datos reales, si llegan)
```

### 3.2 Contenido de cada archivo nuevo

| Archivo | Qué debe decir |
| :--- | :--- |
| `AGENTS.md` | Objetivo del proyecto en 5 líneas; límites de la sección 2.5; reglas de evidencia y de honestidad; convención de commits; qué leer primero |
| `00_INDICE.md` | Lista de archivos con una línea de propósito y el orden de lectura |
| `ESTADO.md` | Qué está **verificado** (19 de 19; 984/1000) y qué no; versión del informe vigente; fase actual; última verificación del ambiente |
| `BACKLOG_POR_FASE.md` | Tabla de la sección 2.2, con tareas atómicas y comandos de verificación por tarea |
| `DECISIONES.md` | Decisiones tomadas, abiertas y quién las decide |
| `DATOS.md` | Tabla de transparencia, mapeo de la sección 1.5, términos de uso y política de datos reales |
| `ENTORNO.md` | Los comandos de verificación, versiones, variables de entorno (solo nombres) y los tropiezos ya vividos |
| `contratos/*.md` | Esquemas de la sección 2.4, con un ejemplo de una fila |
| `prompts/I0.md … I6.md` | Arranque de cada fase |

### 3.3 Archivos que ya existen y qué hacer con ellos

| Archivo | Estado | Acción |
| :--- | :--- | :--- |
| `informe_gesiti_v4_1.md` | Vigente | Actualizar a v5 en I5; el mapa de estado sirve de checklist |
| `memoria_de_estado_gesiti_v3.md` | Parcialmente vigente | Su contenido pasa a `ESTADO.md`, `DECISIONES.md` y `ENTORNO.md`; conservarla como historial |
| `plan_prototipo_gesiti.md` | Vigente | Fuente de F0 a F7; se enlaza desde el backlog |
| `plan_de_accion_entrega_final_gesiti.md` | **Desactualizado** (fechas y reparto) | Pasa a historial; lo sustituye este plan |
| `LEEME.md`, agenda, acta | Útiles para humanos | Actualizar fechas; no son necesarios para el agente |
| `paquete_via_A_gesiti.md` | Vigente | Entrada de I6 |
| `guion_exposicion_avance_gesiti.md` | Vigente | Entrada de I5 |
| `run_smoke.py`, `demo_bitacora.py` y scripts | Vigentes | Base de la verificación y del cliente MCP |
| `Dockerfile`, `docker-compose.yml`, `.env.example` | Vigentes | Documentar en `ENTORNO.md` |

### 3.4 Lista de comprobación de «la carpeta es legible por un agente»

- [ ] Existe `AGENTS.md` (o `CLAUDE.md`) con límites explícitos.
- [ ] `00_INDICE.md` cabe en una pantalla y apunta a todo lo demás.
- [ ] `ESTADO.md` distingue lo verificado de lo pendiente, con la salida del comando que lo respalda.
- [ ] Cada fase tiene un criterio de salida que se comprueba con un comando.
- [ ] Los contratos entre fases están escritos con un ejemplo.
- [ ] `ENTORNO.md` permite reproducir los 3 comandos de verificación en un equipo nuevo.
- [ ] No hay claves ni datos reales en la carpeta ni en el repositorio.
- [ ] Las rutas prohibidas están declaradas y configuradas en los permisos del agente.
- [ ] Hay un `BLOQUEOS.md` vacío, listo para usarse.
- [ ] Una persona hizo una **prueba de lectura:** abrir una sesión nueva del agente, pedirle que resuma el estado y la siguiente tarea, y comprobar que coincide con la realidad.

---

## PARTE 4 — Qué sigue (iteración 2)

1. **Decidir con el equipo** la cartera de la sección 1.4 y confirmar la fecha límite.
2. **Generar los archivos de la sección 3.2** (instrucciones, índice, estado, backlog, decisiones, datos, entorno, contratos y prompts de fase).
3. **Prueba de lectura** (sección 3.4) y ajustes.
4. Arrancar **I0** y, en paralelo, la descarga humana de la ENAHO (H1).

**Preguntas abiertas:** nueva fecha límite · si el docente acepta C (+D) más intentos documentados de A · si existe una oficina de la UNSA con expedientes reales (R6) · qué agente se usará y con qué permisos.
