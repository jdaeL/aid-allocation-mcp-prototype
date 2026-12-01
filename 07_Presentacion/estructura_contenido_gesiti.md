# Estructura de contenido para la presentación GESITI

**Guion de planificación · Ocho diapositivas previstas**

La exposición debe responder tres preguntas: qué problema se estudió, cómo se verificó el prototipo y qué muestran las corridas por fuente. El foco es la validación funcional y la caracterización descriptiva.

## Tiempo de exposición

Las indicaciones GESITI 2026B fijan un bloque de **20 minutos** que incluye la exposición del artículo y la presentación del prototipo. El docente puede usar **5 minutos** de ese mismo bloque para preguntas. Para el ensayo, reservar 11 minutos para los bloques 1–7, 4 minutos para el cierre y la demostración del bloque 8, y 5 minutos para preguntas. La demostración del prototipo forma parte de la exposición. El tiempo disponible determina si se ejecuta en vivo o se muestra la evidencia archivada como respaldo.

El grupo debe respetar la hora de inicio y término y presentarse con traje elegante. Un retraso de 5 minutos anula la exposición según las indicaciones del curso.

## 1. Problema y pregunta de investigación

- **Mensaje.** La revisión de expedientes exige contrastar lo declarado, identificar subsidios duplicados y controlar la reserva del recurso.
- **Contenido visible.** Título abreviado, equipo y curso. Un flujo breve: expediente → verificación → dictamen → reserva. Resumir la pregunta de investigación en una línea sobre la viabilidad de coordinar esas tareas con agentes y MCP.
- **Para explicar.** El estudio reproduce mecanismos de falla en condiciones controladas. Las cifras de prevalencia externa requieren evidencia propia. [Informe v5, introducción](../01_Informe/en_trabajo/informe_gesiti_v5.md#1-introducción)

## 2. Objetivo, alcance y método

- **Mensaje.** Se diseñó, implementó y verificó un prototipo mediante *Design Science Research*.
- **Contenido visible.** Problema → diseño → implementación → verificación. Entregables: servidor MCP, grafo con Supervisor y evaluación de dos lotes. Acompañar con una línea sobre la línea base de reglas como instrumento de caracterización.
- **Para explicar.** La configuración evaluada usa un modelo simulado. La comparación con operadores, la inferencia estadística y la vía A con padrones de una entidad quedan como trabajo futuro. [Informe v5, alcance y metodología](../01_Informe/en_trabajo/informe_gesiti_v5.md)

## 3. Datos y transparencia de S y C

- **Mensaje.** Las dos fuentes se evalúan por separado y comparten un diseño de prueba.
- **Contenido visible.** Dos columnas: **S**, 1.000 expedientes completamente sintéticos; **C**, 1.000 expedientes con perfiles socioeconómicos de hogares ENAHO 2025 e identidades, historiales y casos de prueba sintéticos. Una franja común con 100 duplicados, 150 casos límite y 50 inconsistencias por lote.
- **Para explicar.** Mencionar el muestreo sin reemplazo ponderado por `FACTOR07` para C. La referencia se deriva del mismo baremo que aplica el prototipo. [Datos y procedencia](../DATOS.md) · [Generación de lotes](../04_Evidencia/I1/I1-4.txt)

## 4. Arquitectura y decisión del Supervisor

- **Mensaje.** El grafo coordina las consultas y el Supervisor toma el dictamen y autoriza la reserva.
- **Contenido visible.** Diagrama propuesto: expediente anonimizado → Clasificador → Auditor → Asignador → Supervisor. Mostrar las salidas tempranas hacia el Supervisor y el enlace MCP por `stdio` con SQLite. Distinguir herramientas de consulta y reserva.
- **Para explicar.** Presentar la precedencia inconsistencia → duplicidad → elegibilidad → asignación. El modelo simulado propone y justifica. En la reserva, el Supervisor emite la confirmación y el servidor revalida. [Especificación F1](../02_Plan/especificacion_F1_gesiti.md) · [Verificación por stdio](../04_Evidencia/I2/I2-5.txt)

## 5. Diseño de la evaluación

- **Mensaje.** Ambas rutas recorren los mismos expedientes y se comparan con la referencia de cada lote.
- **Contenido visible.** Cuadro de dos rutas. La **línea base** aplica el baremo al perfil declarado y coteja el identificador exacto. El **prototipo** cruza lo declarado con el padrón y comprueba duplicidad con claves principal y alternativa. Listar C1 a C4: coincidencia global, sensibilidad de duplicidad, exclusión errónea y error en casos límite.
- **Para explicar.** Los tiempos corresponden a máquinas. Los intervalos exactos y las matrices describen cada lote. La coincidencia con la referencia mide fidelidad a las reglas del experimento. [Línea base](../04_Evidencia/I3/I3-2.txt) · [Análisis descriptivo](../04_Evidencia/I4/I4-3.txt)

## 6. Resultados por fuente

- **Mensaje.** La diferencia observada se concentra en los duplicados detectados y en las inconsistencias señaladas.
- **Contenido visible.** Tabla breve como apoyo principal. Mostrar numeradores y denominadores. Reservar las matrices completas y los intervalos para las preguntas.

| Fuente | Coincidencias con la referencia, base / prototipo | Duplicados detectados, base / prototipo |
| :--- | :--- | :--- |
| S | 900/1.000 · 984/1.000 | 50/100 · 84/100 |
| C | 900/1.000 · 986/1.000 | 50/100 · 86/100 |

- **Para explicar.** El prototipo señaló 50/50 inconsistencias en cada lote. Los errores restantes se concentraron en duplicados con DNI y apellido alterados. [Tablas y matrices de S](../04_Evidencia/I4/tablas_S.md) · [Tablas y matrices de C](../04_Evidencia/I4/tablas_C.md)

## 7. Controles verificados y límites

- **Mensaje.** El guardarraíl sostuvo la decisión ante propuestas contradictorias y el control positivo comprobó la detección del auditor.
- **Contenido visible.** Dos bloques. **Guardarraíl:** cuatro discrepancias registradas en cuatro casos de desacuerdo deliberado, con decisiones deterministas preservadas. **PII:** 0/31.684 coincidencias con canarios en S y 0/26.662 en C, con detección del canario inyectado en el control separado.
- **Para explicar.** Las pruebas verifican el comportamiento de los controles en SQLite local y la auditoría cubre los canarios conocidos en las entradas registradas. La completitud de firmas por lote y los contadores independientes de salida estructurada y justificación siguen pendientes. [Control del guardarraíl](../04_Evidencia/I2/I2-4.txt) · [Control de PII](../04_Evidencia/I3/I3-1.txt) · [Mediciones y alcance](../04_Evidencia/I5/I5-3.txt)

## 8. Conclusión y demostración

- **Mensaje.** El prototipo ejecutó el flujo local y permitió observar los límites del cotejo exacto en S y C.
- **Contenido visible.** Una conclusión que responda a la pregunta inicial, una limitación sobre la referencia compartida y el modelo simulado, y el paso hacia una evaluación institucional futura.
- **Para demostrar.** Mostrar el recorrido del prototipo. Para una ejecución en vivo, usar un subconjunto breve de S por MCP y tener a mano la salida archivada del lote completo. Distinguir los conteos de la demostración de los resultados de las corridas documentadas. [Corrida S](../04_Evidencia/I4/I4-1.txt) · [Comandos de ejecución](../ENTORNO.md) · [Conclusiones y trabajo futuro](../01_Informe/en_trabajo/informe_gesiti_v5.md)
