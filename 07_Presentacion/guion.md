# Guion de exposición GESITI 2026B

**Duración máxima: 20 minutos.** La exposición, la demostración y el cierre ocupan 15 minutos. Los 5 restantes se reservan para las preguntas que indique el docente. El cronómetro empieza a la hora asignada. [Indicaciones del docente](../08_Insumos_docente/INDICACIONES%20EXP.%20TRABAJO%20FINAL%20DE%20INVESTIGACION%20-%20GESITI%202026B.md)

| Tiempo | Diapositiva | Expone | Contenido |
| :--- | :--- | :--- | :--- |
| 00:00–02:00 | 1 y 2 | Joe | Problema, objetivo y enfoque |
| 02:00–04:00 | 3 | Santiago | Fuentes S y C y diseño de los lotes |
| 04:00–06:00 | 4 | Piero | Arquitectura, MCP y Supervisor |
| 06:00–08:45 | 5 y 6 | Paolo | Línea base, medición y resultados |
| 08:45–11:00 | 7 | Gabriel | Guardarraíl, privacidad e integridad |
| 11:00–14:15 | 8 | Piero y Gabriel | Demostración del prototipo |
| 14:15–15:00 | 8 | Joe | Conclusión y límites |
| 15:00–20:00 | 8 | Equipo | Preguntas, si el docente las solicita |

## Joe · Problema, objetivo y método

«En un expediente de asistencia social hay tres decisiones que deben quedar respaldadas: comprobar lo declarado por el hogar, detectar si ya recibió un subsidio vigente y reservar un recurso cuando corresponde. Una variación en el documento o en el apellido puede dificultar el cotejo con el padrón. Una diferencia de ingresos o integrantes, por su parte, puede requerir revisión.

»Nuestra pregunta fue si una arquitectura multiagente conectada por MCP permite ejecutar y verificar ese flujo sin ceder el dictamen al modelo. Seguimos investigación en ciencias del diseño. Construimos el prototipo, definimos controles observables y lo probamos en dos lotes. Usamos una línea base de reglas para caracterizar qué pierde el cotejo exacto en las condiciones del experimento. Santiago explicará de dónde salen los expedientes y qué elementos se generaron para la prueba.»

## Santiago · Datos y transparencia

«Evaluamos dos lotes independientes de mil expedientes. En S, los perfiles, las identidades y los historiales son sintéticos. En C, el perfil socioeconómico proviene de hogares de la ENAHO 2025. En ese lote también generamos las identidades, los sectores de atención, los historiales del prototipo y los casos de prueba.

»Para seleccionar perfiles de C se aplicó el peso anual de la encuesta sin reemplazo. Los faltantes de ingreso, integrantes o discapacidad se conservaron en los perfiles y se excluyeron del muestreo, sin imputación. Los dos lotes incluyen casos normales, duplicados, casos próximos al umbral e inconsistencias. Reportamos los resultados por separado porque las fuentes representan condiciones distintas. Los dictámenes de referencia usan el mismo baremo que el prototipo; su función es comprobar fidelidad a la regla. Piero mostrará cómo fluyen esos expedientes por la arquitectura.» [Generación de lotes](../04_Evidencia/I1/I1-4.txt) · [Mapeo y procedencia](../DATOS.md)

## Piero · Arquitectura y decisiones

«El expediente ingresa al grafo sin identificadores directos. El Clasificador contrasta el perfil declarado con el padrón. Si es consistente, el Auditor consulta subsidios vigentes por las claves principal y alternativa. Cuando el expediente cumple las reglas, el Asignador consulta el inventario.

»El Supervisor resuelve en orden de inconsistencia, duplicidad, elegibilidad y asignación. El modelo simulado propone y justifica. El Supervisor toma el dictamen y solo autoriza la reserva cuando corresponde. El cliente invoca MCP por stdio. La zona A consulta SQLite en modo de solo lectura. La zona B revalida el token y las condiciones de la reserva, y protege el inventario ante reintentos. Paolo explicará cómo comparamos este recorrido con la línea base.» [Especificación F1](../02_Plan/especificacion_F1_gesiti.md) · [Verificación por stdio](../04_Evidencia/I2/I2-5.txt)

## Paolo · Evaluación y resultados

«La línea base coteja el identificador exacto en el historial de subsidios activos y aplica el baremo al perfil declarado. El prototipo agrega una clave alternativa y el contraste con el padrón. Procesamos los mismos expedientes por ambas rutas, con una referencia propia para cada lote.

»La línea base coincidió con 900 de 1.000 decisiones en S y también en C. El prototipo coincidió con 984 en S y 986 en C. En duplicados, la línea base detectó 50 de 100 en cada lote; el prototipo detectó 84 en S y 86 en C. Además, señaló las 50 inconsistencias inyectadas de cada lote. Los duplicados que quedaron sin detectar se concentraron en casos con el DNI y el apellido alterados.

»Estas cifras describen los lotes controlados y el baremo común. Las tablas del artículo presentan intervalos exactos y matrices por fuente. Gabriel explicará cómo se verificaron los controles del flujo.» [Tablas S](../04_Evidencia/I4/tablas_S.md) · [Tablas C](../04_Evidencia/I4/tablas_C.md)

## Gabriel · Guardarraíl, privacidad e integridad

«En la prueba de desacuerdo deliberado, el Supervisor conservó las cuatro decisiones deterministas y registró una discrepancia por expediente. Solo el caso aprobado solicitó una reserva.

»En privacidad, auditamos las entradas registradas del modelo simulado y los argumentos de las herramientas. Encontramos cero coincidencias con canarios conocidos en 31.684 tokens léxicos de S y en 26.662 de C. En un control separado inyectamos un canario y el auditor lo detectó. Esto delimita qué se pudo observar en los canales registrados. También verificamos los permisos de consulta, la idempotencia y el inventario bajo concurrencia con SQLite local. Ahora mostraremos la ejecución del grafo y el efecto de reintentar una reserva.» [Control deliberado](../04_Evidencia/I2/I2-4.txt) · [Control positivo](../04_Evidencia/I3/I3-1.txt) · [Auditoría S](../04_Evidencia/I4/S/pii.json) · [Auditoría C](../04_Evidencia/I4/C/pii.json)

## Piero y Gabriel · Demostración del prototipo

Antes de exponer, verificar que Docker está iniciado, que la imagen del [ZIP del prototipo](../01_Informe/entrega/prototipo_gesiti.zip) está preparada y que la terminal está visible. Hacer la prueba con S. Si falla el entorno durante la exposición, mostrar la salida archivada de S y el paso de idempotencia en la evidencia de coordinación. [Corrida completa S](../04_Evidencia/I4/I4-1.txt) · [Demostración de bitácora](../04_Evidencia/I0/I0-2_entorno_coordinacion.txt)

1. **11:00–12:30 · Piero.** Ejecutar el lote sintético completo por MCP y señalar los campos «Procesados», «Coincidencias» y «Discrepancias». Explicar que las coincidencias se cuentan frente a la referencia del experimento.
2. **12:30–14:15 · Gabriel.** Mostrar la primera reserva, el reintento idempotente y el rechazo del token inválido. Señalar el cambio de stock y la bitácora firmada con argumentos resumidos mediante digest.

Comando de preparación desde el ZIP extraído:

```powershell
docker build -f Dockerfile.entrega -t gesiti-prototipo .
```

Comando para la demostración:

```powershell
docker run --rm --network none gesiti-prototipo sh -ec 'python -W ignore::UserWarning generate_dataset.py --n 1000 --n-dup 100 --seed 42 --dup-mix 0.4 0.3 0.1 0.2 --out /tmp/S; python -W ignore::UserWarning run_graph.py --llm mock --client stdio --data /tmp/S; python -W ignore::UserWarning demo_bitacora.py --data /tmp/S'
```

## Joe · Cierre y preguntas

«El prototipo ejecutó localmente el contraste de expedientes y la reserva bajo control determinista. En los dos lotes pudimos identificar dónde falla el cotejo exacto y qué aporta la clave alternativa. La evaluación usa un modelo simulado y una referencia derivada del mismo baremo; por eso las conclusiones corresponden a validación funcional. El piloto con una entidad y la evaluación con un modelo real quedan como trabajo futuro.»

Durante las preguntas, Joe modera. Santiago responde sobre ENAHO y el muestreo; Piero sobre el grafo y el Supervisor; Paolo sobre métricas, referencia y tiempos; Gabriel sobre MCP, reserva y privacidad.
