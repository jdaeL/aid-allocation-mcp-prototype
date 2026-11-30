# L2 · Arquitectura y guardarraíl (4.5 y 4.6)

[BORRADOR] Aporte para integración en el informe v5.

LangGraph coordina tres nodos sobre un expediente anonimizado validado con Pydantic. El Clasificador consulta el padrón y contrasta el perfil registrado con el declarado. El Auditor comprueba la vigencia de subsidios por identificador principal y alternativo. El Asignador consulta existencias en el sector correspondiente. El Supervisor resuelve el expediente en orden de inconsistencia, duplicidad, elegibilidad y asignación. Cuando las comprobaciones permiten reservar, emite el token de confirmación y solicita la reserva con una clave idempotente por expediente. [Especificación F1](../../02_Plan/especificacion_F1_gesiti.md)

En la configuración evaluada, `MockLLM` genera propuestas estructuradas a partir de los hechos de cada etapa. El Supervisor conserva la decisión determinista y registra una sola discrepancia por expediente aun si hay varias propuestas contradictorias. El control deliberado produjo ocho propuestas incorrectas en cuatro expedientes. Se registraron cuatro discrepancias, se mantuvieron las cuatro decisiones deterministas y solo el caso aprobado solicitó reserva. El control con el modelo simulado habitual registró cero discrepancias en esos escenarios. [Prueba del guardarraíl](../../04_Evidencia/I2/I2-4.txt)

El uso de un modelo simulado permite verificar la integración y el control de decisiones. La capacidad de un modelo de lenguaje real para producir propuestas válidas y justificar casos queda como una limitación de la configuración evaluada.
