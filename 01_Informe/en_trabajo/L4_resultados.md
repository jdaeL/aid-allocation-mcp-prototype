# L4 · Línea base y resultados (5.1, 5.3 y 5.4)

[BORRADOR] Aporte para integración en el informe v5.

La línea base busca coincidencias exactas de `hash_id` en subsidios activos dentro de la ventana del lote y calcula el puntaje con el perfil declarado. Los tiempos corresponden a la ejecución en máquina. En el experimento, las dos rutas se ejecutaron sobre los mismos expedientes de cada lote con una fecha de referencia común. El prototipo usó Docker, Python 3.11.18, MCP 2.3.0, LangGraph 1.2.24, modelo simulado y auditoría local. [Línea base](../../04_Evidencia/I3/I3-2.txt) · [Corrida S](../../04_Evidencia/I4/I4-1.txt) · [Corrida C](../../04_Evidencia/I4/I4-2.txt)

| Fuente | Exactitud de la línea base | Exactitud del prototipo | Duplicados detectados (base / prototipo) |
| :--- | :--- | :--- | :--- |
| S | 900/1.000 | 984/1.000 | 50/100 · 84/100 |
| C | 900/1.000 | 986/1.000 | 50/100 · 86/100 |

El prototipo señaló las 50 inconsistencias de cada lote. La línea base señaló 0 de 50 por lote, de acuerdo con su diseño, que prescinde de contrastar el perfil declarado con el registrado. Las tablas de integración incluyen numeradores, denominadores, intervalos exactos de Clopper–Pearson y matrices completas. En el análisis se conserva la separación de fuentes y se describen los resultados sin contrastes de hipótesis. [Tablas y matrices de S](../../04_Evidencia/I4/tablas_S.md) · [Tablas y matrices de C](../../04_Evidencia/I4/tablas_C.md)

[POR EJECUTAR] Consolidar en la tabla 5.3 los estadísticos de latencia verificables y su evidencia. Los tokens de un modelo real quedan fuera de la configuración evaluada.
