# L3 · Servidor, transporte y PII (4.4, 4.7 y 5.2)

[BORRADOR] Aporte para integración en el informe v5.

Las consultas de padrón, subsidio y stock operan en la zona de lectura. La reserva opera en la zona transaccional y combina confirmación del Supervisor, revalidación en el servidor e idempotencia. El cliente por `stdio` abre una sesión MCP con un subproceso local y mantiene la misma interfaz del cliente directo. En S, ambas rutas produjeron las mismas decisiones y marcas de discrepancia expediente por expediente. [Pruebas MCP y paridad](../../04_Evidencia/I2/I2-5.txt) · [Regresión del servidor](../../04_Evidencia/I2/I2-3.txt)

La auditoría de PII inspeccionó las entradas estructuradas del modelo simulado y los argumentos de las cuatro herramientas. Se omitió el token de confirmación del registro. La medida usa tokens léxicos y compara sus valores con los canarios conocidos de cada lote. En S se observaron 0 coincidencias de 31.684 tokens y en C, 0 de 26.662. Una ejecución de control separada detectó el canario inyectado. La cobertura se limita a las entradas registradas y al corpus de canarios. La evaluación de riesgo de reidentificación queda fuera de esta medición. [Control positivo](../../04_Evidencia/I3/I3-1.txt) · [Auditoría S](../../04_Evidencia/I4/S/pii.json) · [Auditoría C](../../04_Evidencia/I4/C/pii.json)
