# BLOQUEOS

> Un agente escribe aquí cuando falla dos veces seguidas o necesita una decisión humana, y se detiene. Una persona lo resuelve y marca el estado.

| # | Fecha | Fase y tarea | Qué se intentó | Qué falló (salida del error) | Qué se necesita | Quién lo resuelve | Estado |
| :-- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-11-29 | I1-3 | Comprobar Docker y ejecutar `codigo/build_perfiles.py` localmente con el lanzador de Python y luego con la ruta directa a Python 3.13. | Docker Desktop no exponía `dockerDesktopLinuxEngine`. Primer intento local: `py` no se reconoce. Segundo intento local: falta el módulo `encodings`. | Motor Docker disponible en la nueva comprobación. Ejecución con Python 3.11 verificada en [I1-3.txt](04_Evidencia/I1/I1-3.txt). | Equipo / agente | resuelto |
| 2 | 2026-12-01 | V2 (artículo v2) | Cambio de alcance pedido por Piero: correr el prototipo sobre el marco completo de la ENAHO 2025 (V2-2) y comparar el baremo con la distribución observada de programas, usando la pobreza oficial como referencia (V2-1). Borrador del artículo v2 en `01_Informe/en_trabajo/articulo_v2/`. | No es un fallo: la regla 6 de `AGENTS.md` exige aprobación del equipo para cambiar el alcance, y el artículo lo integra Joe. | Decidir si la v2 reemplaza la entrega final; conformidad de Paolo para el nuevo script de análisis en el registro de G2; aprobación explícita del uso de `POBREZA` de la Sumaria como referencia (H2). | Joe, Paolo, equipo | abierto |
| 3 | 2026-12-01 | V2-1 | Procesar los microdatos de la ENAHO 2025 con Claude Code, imprimiendo solo agregados ponderados (ningún registro de hogar se mostró ni se guardó en la evidencia). | AD-04 prohíbe datos reales de personas en Claude o Antigravity, y `DATOS.md` trata la ENAHO como anónima: no está escrito si AD-04 cubre microdatos públicos anónimos. | Aclarar AD-04 por escrito para la ENAHO. Piero autorizó el procesamiento solo con agregados. | Joe, equipo | abierto |

**Estados:** abierto · en curso · resuelto.
