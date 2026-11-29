# BLOQUEOS

> Un agente escribe aquí cuando falla dos veces seguidas o necesita una decisión humana, y se detiene. Una persona lo resuelve y marca el estado.

| # | Fecha | Fase y tarea | Qué se intentó | Qué falló (salida del error) | Qué se necesita | Quién lo resuelve | Estado |
| :-- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-11-29 | I1-3 | Comprobar Docker y ejecutar `codigo/build_perfiles.py` localmente con el lanzador de Python y luego con la ruta directa a Python 3.13. | Docker Desktop no exponía `dockerDesktopLinuxEngine`. Primer intento local: `py` no se reconoce. Segundo intento local: falta el módulo `encodings`. | Motor Docker disponible en la nueva comprobación. Ejecución con Python 3.11 verificada en [I1-3.txt](04_Evidencia/I1/I1-3.txt). | Equipo / agente | resuelto |

**Estados:** abierto · en curso · resuelto.
