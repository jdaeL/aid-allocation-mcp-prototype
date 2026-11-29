# PLAN DE IMPLEMENTACIÓN DEL PROTOTIPO — PROYECTO GESITI

**Versión:** v1 (planificación; **no se implementa nada hasta cerrar la Fase F0**)
**Fecha:** octubre de 2026
**Documentos relacionados:** `informe_gesiti_v4.md` (informe con el alcance nuevo), `memoria_de_estado_gesiti_v2.md`, carpeta `scripts/`
**Convención:** *(propuesta)* = recomendación mía, pendiente de validación del equipo. *(verificar)* = dato que debe comprobarse contra documentación oficial antes de decidir.

---

## 1. Propósito y alcance

Este plan describe **cómo se construirá** la parte del prototipo que falta (grafo multiagente, cliente MCP, línea base, auditoría de PII y corrida de resultados) y **qué debe decidirse antes** (sobre todo hardware y modelo de lenguaje).

Con el alcance aprobado del artículo, el prototipo debe permitir:

1. **Verificar propiedades de diseño** de forma determinista (privacidad, zonas de privilegio, integridad transaccional, trazabilidad).
2. **Medir de forma descriptiva** su comportamiento (latencia por expediente, llamadas MCP, discrepancias del LLM).
3. **Caracterizar la problemática** con una línea base de reglas sobre el mismo dataset sintético.

**Fuera de alcance (trabajo futuro):** comparación inferencial (t pareada, McNemar, Holm), línea base humana, pruebas de carga con Locust, usabilidad (SUS), datos reales, *fuzzy matching* de duplicados.

---

## 2. Punto de partida

| Componente | Estado | Archivo / nota |
| :--- | :--- | :--- |
| Esquema SQL, baremo sintético, HMAC, token de confirmación | Hecho | `welfare_common.py` |
| Generador de dataset, base `welfare.db`, ground truth, canarios de PII | Hecho | `generate_dataset.py` |
| Servidor MCP: Zona A (`query_padron`, `check_subsidio`, `get_stock`) y Zona B (`reserve_stock`) | Hecho | `mcp_server.py` |
| Pruebas de zonas, PII, idempotencia, concurrencia y bitácora | Hecho: 19 pruebas reportadas en verde en una sesión anterior | `test_mcp_zones.py` (**reejecutar en el entorno del equipo**) |
| Script estadístico | Hecho; pasa a protocolo de trabajo futuro | `statistical_test.py` |
| Grafo LangGraph (Supervisor + 3 agentes) | **No existe** | Piero |
| Cliente MCP del orquestador | **No existe** | |
| Interfaz y servidor de LLM | **No existe**; depende del hardware | |
| Auditoría de prompts con canarios (`pii.json`) | **No existe** | |
| Ejecutor de la línea base | **No existe** | |
| Generador de `results.csv` y corrida sobre los 1,000 expedientes | **No existe** | |

Observaciones del código existente que afectan el plan:

- Las herramientas **no lanzan excepciones**: devuelven `{"error": "<CODIGO>", "detalle": ...}`. El cliente debe tratar ese diccionario como resultado normal.
- `check_subsidio` ya calcula `elegible_normativa` con el baremo en el servidor, y `reserve_stock` **revalida** elegibilidad y subsidio por su cuenta. El grafo no puede "saltarse" esas reglas aunque el LLM se equivoque.
- `reserve_stock` valida formatos estrictos: `exp_id` = `EXP-nnnn`, `hash_id` = 32 hex, `idempotency_key` = 16 a 64 hex, `cantidad` entre 1 y 10, `confirm_token` = 64 hex.
- El `item_id` de cada almacén sale de `get_stock` (101 a 105 según el orden de `ALMACENES`); la zona del expediente corresponde al almacén `Sector_*`.

---

## 3. Decisiones abiertas

| ID | Decisión | Recomendación *(propuesta)* | Bloquea |
| :--- | :--- | :--- | :--- |
| D-1 | Hardware disponible y modelo de lenguaje | Ver sección 4. Diseñar para un modelo local de 7B–9B con *tool calling*; 70B solo como configuración opcional | F4, F7 |
| D-2 | Rol exacto del LLM | Tres roles acotados (sección 5.3), con guardarraíl determinista | F1 |
| D-3 | Mezcla de duplicados | `--dup-mix 0.4 0.3 0.1 0.2` para que la detección por hash no sea trivial (100/100); los duplicados con DNI y apellido erróneos quedan como limitación declarada | F6 |
| D-4 | Cantidad de duplicados | Mantener 100 (ya no hay contraste de potencia) | F6 |
| D-5 | Tolerancia para declarar un expediente **inconsistente** (declarado frente a registrado) | Parámetro a fijar en F1; el generador usa ±3 % de ruido en casos normales y ×1.5–2.5 de ingreso o ±1–2 integrantes en los inconsistentes, por lo que un umbral alrededor del 10 % de ingreso o cualquier diferencia de integrantes separa ambos *(propuesta, validar sobre el dataset)* | F1 |
| D-6 | Precedencia cuando se cumplen varias condiciones | Inconsistencia → duplicidad → no elegibilidad → asignación. El generador no mezcla tipos, así que no hay conflicto en los datos | F1 |
| D-7 | Línea base de duplicidad | Cotejo por DNI exacto (equivale a `hash_id` exacto). *Record linkage* clásico (Fellegi–Sunter) queda como trabajo futuro | F6 |
| D-8 | Versión del SDK de MCP | Fijar una sola (el servidor admite 1.x y 2.x); declararla en el informe | F2 |
| D-9 | ¿Se acepta que el LLM no sea la fuente de la decisión final? | Sí, con la justificación de [4] en el informe | F1 |

---

## 4. Fase F0 — Evaluación de hardware y elección de modelo

### 4.1 Datos a recolectar

| Dato | Cómo obtenerlo | Para qué |
| :--- | :--- | :--- |
| GPU (modelo, VRAM, cantidad) de cada integrante y del laboratorio de la EPIS | `nvidia-smi` | Tamaño máximo de modelo |
| RAM y disco libre | `free -h`, `df -h` | Pesos del modelo y base de datos |
| Sistema operativo y versión de CUDA/driver | `nvidia-smi`, `nvcc --version` | Compatibilidad del runtime |
| Acceso a nube con créditos académicos | Consultar a la universidad o al docente | Alternativa sin GPU local |
| ¿El docente exige LLM local? | Consulta al Dr. Calienes | Define si una API es admisible |

### 4.2 Matriz de decisión

Las necesidades de memoria son **orientativas** y deben verificarse con la documentación de cada runtime y la tarjeta del modelo elegido *(verificar)*.

| Opción | VRAM orientativa | Cuándo conviene | Costo para el artículo |
| :--- | :--- | :--- | :--- |
| 70B cuantizado a 4 bits (vLLM) | ~40 GB o más *(verificar)* | Solo si el laboratorio tiene GPU de clase profesional o varias GPU | Cumple el stack original |
| Modelo de 7B–9B cuantizado (vLLM, llama.cpp u Ollama) | ~5–10 GB *(verificar)* | **Opción base**: corre en una GPU de consumo | Cambiar 3.9 y declarar la limitación |
| Modelo de 7B–9B en CPU | RAM de 16 GB o más | Sin GPU; sirve para desarrollar y para pruebas de humo | Latencia de segundos a decenas de segundos por llamada; reportarla |
| API externa de un proveedor | Ninguna | Último recurso | Rompe el argumento "todo local" salvo que solo reciba hashes; hay que declararlo y aceptarlo con el docente |

Criterios para elegir el modelo concreto (comprobar en la versión exacta que se descargue):

- Soporte de *tool calling* o salida estructurada en el runtime elegido.
- Licencia compatible con uso académico.
- Disponibilidad de pesos cuantizados.
- Reproducibilidad: versión del modelo y del runtime fijadas.

### 4.3 Prueba de humo (30 a 60 minutos por candidato)

1. Cargar el modelo en el runtime elegido y anotar versión, cuantización y VRAM usada.
2. Una llamada de texto simple: medir tiempo hasta el primer token y tokens por segundo.
3. Una llamada con **una herramienta** (por ejemplo `get_stock`) y salida JSON validada contra un esquema: repetirla 20 veces con temperatura 0 y anotar cuántas devuelven JSON válido y la herramienta correcta.
4. Registrar los resultados en la tabla de decisión.

**Criterio de salida de F0 *(propuesta)*:** modelo y runtime elegidos, con al menos 90 % de JSON válido en la prueba de 20 llamadas, o una estrategia de salida restringida (*guided decoding*) que lo asegure. El umbral es una propuesta del plan, no una norma.

---

## 5. Arquitectura objetivo

### 5.1 Flujo

```mermaid
flowchart LR
    IN["expedientes_anon.jsonl<br/>(solo hash_id y perfil declarado)"] --> SUP
    subgraph G["Grafo acíclico (LangGraph)"]
        SUP["Supervisor"] --> CLA["Clasificador"] --> AUD["Auditor"] --> ASG["Asignador"]
    end
    CLA -. "query_padron (A)" .-> MCP["Cliente MCP (stdio)"]
    AUD -. "check_subsidio (A)" .-> MCP
    ASG -. "get_stock (A) / reserve_stock (B)" .-> MCP
    MCP --> SRV["mcp_server.py"] --> DB[("welfare.db")]
    CLA & AUD & ASG -. "prompts" .-> LLM["Interfaz LLM"]
    LLM -. "registro de prompts" .-> PIIAUD["Auditoría de PII (canarios)"]
    ASG --> OUT["Dictamen JSON + results.csv"]
```

### 5.2 Lógica determinista (fuente de la decisión)

Orden de evaluación *(propuesta, decisión D-6)*:

1. **Inconsistencia:** comparar el perfil declarado (payload) con el registrado (`query_padron`) usando la tolerancia D-5 → `OBSERVADO_INCONSISTENTE`.
2. **Duplicidad:** `check_subsidio(hash_id, hash_alt)` con vigencia en la ventana de 6 meses → `RECHAZADO_DUPLICADO`.
3. **Elegibilidad:** `score_vulnerabilidad` sobre el perfil declarado frente al umbral 0.50 → `RECHAZADO_NO_ELEGIBLE`.
4. **Asignación:** `get_stock` del almacén de la zona; si hay stock, el Supervisor emite el `confirm_token` y se llama a `reserve_stock` → `APROBADO`. Si `reserve_stock` devuelve un error (sin stock, revalidación fallida), el expediente queda con la decisión correspondiente y el error en la traza.

### 5.3 Rol del LLM (decisión D-2)

El LLM se usa en **tres puntos acotados**, siempre con salida estructurada (Pydantic):

1. **Elegir y parametrizar las llamadas a herramientas MCP** de cada nodo.
2. **Redactar la justificación** del dictamen a partir de los resultados de las herramientas.
3. **Señalar inconsistencias** entre lo declarado y lo registrado.

**Guardarraíl:** el Supervisor recalcula la decisión por la ruta determinista (5.2). Si la salida del LLM contradice ese resultado, **gana el determinista**, el expediente se marca `requiere_revision_humana = true` y se cuenta como *discrepancia*. Esa tasa se reporta como indicador (V7). Esto es coherente con [4], que advierte contra delegar la asignación al LLM.

### 5.4 Estado del grafo (esquema orientativo)

```python
class SolicitudState(BaseModel):
    exp_id: str
    hash_id: str
    hash_alt: str
    ingreso_declarado: float
    integrantes: int
    discapacidad: int
    zona: str
    # resultados de herramientas
    perfil_registrado: dict | None = None
    subsidio: dict | None = None
    stock: dict | None = None
    reserva: dict | None = None
    # decisiones
    decision_determinista: Literal["APROBADO", "RECHAZADO_NO_ELEGIBLE",
                                   "RECHAZADO_DUPLICADO", "OBSERVADO_INCONSISTENTE"] | None = None
    decision_llm: str | None = None
    discrepancia: bool = False
    requiere_revision_humana: bool = False
    justificacion: str | None = None
    # trazabilidad
    t_inicio: float | None = None
    t_fin: float | None = None
    n_llamadas_mcp: int = 0
    n_tokens_in: int = 0
    n_tokens_out: int = 0
    errores: list[str] = []
```

El payload de entrada es **solo** `expedientes_anon.jsonl`; el CSV con PII sintética nunca entra al grafo.

### 5.5 Interfaz de LLM intercambiable

Una clase mínima con un método `generar(prompt, esquema) -> objeto validado`, con implementaciones para: *mock* determinista (F2 y F3), modelo local (F4) y, si se acepta, API externa. Todo `prompt` pasa por una única función que **registra el texto enviado** para la auditoría de PII (sección 7.3). Parámetros fijos: temperatura 0, semilla fija, versión del modelo y del runtime registradas.

---

## 6. Fases, entregables y criterios de salida

| Fase | Contenido | Entregable | Criterio de salida | Necesita GPU | Sección del informe |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **F0** | Evaluación de hardware y prueba de humo | Tabla de hardware y modelo elegido | Sección 4.3 cumplida | Sí | 3.9 |
| **F1** | Especificación: esquemas Pydantic, contratos de nodos, tolerancias D-5, precedencia D-6, plantillas de prompt versionadas, política de errores | Documento de diseño aprobado | Revisión cruzada del equipo | No | 4.2, 4.5, 4.6 |
| **F2** | Cliente MCP y adaptadores con LLM *mock* | Un expediente recorre el flujo | Pruebas unitarias de cada adaptador, incluido el manejo de `{"error": ...}` | No | 4.6, 4.7 |
| **F3** | Nodos, Supervisor y guardarraíl con *mock* | Grafo completo con *mock* | Prueba e2e sobre un subconjunto y concordancia 100 % con la ruta determinista | No | 4.5, 4.8 |
| **F4** | Integración del modelo local tras la interfaz | Mismo e2e con modelo real | Tasa de salida válida medida y reportada | Sí | 3.9, 5.3 |
| **F5** | Auditoría de PII sobre prompts (canarios) | `pii.json` | 0 canarios en los prompts del lote; informe del conteo total de tokens | No | 5.2, 5.6 |
| **F6** | Ejecutor de la línea base y generación de `results.csv` | `results.csv` válido | Columnas del contrato 7.4; todos los exp_id presentes | No | 5.1 |
| **F7** | Corrida real de 1,000 expedientes y captura de resultados descriptivos | Resultados con versiones y semilla | Tablas 5.1 a 5.3 del informe completas | Sí | 5 |

**Dependencia clave:** F1, F2, F3, F5 y F6 no dependen de la GPU y concentran la mayor parte del trabajo. Pueden empezar en cuanto se apruebe este plan; la GPU solo condiciona F0, F4 y F7.

---

## 7. Especificaciones clave

### 7.1 Política de errores y reintentos

- Un resultado `{"error": ...}` de una herramienta **no** interrumpe el grafo: se registra en `errores` y la decisión se resuelve por la regla correspondiente.
- Salida del LLM no válida: hasta 2 reintentos con el mismo prompt. Si sigue inválida, se usa solo la ruta determinista y se cuenta como fallo de salida estructurada (V8).
- Todo `reserve_stock` usa una `idempotency_key` derivada de forma determinista del `exp_id` (por ejemplo, un hash truncado), de modo que reejecutar una corrida no duplique reservas.

### 7.2 Anonimización y PII

- `hash_id` y `hash_alt` se calculan fuera del grafo (en el generador) con HMAC-SHA256 y secreto; el orquestador nunca ve DNI, nombres, teléfono ni correo.
- Los prompts solo contienen `exp_id`, hashes, el perfil socioeconómico declarado y los resultados de las herramientas.
- Quedan los **cuasi-identificadores** (zona, carga familiar, discapacidad, quintil, ingreso). Es una limitación declarada: "0 PII" no garantiza ausencia de riesgo de reidentificación (informe, 2.2.5). La verificación de k-anonimato queda como trabajo futuro.

### 7.3 Auditoría de prompts

1. La función única de envío al LLM escribe cada prompt y cada llamada de herramienta (argumentos) en un registro local.
2. Un auditor posterior busca en ese registro todas las cadenas de `pii_canaries.json` (DNI, teléfonos, correos, nombres, apellidos largos) y los patrones de formato (8 dígitos, correo, móvil de 9 dígitos).
3. Salida: `{"tokens_pii": k, "tokens_total": N}`. Con k = 0 se reporta el límite superior exacto de Clopper-Pearson (aproximadamente 3/N, regla de tres).
4. **Prueba de control:** inyectar un canario a propósito en un prompt de prueba y comprobar que el auditor lo detecta. Sin esta prueba, un resultado de cero no es creíble.
5. Declarar que la auditoría cubre prompts y argumentos de herramientas, no el interior del modelo.

### 7.4 Línea base y contrato de `results.csv`

**Línea base *(propuesta, D-7)*:** procedimiento de reglas sin LLM, que (a) calcula el score con el baremo sobre el perfil declarado, (b) detecta duplicidad solo por coincidencia **exacta** de `hash_id` en `padron_historico` dentro de la ventana, y (c) no compara declarado frente a registrado, o lo hace con una regla simple declarada. Debe documentarse qué reglas aplica, porque los indicadores de la problemática dependen de eso.

**Columnas:** `exp_id, t_base_s, base_decision, t_proto_s, proto_decision`, con las decisiones en el dominio de cuatro clases. `t_base_s` es tiempo de máquina de la línea base, **no** tiempo humano; el informe lo declara así.

### 7.5 Reproducibilidad

Registrar y publicar junto con los resultados: semilla del dataset (42), hashes SHA-256 de `dataset_manifest.json`, versiones de Python, SDK de MCP, LangGraph, runtime del LLM y modelo con su cuantización, temperatura, semilla del LLM, hardware, y las tres claves como variables de entorno (**nunca** en el repositorio).

---

## 8. Plan de pruebas

| Nivel | Qué verifica | Fase |
| :--- | :--- | :--- |
| Unitarias de adaptadores | Formato de argumentos, manejo de errores del servidor | F2 |
| Unitarias de nodos | Cada nodo con casos construidos a mano (normal, límite, duplicado exacto, duplicado con DNI errado, inconsistente) | F3 |
| Guardarraíl | LLM *mock* que devuelve una decisión equivocada: debe ganar la ruta determinista y marcarse discrepancia | F3 |
| e2e con *mock* | Los 1,000 expedientes con decisión idéntica a la ruta determinista | F3 |
| Propiedades del servidor | Las 19 pruebas existentes (reejecutar) | F2 |
| Idempotencia de corrida | Reejecutar el lote y comprobar que no se duplican reservas ni cambia el stock | F3, F7 |
| PII | Prueba de control con canario inyectado y auditoría del lote | F5 |
| Reproducibilidad | Dos corridas con la misma semilla producen las mismas decisiones deterministas | F7 |

---

## 9. Estructura de repositorio *(propuesta)*

```
gesiti/
├── scripts/                 # ya existente (common, dataset, mcp_server, tests, stats)
├── orchestrator/
│   ├── state.py             # SolicitudState
│   ├── mcp_client.py        # cliente stdio y adaptadores
│   ├── llm.py               # interfaz, mock, local
│   ├── nodes.py             # Clasificador, Auditor, Asignador, Supervisor
│   ├── graph.py             # armado del grafo
│   ├── pii_audit.py         # registro y auditoría de prompts
│   └── prompts/             # plantillas versionadas
├── baseline/
│   └── run_baseline.py
├── run_batch.py             # genera results.csv
├── tests/
├── data/                    # generado, no versionar claves
└── README.md
```

---

## 10. Riesgos

| Riesgo | Efecto | Mitigación |
| :--- | :--- | :--- |
| Modelo pequeño con *tool calling* poco fiable | Salida inválida, discrepancias frecuentes | Salida restringida, reintentos acotados, el guardarraíl, y medir y reportar la tasa |
| Sin GPU disponible | No se puede correr F4 y F7 con modelo real | Modelo en CPU para pruebas; decidir API con el docente; el resto del plan sigue |
| Ground truth circular | La exactitud de clasificación mide fidelidad al baremo, no calidad de focalización real | Declararlo en 5.5 del informe; no presentarla como validación de focalización |
| Dataset sintético | Resultados no generalizables | Limitaciones explícitas; datos reales como trabajo futuro |
| Versión del SDK de MCP | Comportamiento distinto entre 1.x y 2.x | Fijar y declarar (D-8) |
| Fuga de claves al repositorio | Pérdida de la garantía de anonimización | Variables de entorno y `.gitignore` |
| Cambio de alcance no aceptado por el docente | Rehacer la sección 5 | Consulta previa; mantener 5.6 como protocolo |
| Duplicidad trivial (100/100 por hash) | Indicador sin valor informativo | D-3 y declarar el techo teórico del manifiesto |

---

## 11. Reparto y cronograma *(propuesta; no acordado)*

| Fase | Responsable propuesto | Revisa |
| :--- | :--- | :--- |
| F0 | Quien tenga acceso a la GPU, con Paolo | Piero |
| F1 | Piero | Gabriel y Santiago |
| F2 | Gabriel | Piero |
| F3 | Piero | Gabriel |
| F4 | Piero | Paolo |
| F5 | Gabriel | Paolo |
| F6 | Paolo | Gabriel |
| F7 | Paolo | Piero y Joe |
| Informe (secciones 5 a 9) | Joe consolida; Paolo redacta 5; Piero 4 | Cruzada |

**Cronograma:** se expresa en semanas relativas porque aún no se conoce la fecha límite. *(Completar con las fechas reales.)*

| Semana | Hitos |
| :--- | :--- |
| S0 | Aprobar este plan; decisiones D-1 a D-9; F0 |
| S1 | F1; inicio de F2 y F6 en paralelo |
| S2 | F2, F3 y F5 |
| S3 | F4 |
| S4 | F7; completar tablas del informe; secciones 6 a 9 |
| S5 | Revisión cruzada, ajuste del Resumen y diapositivas (MODO 3) |

---

## 12. Criterios de aceptación global (*Definition of Done*)

- [ ] F0 cerrada y decisión D-1 documentada.
- [ ] Las 19 pruebas del servidor y las nuevas pruebas pasan en el entorno del equipo.
- [ ] Los 1,000 expedientes recorren el grafo y producen `results.csv` válido.
- [ ] 0 canarios en prompts, con prueba de control que demuestra que el auditor detecta una fuga inyectada.
- [ ] V6 (ejecución completa), V7 (discrepancia), V8 (fallo de salida estructurada) y V9 (completitud de la justificación) reportadas.
- [ ] Versiones, semilla y hardware registrados.
- [ ] Todas las cifras † del informe sustituidas por salidas reales o eliminadas.
- [ ] Limitaciones y trabajo futuro redactados.

---

## 13. Lista de comprobación de F0 (para el equipo)

- [ ] Reunir `nvidia-smi`, RAM y disco de cada candidato.
- [ ] Consultar acceso a laboratorio o nube.
- [ ] Consultar al docente sobre LLM local frente a API.
- [ ] Probar al menos dos modelos de 7B–9B con la prueba de humo (4.3).
- [ ] Rellenar la matriz de decisión (4.2) y fijar D-1.
