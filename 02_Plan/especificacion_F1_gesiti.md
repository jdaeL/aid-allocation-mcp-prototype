# F1 — Especificación del orquestador GESITI

**Versión 1.1 · 29 de noviembre de 2026 · Aprobada por revisión cruzada el 30 de noviembre de 2026**

El plan asigna F1 a Piero y la revisión a Gabriel y Santiago. Su criterio de cierre es el documento de diseño aprobado mediante revisión cruzada. La conformidad recibida para I2-5 corresponde a la integración por stdio. [Plan del prototipo](plan_prototipo_gesiti.md)

## Estado y contratos de los nodos

El grafo recibe `SolicitudAnonima`; el estado `SolicitudState` conserva hechos verificados, propuestas por rol, decisión final y marca de discrepancia. La entrada admite únicamente `exp_id`, los dos hashes, ingreso declarado, integrantes, discapacidad y sector sintético. El token de confirmación se genera en el Supervisor al momento de reservar y queda fuera del contexto del modelo. [Esquemas](../codigo/orchestrator/state.py) · [Contrato MCP](../contratos/CONTRATOS.md)

| Nodo | Entrada y herramienta | Actualización o salida |
| :--- | :--- | :--- |
| Clasificador | Expediente anonimizado; `query_padron(hash_id)` | Puntaje del baremo e inconsistencia. Continúa al Auditor si el perfil resulta consistente. |
| Auditor | Expediente consistente; `check_subsidio(hash_id, hash_alt)` | Vigencia del subsidio. Continúa al Asignador si no hay subsidio vigente y el puntaje cumple el baremo. |
| Asignador | Expediente elegible; `get_stock(zona)` | Identificador del artículo, si existe. Pasa el resultado al Supervisor. |
| Supervisor | Hechos de los nodos y propuestas del modelo | Decide el dictamen y marca discrepancias por expediente. Solo tras las comprobaciones favorables emite el token y llama a `reserve_stock` con una clave idempotente por expediente. |

[Nodos](../codigo/orchestrator/nodes.py) · [Grafo](../codigo/orchestrator/graph.py)

## Tolerancia, precedencia y errores

- **D-5.** Hay inconsistencia si el hogar no figura en el padrón, si difiere el número de integrantes o si la diferencia absoluta del ingreso supera el 10 % del valor absoluto declarado. Con ingreso declarado cero, cualquier diferencia supera la tolerancia. El 10 % es el valor predeterminado provisional.
- **D-6.** El Supervisor aplica inconsistencia, duplicidad, elegibilidad y asignación, en ese orden. Usa el baremo compartido. La aprobación requiere una reserva exitosa.
- **D-2 y D-9.** Una propuesta puede recomendar una consulta, señalar inconsistencia y justificar un dictamen. El grafo fija las consultas y sus argumentos a partir del expediente. El Supervisor conserva la decisión determinista y registra una discrepancia por expediente si una propuesta contradice la decisión o la consulta esperada, contradice el hecho de inconsistencia o incumple el esquema.
- **Errores.** Un error de herramienta o la falta de artículo para reservar produce `ERROR`. Una salida del modelo que falla la validación marca discrepancia y permite que continúe la ruta determinista. Un fallo de conexión o de protocolo que el cliente propaga interrumpe la corrida.

[Decisiones del proyecto](../DECISIONES.md) · [Modelo simulado](../codigo/orchestrator/llm.py)

## Plantillas de prompt v1.0

Estas plantillas especifican la futura invocación textual por rol. El modelo simulado de I2 recibe un contexto estructurado y construye su respuesta en Python.

**Instrucción común.** Recibir solo `ContextoModelo`. Devolver un objeto `PropuestaModelo` con `consulta` y `justificacion`. Informar `inconsistencia` y `decision` solo cuando los hechos disponibles lo permitan. Usar únicamente los valores admitidos por el esquema. Justificar la propuesta con esos hechos.

| Rol | Instrucción específica |
| :--- | :--- |
| Clasificador | Proponer `query_padron` con el `hash_id` del expediente como referencia. Señalar una inconsistencia si los hechos del cruce la confirman. |
| Auditor | Proponer `check_subsidio` con `hash_id` y `hash_alt` como referencias. Justificar cualquier propuesta de duplicidad a partir del subsidio vigente. |
| Asignador | Proponer `get_stock` para el sector del expediente. Justificar el dictamen a partir del baremo, el subsidio y la disponibilidad comprobada. |

## Revisión del autor (Piero, 29 de noviembre de 2026)

Contraste de esta especificación con `codigo/orchestrator/` y `run_smoke.py` en el commit `4110198`, el mismo de las corridas de S y C. **Ninguna resolución cambia el código**, así que ese commit sigue siendo el candidato al congelamiento de G2.

| # | Observación | Resolución |
| :-- | :--- | :--- |
| 1 | **V7 = 0/1.000 en S y en C es un resultado por construcción.** `MockLLM` recibe los hechos que ya calculó la ruta determinista (inconsistencia, subsidio, puntaje y stock) y los reproduce. [Modelo simulado](../codigo/orchestrator/llm.py) | Se declara en el informe. Que el guardarraíl detecta un desacuerdo lo respalda la prueba deliberada: 4/4 expedientes discrepantes y la decisión determinista se conservó. [I2-4](../04_Evidencia/I2/I2-4.txt) |
| 2 | **V8 no se mide por separado.** Si una propuesta falla la validación, `_proponer` marca `discrepancia` (V7) y no cuenta el fallo de esquema. Además, `MockLLM` construye en Python un `PropuestaModelo` válido, así que con el modelo simulado no hay fallos de esquema posibles. [Nodos](../codigo/orchestrator/nodes.py) | Se declara V8 como **no medible con el modelo simulado**. El contador propio y su medición quedan con el modelo real (I2-6) como trabajo futuro. |
| 3 | **V9 no tiene comprobación de completitud.** La justificación del modelo simulado es una frase fija por caso y no se verifica la traza por expediente. | Se declara V9 como **no medible con el modelo simulado**; queda como trabajo futuro con el modelo real. |
| 4 | **`ERROR` es un quinto valor de `Decision`**, fuera del dominio de cuatro clases del *ground truth*. Llevan a `ERROR` un error de herramienta, la falta de ítem y los fallos de `reserve_stock` (`SIN_STOCK`, `REVALIDACION_FALLIDA`, `TOKEN_INVALIDO`). | Se mantiene. `ERROR` cuenta como fallo de V6. En las corridas de S y C no hubo ningún `ERROR` (las cuatro clases suman 1.000 en cada fuente), así que V6 = 1.000/1.000 en ambas. Pendiente para L5: que `contratos/CONTRATOS.md` admita `ERROR` en `proto_decision`. |
| 5 | **Las plantillas v1.0 no se usan.** El modelo simulado arma su respuesta en Python y no se integró un modelo real (I2-6 opcional). | Se declara como limitación del prototipo, junto con la ficha de hardware. |
| 6 | **`run_smoke.py` divide la diferencia de ingreso entre el ingreso declarado.** Con un declarado igual a 0 fallaría; el Clasificador del grafo sí trata ese caso. [Prueba de humo](../codigo/run_smoke.py) | No afecta resultados: las corridas de S y C usaron el grafo. Queda como nota; no se toca el código. |
| 7 | **La clave de idempotencia es `sha256(exp_id)` y no incluye la fuente.** | Es correcto mientras cada fuente use su propia `welfare.db`, que es como se corrieron S y C. Queda como nota. |

### Texto propuesto para las secciones 5.2 y 5.3 del informe v5 (lo integra L5)

> **V7.** S: 0/1.000; C: 0/1.000. Con el modelo simulado este valor es cero por construcción, porque `MockLLM` recibe los hechos de la ruta determinista y los reproduce. La capacidad del Supervisor para registrar un desacuerdo y conservar la decisión determinista se verificó con una prueba deliberada (4/4).
>
> **V8 y V9.** No son medibles con el modelo simulado. `MockLLM` construye en Python una propuesta que siempre cumple el esquema y una justificación fija por caso. Su medición requiere integrar un modelo real tras la interfaz `LLMClient` y un contador propio de fallos de esquema [TF].

## Verificación y aprobación

| Condición de G1 | Evidencia o estado |
| :--- | :--- |
| Perfiles C listos | [I1-3](../04_Evidencia/I1/I1-3.txt) |
| Cliente MCP por stdio listo | [I2-5](../04_Evidencia/I2/I2-5.txt) |
| Comportamiento del diseño | [Esquema](../04_Evidencia/I2/I2-2.txt) · [Corrida](../04_Evidencia/I2/I2-3.txt) · [Desacuerdo deliberado](../04_Evidencia/I2/I2-4.txt) |
| Observaciones del autor | Resueltas sin cambios de código (sección anterior). |
| Documento de diseño aprobado | Revisión cruzada de Gabriel y Santiago y conformidad confirmadas por la coordinación del equipo el 30 de noviembre de 2026. |

**Registro de cierre.** La coordinación confirmó en la conversación del proyecto que Gabriel y Santiago revisaron y aprobaron F1 v1.1. No se detallaron observaciones adicionales en esa confirmación. El ajuste de `ERROR` en el contrato de resultados conserva su condición de seguimiento técnico.
