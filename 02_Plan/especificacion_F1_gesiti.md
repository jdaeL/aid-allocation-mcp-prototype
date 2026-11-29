# F1 — Especificación del orquestador GESITI

**Versión 1.0 · 29 de noviembre de 2026 · Pendiente de revisión cruzada**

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

## Verificación y aprobación

| Condición de G1 | Evidencia o estado |
| :--- | :--- |
| Perfiles C listos | [I1-3](../04_Evidencia/I1/I1-3.txt) |
| Cliente MCP por stdio listo | [I2-5](../04_Evidencia/I2/I2-5.txt) |
| Comportamiento del diseño | [Esquema](../04_Evidencia/I2/I2-2.txt) · [Corrida](../04_Evidencia/I2/I2-3.txt) · [Desacuerdo deliberado](../04_Evidencia/I2/I2-4.txt) |
| Documento de diseño aprobado | Pendiente de revisión cruzada de Gabriel y Santiago y registro de la conformidad del equipo. |
