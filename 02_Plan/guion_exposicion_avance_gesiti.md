# GUION EXPOSITIVO — AVANCE DEL PROYECTO GESITI
## Qué cambió desde la primera entrega, con foco en el prototipo y su planificación

**Versión:** v1 (2 de noviembre de 2026)
**Basado en:** `informe_gesiti_v4_1.md`, `memoria_de_estado_gesiti_v3.md`, `plan_prototipo_gesiti.md` y las ejecuciones reales del equipo
**Duración propuesta:** unos 15 minutos de exposición más unos 6 de demostración del ambiente (los tiempos son propuestas; ajustar al tiempo que dé el docente)

> **Verificar antes de usar.** La columna «Primera entrega» de las tablas se reconstruyó a partir del informe v3 y de la memoria de estado v2, no del archivo exacto que se entregó. Contrastarla con lo realmente entregado y corregir cualquier diferencia.

---

## 0. Mensaje central (una sola idea)

> «Pasamos de un diseño con metas a un prototipo parcialmente construido y verificado, con un alcance honesto: lo que ya funciona lo demostramos, y lo que falta lo planificamos con fases, responsables y criterios de salida.»

**Tres cosas que el público debe recordar**

1. Redefinimos el alcance porque no podíamos sostener cifras sin medirlas.
2. El servidor MCP ya está implementado y verificado: 19 de 19 pruebas aprobadas, más una prueba de punta a punta de 1,000 expedientes.
3. El resto del prototipo (cliente MCP, grafo, modelo local) está planificado en fases, y la única dependencia externa es evaluar el hardware.

---

## 1. Resumen de cambios: antes y ahora

| Aspecto | Primera entrega | Ahora |
| :--- | :--- | :--- |
| Alcance | Evaluación cuasiexperimental con $H_1$ (reducción $\geq 80\%$, exactitud y sensibilidad $> 95\%$, $0\%$ de PII) | Diseño, implementación y **validación funcional**, con caracterización de la problemática; la evaluación inferencial pasa a trabajo futuro |
| Cifras | Metas presentadas junto a los resultados (1.24 s, 98.4 %, 98.0 %, 14.5 min) | Eliminadas las que no tenían medición ni fuente; solo se reportan valores medidos |
| Prototipo | Diseño en papel | Servidor MCP implementado y verificado; dataset reproducible; prueba de punta a punta sin LLM |
| Seguridad | Descrita | Implementada: anonimización con HMAC (no SHA-256 simple), zonas A y B, doble confirmación, idempotencia, bitácora firmada sin PII |
| Modelo de lenguaje | Llama-3-70B local dado por hecho | Decisión pendiente tras evaluar el hardware; rol acotado y guardarraíl determinista |
| Planificación | Cronograma general | Plan de 8 fases (F0 a F7) con entregables, criterios de salida, riesgos y 9 decisiones registradas |
| Ambiente | No existía | Docker reproducible entre integrantes |
| Rigor | Sin declarar limitaciones clave | Limitaciones explícitas: datos sintéticos, referencia circular, línea base definida por nosotros |

---

## 2. Guion por bloques

### Bloque 1 — Dónde estábamos y dónde estamos (Joe, ~2 min)

**Pantalla:** tabla de la sección 1 (antes y ahora).

**Texto sugerido**

«En la primera entrega presentamos el diseño de una arquitectura multiagente con MCP y una evaluación cuasiexperimental con metas muy concretas: reducir el tiempo de validación en al menos 80 %, superar el 95 % de exactitud y no filtrar ninguna PII.

Desde entonces hicimos tres cosas. Primero, revisamos con honestidad qué podíamos sostener. Segundo, construimos y verificamos la parte del prototipo que no depende del modelo de lenguaje. Tercero, planificamos con detalle lo que falta. Hoy les mostramos esos tres cambios, y al final una demostración del ambiente funcionando.»

### Bloque 2 — Por qué redefinimos el alcance (Joe y Santiago, ~2 min)

**Pantalla:** lista corta de los tres motivos y de la nueva estructura (dentro y fuera del alcance).

**Texto sugerido**

«Redefinimos el alcance por tres motivos. Uno: varias cifras del informe eran metas, no mediciones; por ejemplo, el tiempo de revisión manual no tenía una medición ni una fuente. Dos: una comparación inferencial exige una línea base humana medida, que no tenemos. Tres: el prototipo todavía no estaba completo, y no se puede evaluar lo que no existe.

Entonces cambiamos la pregunta. En vez de demostrar una mejora, mostramos que el prototipo cumple propiedades verificables de privacidad, integridad y trazabilidad, y caracterizamos los modos de falla de un cotejo exacto sobre datos sintéticos. La evaluación comparativa, con su protocolo estadístico ya escrito y automatizado, queda como trabajo futuro.

Eliminamos las cifras sin respaldo y las listamos en un anexo del informe. Preferimos un alcance menor y defendible a uno mayor y frágil.»

**Notas del orador:** no pedir disculpas por el cambio; presentarlo como una decisión metodológica. Si preguntan, el cambio se consultará con el docente (ver sección 4).

### Bloque 3 — Arquitectura y cambios de diseño (Piero, ~2.5 min)

**Pantalla:** diagrama de la arquitectura (4.3 del informe) y recuadro del guardarraíl.

**Texto sugerido**

«La arquitectura sigue siendo la misma: tres agentes, Clasificador, Auditor y Asignador, bajo un Supervisor. Lo que cambió es el papel del modelo de lenguaje.

La decisión final la toma una ruta determinista: el baremo, la regla de vigencia y el stock. El modelo interviene en tres puntos acotados: elegir y parametrizar las llamadas a herramientas, redactar la justificación y señalar inconsistencias. El Supervisor recalcula la decisión y, si el modelo la contradice, prevalece la regla y registramos una discrepancia. Eso responde a la objeción de que un LLM no debería decidir solo una asignación de recursos.

Aprendimos también al implementar. El identificador anónimo ahora usa HMAC con secreto, porque un hash simple de un DNI de ocho dígitos se revierte por fuerza bruta. Y `reserve_stock` recibe el identificador del hogar, para que el servidor revalide por su cuenta elegibilidad y subsidio antes de escribir. Es la segunda confirmación.»

### Bloque 4 — Servidor MCP implementado y verificado (Gabriel, ~2.5 min)

**Pantalla:** tabla de propiedades y pruebas (5.2 del informe) y captura de `19 passed`.

**Texto sugerido**

«El servidor MCP ya no es un diseño: está implementado y las 19 pruebas pasan en un contenedor Docker. Tiene dos zonas. En la Zona A, la conexión a la base es de solo lectura y rechaza cualquier sentencia que no sea una consulta. En la Zona B, `reserve_stock` es transaccional, idempotente y exige un token firmado por el Supervisor.

Las pruebas cubren: que la Zona A no pueda escribir; que se rechacen identificadores con forma de DNI, correo o teléfono; que un reintento no descuente stock dos veces; que un token de otro expediente no sirva; que el servidor bloquee a un hogar no elegible aun con token válido; y que el stock no quede negativo con diez hilos compitiendo por tres unidades. Además, cada llamada deja un registro firmado que guarda solo un resumen de los argumentos, sin datos personales.

Una limitación que declaramos: la prueba de concurrencia usa hilos en un solo proceso sobre SQLite. No demuestra el comportamiento multiproceso, y eso queda como trabajo futuro.»

### Bloque 5 — Qué ya medimos y cómo leerlo (Paolo, ~2 min)

**Pantalla:** tabla de 5.2.1 (aciertos por tipo de caso) y matriz de confusión.

**Texto sugerido**

«Ejecutamos una prueba de punta a punta sobre los 1,000 expedientes sintéticos, sin modelo de lenguaje, por la ruta determinista. De 1,000 casos, 984 coinciden con la decisión de referencia. Los 16 que no coinciden son todos duplicados con el DNI y el apellido erróneos, que ninguna clave hash puede detectar. Eso ya nos da un resultado de caracterización: sabemos qué tipo de duplicado escapa a un cotejo exacto.

Es importante decir qué no es este resultado. No es la exactitud del prototipo: no hay modelo, la decisión de referencia sale del mismo baremo que usamos, y la tolerancia de inconsistencia que fijamos es una propuesta. El 98.4 % coincide numéricamente con una meta antigua del informe, pero es una casualidad y no lo presentamos como cumplimiento de ninguna meta.

Hay un detalle que aún verificamos: de los 17 duplicados de ese tipo, uno sí se detectó. Nuestra hipótesis es que el generador de errores a veces no altera el apellido; lo confirmaremos antes de citar el techo de detección.»

### Bloque 6 — Planificación del prototipo (Piero y Paolo, ~2 min)

**Pantalla:** tabla de fases F0 a F7 y lista de decisiones abiertas.

**Texto sugerido**

«El plan tiene ocho fases. Las que no dependen del hardware (especificación, cliente MCP, nodos del grafo con un modelo simulado, auditoría de PII y línea base) concentran la mayor parte del trabajo y pueden avanzar ya. La evaluación de hardware, F0, es la única dependencia externa: de ella salen la integración del modelo local y la corrida final.

Hemos registrado nueve decisiones. Algunas ya tienen una propuesta que probamos, como la mezcla de duplicados y la tolerancia de inconsistencia; otras siguen abiertas, como el modelo de lenguaje y la regla de la línea base. Cada fase tiene responsable propuesto y criterio de salida. La ruta crítica pasa por la orquestación, y por eso otro integrante revisará esa especificación de cerca.

El siguiente paso es el cliente MCP por stdio, para que cada consulta viaje por el protocolo real y no por llamadas directas.»

### Bloque 7 — Trabajo futuro, riesgos y consultas (Joe, ~1.5 min)

**Pantalla:** tabla de trabajo futuro (TF1 a TF10, resumida) y tres consultas.

**Texto sugerido**

«Lo que posponemos está definido: evaluación inferencial, línea base humana, datos reales con la Ley 29733, coincidencia difusa para los duplicados que hoy no detectamos, k-anonimato, pruebas de carga y usabilidad. Los principales riesgos son el hardware para el modelo local y la fiabilidad de un modelo pequeño al llamar herramientas; en ambos casos, medimos y reportamos en lugar de ocultar.

Tenemos tres consultas para el docente: si acepta el nuevo alcance y el título; si el modelo debe ser local o se admite una API que solo reciba identificadores anónimos; y si hace falta una prueba de usabilidad con personas.»

---

## 3. Ejecución y revisión del ambiente (demostración, ~6 min)

### 3.1 Antes de exponer (lista de comprobación)

- [ ] Docker Desktop está abierto y en ejecución; `docker version` responde.
- [ ] El repositorio está actualizado y contiene `run_smoke.py`, `demo_bitacora.py`, `Dockerfile`, `docker-compose.yml` y `.env`.
- [ ] El `.env` tiene las tres claves y **todos los integrantes usan las mismas** (si no, los hashes difieren).
- [ ] Se hizo un ensayo completo con el mismo orden de comandos.
- [ ] La carpeta `evidencia/` con las salidas guardadas está lista como plan B (sección 3.5).
- [ ] La terminal tiene letra grande y fondo claro u oscuro legible; no hay comandos viejos con claves en el historial a la vista.
- [ ] No quedó ningún `mcp_server.py` esperando entrada en otra terminal.
- [ ] La carpeta `-p` residual está eliminada.
- [ ] Hay una segunda persona con el repositorio abierto, por si hay que cambiar de equipo.

### 3.2 Orden de la demostración

Los comandos son para `cmd` de Windows, en una sola línea cada uno. Los marcados con **(no probado)** no se ejecutaron en el entorno del equipo.

| # | Qué hacer | Comando o archivo | Qué decir | Tiempo |
| :-- | :--- | :--- | :--- | :--- |
| 1 | Mostrar el repositorio | `tree /f` y abrir `Dockerfile` y `docker-compose.yml` | «El ambiente es reproducible: una imagen de Python 3.11 y un volumen para los datos» | 40 s |
| 2 | Generar el dataset | `docker compose run --rm app python generate_dataset.py --n 1000 --n-dup 100 --seed 42 --out /data --dup-mix 0.4 0.3 0.1 0.2` | «1,000 expedientes sintéticos; 100 duplicados de cuatro tipos; techo teórico de detección de 0.83» | 40 s |
| 3 | Pruebas del servidor | `docker compose run --rm app pytest -q test_mcp_zones.py` | «Diecinueve pruebas de zonas, PII, idempotencia y concurrencia» | 30 s |
| 4 | Prueba de punta a punta | `docker compose run --rm app python run_smoke.py --data /data` | «Los 1,000 expedientes recorren las herramientas MCP sin modelo» | 40 s |
| 5 | Ver los errores | `docker compose run --rm app python -c "import pandas as pd; d=pd.read_csv('smoke_results.csv'); print(d[~d.ok][['exp_id','tipo_duplicado','decision','gt_decision']].to_string())"` | «Los 16 fallos son duplicados con DNI y apellido erróneos» | 30 s |
| 6 | Bitácora y defensas | `docker compose run --rm app python demo_bitacora.py --data /data` | «Zona A, token, idempotencia, rechazo de PII y bitácora firmada» | 90 s |
| 7 | Contenido de la base | `docker compose run --rm app python -c "import sqlite3;c=sqlite3.connect('/data/welfare.db');print([(t,c.execute(f'select count(*) from {t}').fetchone()[0]) for t in ('beneficiarios_anon','padron_historico','almacen_inventario','reservas_log')])"` | «La base original no se toca: `reservas_log` sigue en cero» | 20 s |

**Notas de verificación.** Los comandos 5 y 7 y el script del paso 6 se probaron en un entorno Linux con el mismo código y dataset; en Windows con comillas dobles externas puede requerir ajustar las comillas internas **(no probado en Windows)**. Si falla, usar `evidencia/` (sección 3.5).

### 3.3 Salidas esperadas (criterio para continuar o parar)

| Paso | Salida que debe aparecer | Si no aparece |
| :--- | :--- | :--- |
| 2 | Decisiones: 447 aprobados, 403 no elegibles, 100 duplicados, 50 inconsistentes; tipos de duplicado 40, 33, 10 y 17; `Techo teórico... 0.83` | Revisar `.env` y que se pasó `--dup-mix 0.4 0.3 0.1 0.2` |
| 3 | `19 passed` (unos 6 s) | Revisar que `test_mcp_zones.py` esté completo; ver el primer error |
| 4 | `Coinciden con el ground truth: 984/1000 (98.4%)` y la matriz con 16 duplicados aprobados | Revisar claves, semilla y que el dataset esté recién generado |
| 5 | 16 filas, todas `ambos_typo`, `APROBADO` frente a `RECHAZADO_DUPLICADO` | Mismo diagnóstico que el paso 4 |
| 6 | `CONFIRMED` y luego `idempotente: true`; `TOKEN_INVALIDO`; error de formato ante `12345678`; stock de 1500 a 1499 una sola vez; última línea `¿Aparece el hash_id o el exp_id en claro...? NO` | Si dice `SÍ`, **detener la demo y revisar la bitácora** |
| 7 | `[('beneficiarios_anon', 1000), ('padron_historico', 1700), ('almacen_inventario', 5), ('reservas_log', 0)]` | El dataset fue generado con otros parámetros |

Los identificadores y las firmas de la bitácora cambian con las claves; no memorizar valores concretos, solo la estructura.

### 3.4 Qué archivos y evidencias exponer

| Evidencia | Archivo o comando | Qué demuestra | Cuidado |
| :--- | :--- | :--- | :--- |
| Estructura reproducible | `Dockerfile`, `docker-compose.yml` | Ambiente idéntico para todos | Mostrar `.env.example`, **nunca** `.env` |
| Dataset y su trazabilidad | `data/dataset_manifest.json` | Parámetros, conteos, hashes SHA-256 y techo de sensibilidad | Es la forma de comparar entre integrantes |
| Separación perimetral | `expedientes_anon.jsonl` junto a `expedientes_raw.csv` (una línea de cada uno) | Al grafo solo entra el archivo anónimo | Aclarar que la PII de `raw` es **sintética** |
| Decisión de referencia | `data/ground_truth.csv` (primeras filas) | Qué se considera correcto en cada caso | Recordar la circularidad |
| Pruebas | Salida de `pytest` | 19 propiedades verificadas | Mostrar los nombres con `pytest -v` si hay tiempo |
| Prueba de punta a punta | Salida de `run_smoke.py` y `smoke_results.csv` | Flujo completo y modos de falla | No presentarlo como exactitud del prototipo |
| Bitácora firmada | Salida de `demo_bitacora.py` | Trazabilidad sin PII, zonas y doble confirmación | Los valores cambian en cada corrida |
| Base de datos | Conteos del paso 7 | Estructura y que la base original no se modifica | Opcional |
| Plan y decisiones | `plan_prototipo_gesiti.md` (secciones 3 y 6) | Fases, responsables y decisiones | Marcar como propuesta |

### 3.5 Plan B: evidencia guardada y qué hacer si algo falla

**Antes de exponer**, guardar las salidas para poder mostrarlas si falla el ambiente. El indicador `-T` evita el error de terminal interactiva al redirigir; si diera error, quitarlo **(no probado)**.

```bat
mkdir evidencia
docker compose run --rm -T app pytest -q test_mcp_zones.py > evidencia\pytest.txt 2>&1
docker compose run --rm -T app python run_smoke.py --data /data > evidencia\smoke.txt 2>&1
docker compose run --rm -T app python demo_bitacora.py --data /data > evidencia\bitacora.txt 2>&1
copy data\dataset_manifest.json evidencia\
```

Además, tomar capturas de pantalla de la terminal con cada salida esperada.

| Si pasa esto | Qué hacer |
| :--- | :--- |
| Docker no arranca | Mostrar `evidencia\` y las capturas; explicar que el ambiente se reproduce con los mismos comandos |
| Un comando tarda demasiado | Pasar al siguiente; recordar que `pytest` y `run_smoke.py` tardan unos 6 s cada uno |
| La salida no coincide con la esperada | No improvisar una explicación; decir que se verifica después y mostrar la evidencia guardada |
| Aparece una clave o dato sensible en pantalla | Cerrar la terminal y continuar con capturas; regenerar las claves de desarrollo después |

### 3.6 Qué no mostrar

- El archivo `.env` y cualquier valor de las claves. **No ejecutar `docker compose config`**: según la versión, puede imprimir los valores del `.env`.
- Rutas personales del equipo en el encabezado de la terminal, si se pueden ocultar.
- La salida de `run_smoke.py` como «resultado de exactitud» sin la aclaración del bloque 5.

---

## 4. Preguntas probables y respuestas

| Pregunta | Respuesta breve |
| :--- | :--- |
| ¿Por qué cambiaron el alcance? | Porque las cifras eran metas sin medición, la comparación inferencial exige una línea base humana que no tenemos y el prototipo aún no estaba completo. Preferimos un alcance defendible; lo posterior está planificado |
| ¿Ya probaron el prototipo con el modelo de lenguaje? | No. Está implementado y verificado el servidor MCP y la ruta determinista; el modelo se integra en F4, que depende de evaluar el hardware |
| ¿Por qué usar un LLM si la decisión es determinista? | Porque su aporte es elegir y parametrizar herramientas, redactar la justificación y señalar inconsistencias; el guardarraíl evita que decida solo. Medimos cuánto discrepa (indicador V7) |
| ¿Por qué coincide el 98.4 % con la meta? | Es casualidad: viene de la ruta determinista sin modelo, y lo aclaramos en el informe |
| ¿Los datos son reales? | No, son sintéticos y reproducibles. Los datos reales exigen convenio y cumplir la Ley N.° 29733; es trabajo futuro |
| ¿Cómo garantizan que no se filtra PII al modelo? | Solo entran identificadores anónimos con HMAC y el servidor rechaza formatos de DNI, correo o teléfono. Falta la auditoría de *prompts* con canarios (F5), y declaramos que los cuasi-identificadores siguen siendo un riesgo |
| ¿Cuándo habrá resultados completos? | Tras las fases F4 a F7; el cronograma real depende de la evaluación de hardware y de la fecha límite |
| ¿Qué pasa con los duplicados que no detectan? | Es una limitación conocida; está planificada una herramienta de coincidencia difusa como trabajo futuro |

---

## 5. Material de apoyo para las diapositivas

| Diapositiva | Contenido | Fuente |
| :--- | :--- | :--- |
| 1 | Antes y ahora (tabla de la sección 1) | Este guion |
| 2 | Por qué se redefinió el alcance, y qué queda dentro y fuera | Informe 1.11 y Anexo A |
| 3 | Arquitectura y guardarraíl | Informe 4.3 y 4.5.1 |
| 4 | Servidor MCP: zonas y pruebas | Informe 5.2 |
| 5 | Prueba de punta a punta (984/1000) y su lectura | Informe 5.2.1 |
| 6 | Plan de fases F0 a F7 y decisiones | `plan_prototipo_gesiti.md` |
| 7 | Trabajo futuro y consultas | Informe sección 8 |
| 8 | Demostración del ambiente | Sección 3 de este guion |
