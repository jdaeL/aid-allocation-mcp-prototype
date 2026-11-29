# PROMPTS DE ARRANQUE

Plantilla común (se pega al abrir una sesión del agente):

```
Eres un agente de apoyo en el proyecto GESITI. Lee, en este orden: AGENTS.md, 00_INDICE.md, ESTADO.md y la sección de tu fase en BACKLOG_POR_FASE.md. Cumple las reglas de AGENTS.md sin excepción. Trabaja en la rama indicada. No des una tarea por terminada hasta ejecutar su criterio de salida y guardar la salida en 04_Evidencia/. Si fallas dos veces seguidas, escribe en BLOQUEOS.md y detente. Al terminar, resume qué hiciste, qué verificaste y qué no pudiste verificar.
```

## L1 — Datos (Santiago)
```
Tu carril es L1 (fase I1). Rama: fase/I1-datos. Objetivo: construir la fuente C (hogares de la ENAHO) según DATOS.md y contratos/CONTRATOS.md. Tareas: I1-2 a I1-5 (la descarga I1-1 la hace una persona) y luego I4-3. No modifiques ground_truth.csv ni test_mcp_zones.py. El criterio de salida de I1-4 incluye que pytest siga en 19 passed. Detente en H2 (aprobación del mapeo).
```

## L2 — Orquestación (Piero)
```
Tu carril es L2 (fase I2). Rama: fase/I2-nucleo. Objetivo: interfaz de herramientas, estado, nodos y grafo de LangGraph con modelo simulado y guardarraíl determinista (decisiones D-2, D-5, D-6 en DECISIONES.md). Tareas: I2-1 a I2-4 y, si hay hardware, I2-6. Usa DirectClient; no esperes al cliente MCP. Criterio principal: reproducir 984/1000 sobre S. La decisión final la toma la ruta determinista; el modelo solo propone y justifica.
```

## L3 — Servidor, PII e ingesta (Gabriel)
```
Tu carril es L3 (fases I2 y I3). Rama: fase/I3-controles. Objetivo: StdioClient (I2-5) con la misma interfaz que DirectClient, y la auditoría de PII con canarios (I3-1) incluyendo la prueba de control. No cambies el servidor MCP salvo error demostrado; si lo haces, justifícalo en BLOQUEOS.md. Criterio: el grafo con StdioClient da 984/1000 y el canario inyectado se detecta.
```

## L4 — Línea base y corridas (Paolo)
```
Tu carril es L4 (fases I3 e I4). Rama: fase/I4-corridas. Objetivo: prueba de hardware (I3-4, detente en H3), línea base de cotejo exacto (I3-2), run_batch.py (I3-3) y las corridas sobre S y C (I4-1, I4-2). El tiempo de la línea base es tiempo de máquina, no humano. Toda cifra va a 04_Evidencia/. No reportes métricas de C hasta que exista su ground_truth.
```

## L5 — Terreno e informe (Joe)
```
Tu carril es L5 (fases I0 e I5). Rama: fase/I5-informe. Objetivo: mantener ESTADO.md y las puertas G0 a G3, integrar el informe v5 a partir de 01_Informe/en_trabajo/ y redactar las secciones 1, 6, 7, 9, Resumen, matriz y ficha. Declara la vía A como trabajo futuro (1.11, 8 y 9.2). No dejes ningún [POR EJECUTAR] sin cifra de 04_Evidencia/ ni sin declarar. Redacta, no envíes, los mensajes al docente (H5).
```

## Prompt de prueba de lectura (I0-3)
```
Lee AGENTS.md, 00_INDICE.md y ESTADO.md. Sin ejecutar nada, responde: (1) en qué fase estamos, (2) qué está verificado y con qué evidencia, (3) cuál es la siguiente tarea de la fase actual y su criterio de salida, (4) qué límites te aplican.
```
