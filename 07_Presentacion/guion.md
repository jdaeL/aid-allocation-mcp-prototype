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

**Qué señalar en pantalla.** En la diapositiva 2, relacionar cada etapa con su comprobación. El diseño se plasma en el grafo y la separación de zonas. La implementación se comprueba con la ejecución por MCP. La validación compara las decisiones y somete la reserva a controles específicos.

## Santiago · Datos y transparencia

«Evaluamos dos lotes independientes de mil expedientes. En S, los perfiles, las identidades y los historiales son sintéticos. En C, el perfil socioeconómico proviene de hogares de la ENAHO 2025. En ese lote también generamos las identidades, los sectores de atención, los historiales del prototipo y los casos de prueba.

»Para seleccionar perfiles de C se aplicó el peso anual de la encuesta sin reemplazo. Los faltantes de ingreso, integrantes o discapacidad se conservaron en los perfiles y se excluyeron del muestreo, sin imputación. Los dos lotes incluyen casos normales, duplicados, casos próximos al umbral e inconsistencias. Reportamos los resultados por separado porque las fuentes representan condiciones distintas. Los dictámenes de referencia usan el mismo baremo que el prototipo; su función es comprobar fidelidad a la regla. Piero mostrará cómo fluyen esos expedientes por la arquitectura.» [Generación de lotes](../04_Evidencia/I1/I1-4.txt) · [Mapeo y procedencia](../DATOS.md)

**Justificación técnica.** Inyectar casos conocidos permite saber qué expedientes deberían activar cada regla y desglosar los errores por tipo. La semilla y el manifiesto permiten repetir la generación. Las proporciones describen los lotes del experimento y sus cuotas.

## Piero · Arquitectura y decisiones

«El expediente ingresa al grafo sin identificadores directos. El Clasificador contrasta el perfil declarado con el padrón. Si es consistente, el Auditor consulta subsidios vigentes por las claves principal y alternativa. Cuando el expediente cumple las reglas, el Asignador consulta el inventario.

»El Supervisor resuelve en orden de inconsistencia, duplicidad, elegibilidad y asignación. El modelo simulado propone y justifica. El Supervisor toma el dictamen y solo autoriza la reserva cuando corresponde. El cliente invoca MCP por stdio. La zona A consulta SQLite en modo de solo lectura. La zona B revalida el token y las condiciones de la reserva, y protege el inventario ante reintentos. Paolo explicará cómo comparamos este recorrido con la línea base.» [Especificación F1](../02_Plan/especificacion_F1_gesiti.md) · [Verificación por stdio](../04_Evidencia/I2/I2-5.txt)

**Qué justificar con el diagrama.** El grafo coordina el orden de las comprobaciones. MCP conecta el grafo con un subproceso que expone las herramientas. Las decisiones se compararon expediente por expediente entre el cliente directo y el cliente por stdio sobre S. Esa paridad comprueba que el transporte preserva el comportamiento de la ruta evaluada.

## Paolo · Evaluación y resultados

«La línea base coteja el identificador exacto en el historial de subsidios activos y aplica el baremo al perfil declarado. El prototipo agrega una clave alternativa y el contraste con el padrón. Procesamos los mismos expedientes por ambas rutas, con una referencia propia para cada lote.

»La línea base coincidió con 900 de 1.000 decisiones en S y también en C. El prototipo coincidió con 984 en S y 986 en C. En duplicados, la línea base detectó 50 de 100 en cada lote; el prototipo detectó 84 en S y 86 en C. Además, señaló las 50 inconsistencias inyectadas de cada lote. Los duplicados que quedaron sin detectar se concentraron en casos con el DNI y el apellido alterados.

»Estas cifras describen los lotes controlados y el baremo común. Las tablas del artículo presentan intervalos exactos y matrices por fuente. Gabriel explicará cómo se verificaron los controles del flujo.» [Tablas S](../04_Evidencia/I4/tablas_S.md) · [Tablas C](../04_Evidencia/I4/tablas_C.md)

**Qué justificar con la tabla.** La comparación usa el mismo lote en ambas rutas. Para explicar el mecanismo, señalen los duplicados con error solo en el DNI: el cotejo exacto pierde la clave principal y el prototipo puede recuperar el expediente cuando coincide la clave alternativa. La tasa de detección de duplicados usa únicamente los duplicados inyectados como denominador.

## Gabriel · Guardarraíl, privacidad e integridad

«En la prueba de desacuerdo deliberado, el Supervisor conservó las cuatro decisiones deterministas y registró una discrepancia por expediente. Solo el caso aprobado solicitó una reserva.

»En privacidad, auditamos las entradas registradas del modelo simulado y los argumentos de las herramientas. Encontramos cero coincidencias con canarios conocidos en 31.684 tokens léxicos de S y en 26.662 de C. En un control separado inyectamos un canario y el auditor lo detectó. Esto delimita qué se pudo observar en los canales registrados. También verificamos los permisos de consulta, la idempotencia y el inventario bajo concurrencia con SQLite local. Ahora mostraremos la ejecución del grafo y el efecto de reintentar una reserva.» [Control deliberado](../04_Evidencia/I2/I2-4.txt) · [Control positivo](../04_Evidencia/I3/I3-1.txt) · [Auditoría S](../04_Evidencia/I4/S/pii.json) · [Auditoría C](../04_Evidencia/I4/C/pii.json)

**Qué distingue a las pruebas.** El desacuerdo deliberado verifica el guardarraíl. El canario inyectado comprueba que el auditor detecta el patrón buscado. El reintento y el token inválido verifican dos controles distintos de la escritura. Cada prueba tiene una entrada de control y un resultado observable.

## Piero y Gabriel · Demostración del prototipo

### Preparación fuera del tiempo de exposición

Iniciar Docker Desktop en modo Linux. Desde la carpeta del [ZIP extraído](../01_Informe/entrega/prototipo_gesiti.zip), construir la imagen y probar los dos comandos de abajo. Dejar una terminal para cada bloque. Ampliar la letra para que se lean el dictamen y los conteos. Si el entorno falla, abrir la salida archivada e indicar al docente que se está mostrando la ejecución verificada. [Evidencia de la demostración](../04_Evidencia/I5/I5-7_demostracion.txt)

```powershell
docker build -f Dockerfile.entrega -t gesiti-prototipo .
```

### 11:00–12:30 · Piero · Recorrido completo por MCP

```powershell
docker run --rm --network none gesiti-prototipo sh -ec 'python -W ignore::UserWarning generate_dataset.py --n 1000 --n-dup 100 --seed 42 --dup-mix 0.4 0.3 0.1 0.2 --out /tmp/S >/tmp/generacion.log; python -W ignore::UserWarning run_graph.py --llm mock --client stdio --data /tmp/S'
```

1. **Al ejecutar:** «Este comando genera S con una semilla fija, abre el servidor MCP como subproceso y ejecuta el grafo por stdio. Docker crea un entorno temporal sin acceso a red».
2. **Al terminar:** señalar `Procesados: 1000`, `Coincidencias con ground truth: 984/1000` y `Discrepancias modelo/guardarraíl: 0`. «Las dos últimas líneas responden preguntas distintas. La primera compara los dictámenes con las etiquetas de referencia. La otra cuenta desacuerdos entre las propuestas del modelo simulado y la ruta determinista». Si preguntan por los 16 casos, indicar que en S fueron duplicados con DNI y apellido alterados.
3. **Transición:** «Vimos el comportamiento del lote completo. Ahora Gabriel mostrará qué protege una reserva individual».

### 12:30–14:15 · Gabriel · Reserva, reintento y controles

```powershell
docker run --rm --network none gesiti-prototipo sh -ec 'python -W ignore::UserWarning generate_dataset.py --n 1000 --n-dup 100 --seed 42 --dup-mix 0.4 0.3 0.1 0.2 --out /tmp/S >/tmp/generacion.log; python -W ignore::UserWarning demo_bitacora.py --data /tmp/S'
```

El segundo contenedor regenera S y ejecuta un ensayo focalizado de las funciones del servidor. La prueba de transporte por stdio es el bloque anterior.

| Mostrar en este orden | Explicación |
| :--- | :--- |
| `Zona A get_stock`, con stock **1.500** | «Partimos de una consulta de solo lectura y anotamos el stock inicial». |
| Primera `reserve_stock` con `CONFIRMED` y reintento con el **mismo** `reserva_id` e `idempotente: true` | «La primera llamada confirma la reserva. Al repetirla con la misma clave, el servidor devuelve la reserva existente». El valor del identificador puede variar entre corridas; comparen los dos de la misma salida. |
| Stock final **1.499** | «La diferencia de una unidad demuestra que el reintento no volvió a descontar». |
| `TOKEN_INVALIDO` y `ARGUMENTO_INVALIDO` | «Son rechazos esperados. Uno comprueba la autorización de escritura; el otro, la validación del formato de entrada». |
| Una línea con `digest` y `firma`, y la última respuesta **NO** | «La bitácora registra la operación y su resultado. En este ensayo, el identificador del hogar y el del expediente no aparecieron en claro». |

A las **14:15**, volver a la diapositiva 8 y pasar la palabra a Joe, aunque quede alguna línea secundaria de la terminal por explicar.

## Joe · Cierre y preguntas

«El prototipo ejecutó localmente el contraste de expedientes y la reserva bajo control determinista. En los dos lotes pudimos identificar dónde falla el cotejo exacto y qué aporta la clave alternativa. La evaluación usa un modelo simulado y una referencia derivada del mismo baremo; por eso las conclusiones corresponden a validación funcional. El piloto con una entidad y la evaluación con un modelo real quedan como trabajo futuro.»

Durante las preguntas, Joe modera. Santiago responde sobre ENAHO y el muestreo; Piero sobre el grafo y el Supervisor; Paolo sobre métricas, referencia y tiempos; Gabriel sobre MCP, reserva y privacidad.
