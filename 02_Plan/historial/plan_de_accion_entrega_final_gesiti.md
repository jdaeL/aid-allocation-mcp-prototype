# PLAN DE ACCIÓN — ENTREGA FINAL DEL PROYECTO GESITI

**Versión:** v1 (23 de noviembre de 2026)
**Horizonte:** unas **2 semanas como mínimo**, con entrega tentativa el **lunes 7 de diciembre** (puede extenderse; ver sección 8)
**Documentos base:** `informe_gesiti_v4_1.md`, `memoria_de_estado_gesiti_v3.md`, `plan_prototipo_gesiti.md`, `guion_exposicion_avance_gesiti.md`
**Convención:** *(propuesta)* = recomendación mía a validar por el equipo. *(verificar)* = dato que debe comprobarse en la fuente oficial.

---

## 0. Decisiones registradas

| # | Tema | Decisión del equipo |
| :-- | :--- | :--- |
| 1 | Datos | Se avanza con la **vía C** (hogares reales de la ENAHO con identidad sintética). La **vía A** (datos reales de una entidad) es la ideal y se persigue en paralelo con fecha de corte |
| 2 | Cuatro referencias a borrar | **Diferido** por ahora |
| 3 | Pendientes del documento | Se atienden solo los que bloquean la entrega; las referencias y las fuentes de 1.3 quedan diferidas (sección 7) |
| 4 | Herramientas | 3 cuentas de Claude Pro (tres integrantes), 1 de Antigravity (Paolo), y la cuenta de quien coordina |
| 5 | Reparto | Santiago participa también en los **resultados** |
| 6 | Plazo | Unas 2 semanas como mínimo, tentativamente hasta el 7 de diciembre |
| 7 | Lo que pidió el docente | Lo que ya existe sirve como **línea base**; el prototipo debe demostrar **expedientes de verdad y datos reales**, además de los simulados, con **transparencia** |

**Cómo leer la decisión 7.** Los datos sintéticos se conservan como línea base y se reportan siempre **separados** de los datos reales. Esa separación es el principio de transparencia que se aplicará en todo el informe (sección 2.4).

---

## 1. Qué significa «hecho» para la entrega final

**Mínimo defendible (debe cumplirse)**

1. Servidor MCP verificado (ya está) y **cliente MCP por stdio** funcionando con la misma prueba de humo.
2. **Grafo multiagente** de punta a punta que procese los lotes, con el guardarraíl determinista. El modelo real si hay hardware; si no, el modelo simulado, documentado como limitación.
3. **Auditoría de PII** sobre los *prompts*, con la prueba de control.
4. **Línea base** de reglas y `results.csv` para cada fuente de datos.
5. **Dataset de la vía C** (hogares reales de la ENAHO) y corrida del prototipo sobre él, además del sintético.
6. **Informe v5** con las tablas de resultados completas (sin celdas `[POR EJECUTAR]`), secciones 6, 7 y 9 redactadas y la matriz actualizada.
7. **Diapositivas** y ensayo de la demostración.

**Deseable (si hay holgura)**

- Vía A: una muestra real anonimizada de una entidad, procesada y reportada.
- Limpieza de referencias (sección 7).

**Fuera de la entrega** (trabajo futuro): evaluación inferencial completa, línea base humana, pruebas de carga, coincidencia difusa.

---

## 2. Estrategia de datos

### 2.1 Tres fuentes, tres etiquetas

| Fuente | Qué es real | Qué es sintético | Ground truth | Rol |
| :--- | :--- | :--- | :--- | :--- |
| **S** (sintético puro) | Nada | Todo | Sí, por construcción | Línea base y pruebas reproducibles |
| **C** (ENAHO) | Perfil socioeconómico de **hogares peruanos reales** (ingresos, tamaño, zona, discapacidad, participación en programas) | Identidad (DNI, nombres), duplicados e inconsistencias inyectados | Parcial: el baremo y las inyecciones | Realismo de la distribución |
| **A** (entidad) | **Expedientes y padrón reales**, anonimizados en origen | Nada | **No existe**: solo revisión humana de lo que el sistema marque | La evidencia con «expedientes de verdad» |

**Aclaración honesta para el docente:** la vía C usa hogares reales, pero **no son expedientes reales**: no traen historial de subsidios ni duplicados. Por eso la vía A sigue siendo prioritaria, aunque sea incierta.

### 2.2 Vía C: de la ENAHO a expedientes (propuesta técnica)

El portal de microdatos del INEI es de acceso público (`proyectos.inei.gob.pe/microdatos`) y existen paquetes que automatizan la descarga: uno en R (`enaho`) y otro en Python (`inei-microdatos`). El segundo no lo he probado; **comprobar que funciona antes de depender de él**, o descargar a mano.

| Paso | Qué se hace | Salida |
| :--- | :--- | :--- |
| C1 | Elegir el año de la ENAHO más reciente disponible *(verificar)* y descargar los módulos necesarios: hogar, miembros, discapacidad, ingresos (sumaria) y programas sociales *(verificar numeración y variables en el diccionario)* | Bases crudas, **fuera del repositorio** |
| C2 | Construir una tabla por hogar: ingreso mensual, integrantes, indicador de discapacidad, departamento o zona, participación en programas y factor de expansión | `perfiles_enaho.csv` |
| C3 | Filtrar o marcar los hogares de la región Arequipa y decidir el tamaño del lote (idealmente 1,000; *verificar* si la muestra regional alcanza, si no usar el nivel nacional y marcarlo) | Lote de hogares |
| C4 | Extender `generate_dataset.py` con una opción `--source enaho` que **sustituya el muestreo sintético por estos perfiles** y conserve la inyección de duplicados, límites e inconsistencias | `expedientes_*`, `welfare.db`, `ground_truth.csv` |
| C5 | Documentar la procedencia: año, módulos, variables, filtros, cita IEEE y términos de uso del INEI *(verificar)* | Manifiesto y sección 3.4 |

**Salvedades que van al informe:** el baremo sigue siendo sintético (la elegibilidad real depende de la normativa del programa), y las inyecciones de duplicados siguen siendo nuestras.

### 2.3 Vía A: cómo conseguirla (priorización)

**Realidad temporal.** La solicitud formal de acceso a la información pública tiene un plazo de respuesta de 10 días hábiles, con una prórroga excepcional *(verificado en gob.pe y en el TUO de la Ley 27806)*. Presentada hoy, la respuesta llegaría, en el mejor caso, el mismo día de la entrega, y además las entidades suelen entregar información agregada y no registros individuales. Por tanto, **dentro de las 2 semanas solo es viable por vía institucional o de cooperación directa**; la solicitud formal sirve de respaldo y de evidencia documentada del intento.

**Canales, en orden de probabilidad** *(propuesta)*

| Prioridad | Canal | Acción | Responsable |
| :--- | :--- | :--- | :--- |
| 1 | El propio docente y la EPIS | Pedirle un contacto o una carta de presentación (la observación vino de él) | Joe |
| 2 | Unidad de programas sociales de una municipalidad (padrón, empadronamiento) | Visita o correo con la carta y el paquete | Joe, Gabriel |
| 3 | Un programa social local (por ejemplo, vaso de leche o comedores) | Mismo paquete, pidiendo solo campos mínimos | Joe |
| 4 | Solicitud formal de acceso a la información | Enviarla hoy a 1 o 2 entidades, pidiendo información **anonimizada o estadística** | Joe |
| 5 | Otras fuentes públicas de datos abiertos de programas sociales *(verificar qué hay, y que no incluyan datos personales identificables)* | Búsqueda de 2 horas | Santiago |

**Paquete de solicitud (mínimo)**

- Carta de presentación del proyecto, del curso y del docente.
- Finalidad académica, minimización de datos y compromiso de confidencialidad.
- **Anonimización en origen:** la entidad ejecuta nuestra herramienta (hash con secreto propio) y nos entrega solo `hash_id`, `hash_alt`, ingreso estimado, integrantes, indicador de discapacidad, zona, fecha y estado de subsidios previos. **Nunca recibimos DNI, nombres, teléfonos ni correos.**
- Muestra pequeña (300 a 1,000 registros); alcanza para una demostración.
- Si es posible, que su personal revise los casos que marque el sistema (duplicados e inconsistencias) y nos dé la etiqueta.

**Regla de corte (propuesta):** **martes 1 de diciembre** es la fecha de decisión.

| Situación el 1 de diciembre | Qué se hace |
| :--- | :--- |
| Hay compromiso escrito y datos en camino | Se prepara la corrida adicional; la herramienta de ingesta ya debe estar lista |
| Hay interés, pero sin fecha | Se declara como trabajo en curso; se reporta solo C y S |
| No hay respuesta | Se cierra; se documentan los intentos (cartas, fechas, canales) en el informe |

### 2.4 Reglas de manejo de datos reales

1. **Ningún dato real se pega en una conversación con Claude ni con Antigravity,** aunque esté anonimizado. La arquitectura defiende un modelo local.
2. Solo una persona actúa como **custodio** (propuesta: Gabriel); los datos viven en su equipo, fuera del repositorio y del `.gitignore`.
3. Hash **en origen**, con un secreto que no conocemos.
4. Solo se publican resultados agregados, nunca registros.
5. Marco normativo: el nuevo Reglamento de la Ley 29733 (D.S. 016-2024-JUS) está vigente desde fines de marzo de 2025. Conviene consultar a la UNSA o al docente si se requiere una constancia ética. *(No es asesoría legal.)*
6. Si llegan datos reales, se destruyen tras la corrida, y esto se declara en la sección 9.2.

**Qué se reporta con datos reales (sin ground truth).** Solo lo observable: cuántos expedientes marca el sistema, y, si la entidad los revisa, la **precisión sobre lo marcado** (cuántos de los marcados resultaron correctos). No se puede calcular *recall* ni exactitud global; el informe lo dirá expresamente.

### 2.5 Tabla de transparencia (va en el informe, sección 3.4)

| Fuente | n | Origen | Qué es real | Qué es sintético | Qué métricas admite |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S | 1,000 | `generate_dataset.py` | Nada | Todo | C1 a C4, V1 a V9 |
| C | [por definir] | ENAHO, año [por definir] | Perfil del hogar | Identidad e inyecciones | C1 a C4 con las salvedades de 2.2 |
| A | [por definir] | [entidad] | Todo | Nada | Solo marcados y precisión revisada |

Todas las tablas de la sección 5 llevarán una **columna o bloque por fuente**, sin mezclar resultados.

---

## 3. Frentes de trabajo y responsables

El reparto toma los roles de la memoria de estado. Es una propuesta; ajústenlo en la reunión de arranque.

### Frente 1 — Coordinación y datos reales (Joe)

| Tarea | Entregable | Plazo |
| :--- | :--- | :--- |
| Reunión de arranque (60 min) y registro de decisiones | Acta con D-1 a D-9 y esta tabla | Lun 23 – Mar 24 nov |
| Mensaje al docente (borrador en el apéndice A) | Respuesta sobre C + intento de A | Mar 24 nov |
| Paquete de solicitud y envío a los canales 1 a 4 | Cartas enviadas y registro de fechas | Vie 27 nov |
| Decisión sobre la vía A | Go o no-go documentado | Mar 1 dic |
| Secciones 1, 7 y 9 del informe | Texto completo | Jue 3 dic |
| Integración final, diapositivas y ensayo | Informe v5 y diapositivas | Dom 6 dic |

### Frente 2 — Datos de la vía C y resultados (Santiago)

| Tarea | Entregable | Plazo |
| :--- | :--- | :--- |
| Descarga de la ENAHO y diccionarios; pasos C1 a C3 | `perfiles_enaho.csv` con documentación | Vie 27 nov |
| Opción `--source enaho` en `generate_dataset.py` (con revisión de Gabriel) | Dataset C v1 y manifiesto | Mar 1 dic |
| Procedencia y términos de uso (C5) | Sección 3.4 con cita IEEE | Mié 2 dic |
| **Análisis de resultados:** tablas 5.1 y 5.4 con intervalos exactos, matrices de confusión y 5.6 descriptivo, trabajando con Paolo | Sección 5 por fuente | Vie 4 dic – Sáb 5 dic |
| Revisión cruzada de las secciones de Joe | Comentarios | Dom 6 dic |

### Frente 3 — Orquestación e integración del modelo (Piero)

| Tarea | Entregable | Plazo |
| :--- | :--- | :--- |
| F1: estado, nodos y prompts; tolerancias D-5 y precedencia D-6 | Especificación aprobada | Vie 27 nov |
| F3: grafo de LangGraph con modelo simulado y guardarraíl | Prueba e2e con la misma salida determinista (984 de 1,000 en S) | Mar 1 dic |
| F4: modelo real tras la interfaz (con el resultado de F0) | Mismo e2e con modelo real, o fallback documentado | Jue 3 dic |
| Actualizar 4.5.1, 4.6 y 4.9 del informe | Secciones al día | Vie 4 dic |

**Ruta crítica:** si Piero se atrasa, todo se retrasa. Gabriel revisa F1 y queda como suplente de F3.

### Frente 4 — Cliente MCP, PII e ingesta (Gabriel)

| Tarea | Entregable | Plazo |
| :--- | :--- | :--- |
| F2: cliente MCP por stdio con la misma prueba de humo | `mcp_client.py` y salida 984/1000 | Vie 27 nov |
| Herramienta de **ingesta y anonimización en origen** (`anonimizar_origen.py`): padrón con DNI y nombres → esquema del prototipo con hash; probada con el CSV sintético | Herramienta y README | Mar 1 dic |
| F5: registro de *prompts* y auditor de canarios, con prueba de control | `pii.json` | Jue 3 dic |
| Custodia de datos reales (si llegan) y confirmar el hallazgo de `typo_apellido` | Nota breve | Mar 1 dic |
| Secciones 4.4, 4.7 y 4.8 | Texto al día | Vie 4 dic |

### Frente 5 — Hardware, línea base y corridas (Paolo)

| Tarea | Entregable | Plazo |
| :--- | :--- | :--- |
| F0: datos de GPU y RAM; prueba de humo de 1 o 2 modelos (20 llamadas con herramienta) | Tabla de decisión de hardware y modelo | Vie 27 nov |
| F6: línea base de reglas (cotejo exacto) y `run_batch.py` que genere `results.csv` por fuente | Archivos y README | Mar 1 dic |
| F7: corridas sobre S y C (y A si llega), registrando versiones y semilla | `results_S.csv`, `results_C.csv` y manifiesto | Vie 4 dic |
| Sección 5.2 y 5.3 (propiedades y comportamiento operativo) | Cifras completas | Sáb 5 dic |

**Sobre las herramientas.** Código en el repositorio: Antigravity (Paolo) o Claude con acceso al repositorio. Redacción y revisión: Claude. Verifiquen en sus planes los límites de uso, que no puedo afirmar desde aquí.

---

## 4. Cronograma e hitos

| Hito | Fecha | Criterio de salida |
| :--- | :--- | :--- |
| **H0** Arranque | Lun 23 – Mar 24 nov | Acta firmada, ramas creadas, mensaje al docente enviado |
| **H1** Base técnica | Vie 27 nov | F0 decidido; cliente MCP por stdio con 984/1000; ENAHO descargada y perfiles listos; F1 aprobada; paquete A enviado |
| **H2** Integración y decisión A | Mar 1 dic | Grafo con modelo simulado; dataset C v1; ingesta lista; línea base y corredor listos; **go o no-go de A** |
| **H3** Congelamiento | Jue 3 dic | Código congelado; modelo real integrado (o fallback); auditoría de PII ejecutada |
| **H4** Corridas | Vie 4 dic | Resultados de S y C (y A si llegó) |
| **H5** Informe y diapositivas | Dom 6 dic | Informe v5 completo; diapositivas; ensayo hecho |
| **Entrega** | Lun 7 dic (tentativa) | Todo subido |

**Dependencias**
- F0 → F4.
- F2 → F3 → F4.
- Perfiles de C → dataset C → F7.
- F6 → F7 → tablas del informe.
- La vía A solo añade una corrida adicional si la herramienta de ingesta ya está lista.

**Reglas de contingencia**

| Si pasa esto | Entonces |
| :--- | :--- |
| No hay hardware para el modelo (F0) | Modelo pequeño en CPU solo para depurar; el informe reporta la ruta determinista y el modelo simulado; la integración real queda como limitación. Una API externa solo con identificadores anónimos y **con la aprobación del docente** |
| F4 se retrasa más allá del 3 de diciembre | Se entrega con el modelo simulado y se declara F4 como pendiente |
| La ENAHO no alcanza para 1,000 hogares de Arequipa | Usar el nivel nacional y marcarlo |
| No llegan datos de la vía A | Se reporta C y S, y los intentos documentados como evidencia |

---

## 5. Cambios al informe (v5)

| Sección | Cambio |
| :--- | :--- |
| Resumen y Abstract | Mencionar las tres fuentes y su separación; sin cifras hasta que existan |
| 1.9 y 1.11 | La parte de datos reales de TF3 pasa a estar **parcialmente dentro del alcance** (vía C y gestión de la vía A) |
| 3.4 | Tabla de transparencia (2.5), procedencia de la ENAHO y regla de manejo de datos reales |
| 3.8 | Procedimiento por fuente; ingesta con anonimización en origen |
| 4.6 y 4.9 | Estado actualizado de cliente, grafo, modelo, PII e ingesta |
| 5 | Bloque de resultados por fuente; para A, solo marcados y precisión revisada; actualizar los títulos |
| 6 | Discusión: qué cambia al pasar de sintético a hogares reales |
| 9.2 | Nuevo Reglamento de la Ley 29733 (D.S. 016-2024-JUS), manejo y destrucción de datos |
| Matriz y ficha | Añadir la dimensión «tipo de datos» |
| Anexo | Registro de intentos de la vía A (fechas, canales, respuestas) |

---

## 6. Protocolo de trabajo del equipo

- **Una sola versión del informe.** Cada persona edita su sección en un archivo aparte o en una rama; **Joe integra** y nadie edita `informe_gesiti_v5.md` en paralelo.
- **Contexto compartido.** Toda conversación nueva con una IA arranca adjuntando `memoria_de_estado_gesiti_v3.md` (que se actualiza al cerrar cada hito) y el archivo de la sección que se trabaja.
- **Reuniones:** arranque (60 min), seguimiento de 15 minutos los martes y viernes, y revisión final el 6 de diciembre.
- **Cada entrega** la revisa su pareja de revisión cruzada: Joe con Santiago, Gabriel con Piero, y Santiago con Paolo en resultados.
- **Cifras:** ninguna cifra entra al informe sin un archivo de salida que la respalde, y la salida se guarda en `evidencia/`.
- **Datos reales:** reglas de la sección 2.4.

---

## 7. Lo que se difiere (y qué riesgo trae)

| Pendiente | Estado | Riesgo de diferirlo |
| :--- | :--- | :--- |
| Borrar cuatro referencias y los fragmentos asociados en el marco teórico y la justificación | Diferido | El docente lo pidió; si no se hace puede volver a aparecer como observación. Al borrar hay que renumerar y corregir los rangos citados (por ejemplo [6]–[8]), y conviene un script para no dejar citas rotas |
| 19 referencias con «verificar» | Diferido | Credibilidad de la bibliografía |
| Cifras sin fuente de 1.3 y 2.2 (6 marcadores) | Diferido | Cifras sin respaldo en un artículo; **la opción más barata es eliminarlas** (unos 30 minutos) en vez de buscar la fuente |
| Búsqueda sistemática y PRISMA | Diferido | El estado del arte se mantiene como exploratorio |

**Sugerencia:** reservar **1 hora el 6 de diciembre** para las cifras de 1.3 y las cuatro referencias, si hay holgura.

---

## 8. Riesgos

| Riesgo | Efecto | Mitigación |
| :--- | :--- | :--- |
| El docente espera «expedientes reales» y la vía C no lo satisface del todo | Observación repetida | Aclarar en el mensaje (apéndice A) qué aporta C y qué no, y documentar los intentos de A |
| Alcance excesivo para 2 semanas | Entrega incompleta | Aplicar el mínimo de la sección 1; recortar lo deseable primero |
| Piero como cuello de botella | Retraso de F3 y F4 | Revisión de Gabriel y suplencia |
| Sin hardware para el modelo | Sin modelo real | Reglas de contingencia (sección 4) |
| Fuga de datos reales a una IA en la nube | Incumplimiento de privacidad y contradicción con el diseño | Regla 1 de la sección 2.4 |
| Términos de uso de la ENAHO | Restricciones de uso o cita | Verificar en C5 antes de publicar |
| Cuatro integrantes en paralelo sobre un mismo informe | Versiones divergentes | Sección 6 |

**Si la fecha se extiende:** la holgura se destina, en este orden, a (1) la vía A, (2) las referencias, (3) la búsqueda sistemática.

---

## Apéndice A — Mensaje al docente (borrador)

> Estimado Dr. Calienes: gracias por las observaciones. Sobre los expedientes reales, estamos haciendo lo siguiente: (1) mantenemos el conjunto sintético como línea base; (2) agregamos un conjunto construido con **hogares reales de la ENAHO del INEI** (perfiles socioeconómicos reales con identidad sintética), reportado por separado; y (3) estamos gestionando una **muestra real anonimizada en origen** con una entidad de programas sociales, que se incorporará solo si la obtenemos antes de la entrega. Los resultados de cada fuente se presentarán separados, con una tabla de transparencia. ¿Le parece adecuado este enfoque, y podría orientarnos sobre alguna entidad o contacto que pueda facilitarnos la muestra?

## Apéndice B — Solicitud a la entidad (esqueleto)

1. **Quiénes somos:** curso, universidad, docente y equipo.
2. **Qué se busca:** validar un prototipo de apoyo a la verificación de expedientes de programas sociales (finalidad académica).
3. **Qué se solicita:** una muestra de entre 300 y 1,000 registros **sin DNI, nombres, direcciones, teléfonos ni correos**, con los campos mínimos de la sección 2.3, procesada con una herramienta que les entregamos y que aplica un hash con un secreto de su propiedad.
4. **Garantías:** confidencialidad, custodia en un solo equipo, uso exclusivo académico, publicación solo de resultados agregados y destrucción de los datos tras la corrida.
5. **Opcional:** revisión por su personal de los casos que el sistema marque.
6. **Contacto y firma** del docente o de la EPIS, si es posible.

*(Antes de enviarla, consultar a la UNSA o al docente si requieren un formato o una constancia ética.)*
