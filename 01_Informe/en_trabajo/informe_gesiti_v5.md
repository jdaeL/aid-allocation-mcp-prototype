> [BORRADOR] Informe v5 en integración. Las secciones de datos, resultados, cierre, hardware F0 (L4), V5 en S y declaraciones de V8/V9 están integradas. Siguen pendientes el respaldo/retiro de cifras de 1.3, el conteo PRISMA y referencias `[verificar]` (secciones 2 y 10), y la confirmación de declaraciones por parte de Joe, Santiago, Piero y Gabriel.

# UNIVERSIDAD NACIONAL DE SAN AGUSTÍN DE AREQUIPA

## FACULTAD DE INGENIERÍA DE PRODUCCIÓN Y SERVICIOS

### ESCUELA PROFESIONAL DE INGENIERÍA DE SISTEMAS

**ARQUITECTURA MULTIAGENTE BASADA EN MODEL CONTEXT PROTOCOL PARA LA FOCALIZACIÓN Y ASIGNACIÓN DE RECURSOS EN PROGRAMAS DE ASISTENCIA SOCIAL: DISEÑO, IMPLEMENTACIÓN Y VALIDACIÓN FUNCIONAL DE UN PROTOTIPO**

### Autores y afiliación

1. **Flores Choquehuanca, Joe Daniel** — jfloreschoque@unsa.edu.pe — *Project Lead y Fundamentación Científica*
2. **Callocondo Garay, Santiago Jesús** — scallocondo@unsa.edu.pe — *Estado del Arte y Metodología*
3. **Mejia Ramos, Piero Douglas** — pmejia@unsa.edu.pe — *IA y Orquestación Multiagente*
4. **Llerena Morón, Gabriel David** — gllerenamo@unsa.edu.pe — *Protocolo MCP y Persistencia*
5. **Ramirez Melendres, Paolo Sebastián** — pramirezm@unsa.edu.pe — *Pruebas, Rendimiento y Resultados*

**Asignatura:** Gestión de Sistemas y Tecnologías de Información (X Semestre)

**Docente:** Dr. R. Fabrizio Calienes Rodriguez

**Producto:** Artículo científico de investigación aplicada con desarrollo y evaluación de prototipo tecnológico

## MAPA DE ESTADO DEL DOCUMENTO

| Parte | Estado | Qué falta | Responsable propuesto |
| --- | --- | --- | --- |
| Resumen / Abstract | Integrados con las corridas verificadas | Revisión editorial cruzada | Joe |
| 1. Introducción | Completa en el nuevo alcance | Respaldar o eliminar las cifras de 1.3 \[PENDIENTE-FUENTE] | Santiago, Joe |
| 2. Estado del arte | **Parcial** | Búsqueda sistemática (Scopus, IEEE Xplore, ACM), PRISMA y marcas «\[verificar]» | Santiago |
| 3. Metodología | Completa en diseño; entorno Docker, prueba de humo y evaluación F0 de hardware (L4) añadidos | Ratificar mezcla de duplicados (D-3); F0 de otros equipos opcional | Santiago, Paolo |
| 4. Propuesta y prototipo | Completa en diseño e implementación con `MockLLM` y `StdioClient` (19/19 servidor, 36/36 regresión) | Cierre formal de F1 (G1) y revisión cruzada | Piero, Gabriel |
| 5. Resultados y validación funcional | Corridas S y C integradas; V5 verificada sobre S (reproducción G2), F0 hardware documentado y V8/V9 declaradas según F1 | Retención de `audit_log.jsonl` en C (en I4-2 se usó directorio temporal; ENAHO fuera del repo) | Paolo |
| 6. Discusión | Redactada con resultados y fuentes | Revisión cruzada | Joe, Santiago |
| 7. Conclusiones | Redactadas por objetivo | Revisión cruzada | Joe |
| 8. Trabajo futuro | Completa (núcleo) | Priorizar con el docente | Equipo |
| 9. Declaraciones | Datos, ética y uso de IA redactados | Confirmada por Paolo (L4); pendiente confirmación de Joe, Santiago, Piero y Gabriel | Joe, Equipo |
| 10. Referencias | Parcial | Marcas «\[verificar]» | Santiago |
| Matriz y ficha | Resultados, evidencia y Ficha actualizados tras revisión L4 (Paolo) | Revisión cruzada del resto del equipo | Joe, Paolo |
| Diapositivas (MODO 3) | Pendiente | Generar sobre esta versión | Todos |

## ÍNDICE

[RESUMEN 5](#resumen)

[ABSTRACT 5](#abstract)

[1\. INTRODUCCIÓN 6](#1-introducción)

[1.1 Contexto del problema 6](#11-contexto-del-problema)

[1.2 Problema de investigación 6](#12-problema-de-investigación)

[1.3 Evidencia del problema 6](#13-evidencia-del-problema)

[1.4 Estado actual del conocimiento 6](#14-estado-actual-del-conocimiento)

[1.5 Brecha de investigación 6](#15-brecha-de-investigación)

[1.6 Justificación 7](#16-justificación)

[1.7 Objetivo general 7](#17-objetivo-general)

[1.8 Objetivos específicos 7](#18-objetivos-específicos)

[1.9 Preguntas de investigación e hipótesis 7](#19-preguntas-de-investigación-e-hipótesis)

[1.10 Contribución del estudio 8](#110-contribución-del-estudio)

[1.11 Alcance, delimitación y limitaciones 8](#111-alcance-delimitación-y-limitaciones)

[2\. ESTADO DEL ARTE / TRABAJOS RELACIONADOS 9](#2-estado-del-arte--trabajos-relacionados)

[2.1 Estrategia de búsqueda 9](#21-estrategia-de-búsqueda)

[2.2 Investigaciones relacionadas (ejes temáticos) 9](#22-investigaciones-relacionadas-ejes-temáticos)

[2.2.1 Orquestación multiagente y gobernanza 9](#221-orquestación-multiagente-y-gobernanza)

[2.2.2 Model Context Protocol: seguridad y evaluación 9](#222-model-context-protocol-seguridad-y-evaluación)

[2.2.3 Focalización y asignación en protección social 10](#223-focalización-y-asignación-en-protección-social)

[2.2.4 Detección de duplicados y resolución de entidades 10](#224-detección-de-duplicados-y-resolución-de-entidades)

[2.2.5 Privacidad en agentes con herramientas 10](#225-privacidad-en-agentes-con-herramientas)

[2.3 Comparación crítica de enfoques existentes 11](#23-comparación-crítica-de-enfoques-existentes)

[2.4 Brecha identificada 12](#24-brecha-identificada)

[3\. METODOLOGÍA 13](#3-metodología)

[3.1 Enfoque y tipo de investigación 13](#31-enfoque-y-tipo-de-investigación)

[3.2 Diseño de investigación 13](#32-diseño-de-investigación)

[3.3 Contexto de estudio 13](#33-contexto-de-estudio)

[3.4 Conjunto de datos 13](#34-conjunto-de-datos)

[3.5 Variables y dimensiones 14](#35-variables-y-dimensiones)

[3.6 Indicadores 14](#36-indicadores)

[3.7 Técnicas e instrumentos 16](#37-técnicas-e-instrumentos)

[3.8 Procedimiento 16](#38-procedimiento)

[3.9 Tecnologías utilizadas y justificación 17](#39-tecnologías-utilizadas-y-justificación)

[3.10 Método de evaluación y criterios de aceptación 17](#310-método-de-evaluación-y-criterios-de-aceptación)

[3.11 Análisis de datos 17](#311-análisis-de-datos)

[3.12 Consideraciones éticas y de seguridad 18](#312-consideraciones-éticas-y-de-seguridad)

[4\. PROPUESTA Y DESARROLLO DEL PROTOTIPO 19](#4-propuesta-y-desarrollo-del-prototipo)

[4.1 Requerimientos del sistema 19](#41-requerimientos-del-sistema)

[4.2 Diseño conceptual de la solución 19](#42-diseño-conceptual-de-la-solución)

[4.3 Arquitectura del sistema 20](#43-arquitectura-del-sistema)

[4.4 Modelo de datos (esquema conceptual) 22](#44-modelo-de-datos-esquema-conceptual)

[4.5 Componentes y responsabilidades 22](#45-componentes-y-responsabilidades)

[4.5.1 Rol del modelo de lenguaje y guardarraíl determinista 23](#451-rol-del-modelo-de-lenguaje-y-guardarraíl-determinista)

[4.6 Implementación 23](#46-implementación)

[4.7 Integración 24](#47-integración)

[4.8 Funcionamiento del flujo de ejecución 24](#48-funcionamiento-del-flujo-de-ejecución)

[4.9 Estado de implementación y trabajo pendiente 26](#49-estado-de-implementación-y-trabajo-pendiente)

[5\. RESULTADOS Y VALIDACIÓN FUNCIONAL 27](#5-resultados-y-validación-funcional)

[5.1 Caracterización de la problemática: línea base de reglas 27](#51-caracterización-de-la-problemática-línea-base-de-reglas)

[5.2 Verificación de propiedades de diseño 28](#52-verificación-de-propiedades-de-diseño)

[5.2.1 Prueba de humo de la ruta determinista (sin LLM) 29](#521-prueba-de-humo-de-la-ruta-determinista-sin-llm)

[5.3 Comportamiento operativo del prototipo (descriptivo) 30](#53-comportamiento-operativo-del-prototipo-descriptivo)

[5.4 Síntesis descriptiva: línea base y prototipo 30](#54-síntesis-descriptiva-línea-base-y-prototipo)

[5.5 Interpretación y amenazas a la validez 30](#55-interpretación-y-amenazas-a-la-validez)

[5.6 Análisis estadístico: alcance descriptivo 31](#56-análisis-estadístico-alcance-descriptivo)

[6\. DISCUSIÓN 32](#6-discusión)

[7\. CONCLUSIONES 33](#7-conclusiones)

[8\. TRABAJO FUTURO 34](#8-trabajo-futuro)

[8.1 Líneas que se posponen y por qué 34](#81-líneas-que-se-posponen-y-por-qué)

[8.2 Protocolo de evaluación inferencial \[TF1\] 35](#82-protocolo-de-evaluación-inferencial-tf1)

[9\. DECLARACIONES 38](#9-declaraciones)

[10\. REFERENCIAS (formato IEEE) 39](#10-referencias-formato-ieee)

[MATRIZ DE CONSISTENCIA DEL PROYECTO 42](#matriz-de-consistencia-del-proyecto)

[FICHA DE VALIDACIÓN DEL PROTOTIPO 44](#ficha-de-validación-del-prototipo)

[ANEXO A: REGISTRO DE CAMBIOS DE LA v4 45](#anexo-a-registro-de-cambios-de-la-v4)

[Cambios de la v4.1 (2 de noviembre de 2026) 46](#cambios-de-la-v41-2-de-noviembre-de-2026)

[ANEXO B: REGISTRO DE CORRECCIONES DE LA v3 (historial) 47](#anexo-b-registro-de-correcciones-de-la-v3-historial)

## RESUMEN

Los programas de asistencia social requieren verificar elegibilidad, detectar apoyos duplicados y asignar recursos con trazabilidad. Este estudio, enmarcado en investigación en ciencias del diseño, desarrolló y validó funcionalmente un prototipo multiagente con LangGraph, acceso local por Model Context Protocol (MCP) y un Supervisor determinista que controla el dictamen y autoriza las reservas. Se evaluaron por separado dos lotes de mil expedientes: S, íntegramente sintético, y C, construido con perfiles socioeconómicos de hogares de la ENAHO 2025 e identidades y casos de prueba sintéticos. Se caracterizó el cotejo exacto por identificador mediante una línea base de reglas y se contrastaron descriptivamente ambos flujos con sus decisiones de referencia.

La línea base coincidió con 900 decisiones de cada lote, frente a 984 en S y 986 en C para el prototipo. La línea base detectó 50 de 100 duplicados en cada fuente. El prototipo detectó 84 en S y 86 en C e identificó las 50 inconsistencias inyectadas de cada lote. La auditoría no encontró coincidencias con canarios en las entradas registradas y detectó el canario del control positivo. En una prueba de desacuerdo deliberado, el Supervisor conservó las decisiones deterministas. Los resultados respaldan la integración y la verificación de los controles en los lotes evaluados. La referencia comparte el baremo con el prototipo y la configuración usa un modelo simulado, lo que delimita las conclusiones a la validación funcional.

**Palabras clave:** agentes autónomos de IA, Model Context Protocol, asistencia social, focalización de beneficiarios, privacidad de datos, orquestación multiagente.

## ABSTRACT

Social assistance programs must verify eligibility, detect duplicate benefits, and allocate resources with traceability. This design science research study developed and functionally validated a multi-agent prototype built with LangGraph, local access through the Model Context Protocol (MCP), and a deterministic supervisor that controls decisions and authorizes reservations. Two batches of one thousand cases were evaluated separately. Source S was entirely synthetic. Source C combined socioeconomic profiles from Peru’s 2025 National Household Survey with synthetic identities and test cases. A rule-based baseline characterized exact identifier matching, and descriptive comparisons evaluated both workflows against each batch’s reference decisions.

The baseline matched 900 reference decisions in each batch, while the prototype matched 984 in S and 986 in C. The baseline detected 50 of 100 injected duplicates in each source. The prototype detected 84 in S and 86 in C, and identified all 50 injected inconsistencies in each batch. The audit found no matches to known canaries in the recorded inputs and detected the deliberately inserted positive-control canary. In a deliberate disagreement test, the supervisor preserved the deterministic decisions. These results support the integration and functional verification of the controls under the tested conditions. The reference decisions share the prototype’s scoring rules, and the evaluated configuration uses a simulated model. These constraints limit the conclusions to functional validation.

**Keywords:** autonomous AI agents, Model Context Protocol, social assistance, welfare targeting, data privacy, multi-agent orchestration.

## 1. INTRODUCCIÓN

### 1.1 Contexto del problema

Los sistemas de protección y asistencia social en países en desarrollo son el principal mecanismo estatal para amortiguar crisis humanitarias, inseguridad alimentaria y pobreza extrema. Concentrar los beneficios en los hogares más pobres suele ser más equitativo y eficiente en costos que ampliar la cobertura de forma indiscriminada, y la tecnología (macrodatos, IA y aprendizaje automático) puede mejorar la precisión de esa focalización \[1]. Aun así, los modelos de focalización con datos alternativos siguen dependiendo de encuestas o registros oficiales como verdad de referencia \[2]. La gestión de estos programas suele apoyarse en registros distribuidos entre varias dependencias (focalización de hogares, registros civiles, inventarios municipales y padrones de comedores populares) \[PENDIENTE-FUENTE].

### 1.2 Problema de investigación

La falta de interoperabilidad dinámica entre fuentes de información produce tiempos elevados de calificación de expedientes, duplicidad en la entrega de beneficios, exclusión errónea de hogares vulnerables (error de Tipo I) e inclusión indebida de receptores no calificados (error de Tipo II). Los funcionarios dedican gran parte de su jornada a cotejos manuales en hojas de cálculo desactualizadas, lo que retrasa la respuesta en momentos de urgencia social.

### 1.3 Evidencia del problema

Informes de organismos de control y auditorías de programas sociales en América Latina reportarían entre $15\%$ y $25\%$ de padrones con inconsistencias de duplicidad o falta de cruce en tiempo real, y tiempos de evaluación de elegibilidad superiores a 15 días hábiles \[PENDIENTE-FUENTE]. **Estas cifras no cuentan aún con respaldo verificado:** la búsqueda exploratoria no las encontró en fuentes primarias. Antes de la entrega deben sustentarse con informes de la Contraloría, del MIDIS/SISFOH o de organismos multilaterales, o eliminarse.

### 1.4 Estado actual del conocimiento

Las soluciones convencionales se limitan a sistemas monolíticos o a procesos por lotes con reglas fijas. La literatura reciente explora los LLM en beneficios públicos, por ejemplo para traducir reglas de elegibilidad a código \[3], y como asignadores de recursos, donde se reporta que la habilidad conversacional predice mal la capacidad de asignar con criterios de eficiencia y equidad \[4]. La revisión de la sección 2 detalla las preocupaciones abiertas de gobernanza, seguridad de MCP y privacidad de PII.

### 1.5 Brecha de investigación

En la búsqueda exploratoria **no identificamos** estudios que combinen orquestación multiagente y acceso a padrones sociales mediante servidores MCP con zonas de privilegio, anonimización perimetral del contexto y verificación empírica de propiedades de privacidad e integridad transaccional. La afirmación se limita a lo revisado y se reformulará tras la búsqueda sistemática en Scopus, IEEE Xplore y ACM (sección 2.1).

### 1.6 Justificación

- **Tecnológica:** adopta MCP como estándar abierto emergente para desacoplar el razonamiento del LLM del almacenamiento persistente.
- **Organizacional:** busca reducir la carga burocrática y agilizar la decisión asistida por IA de los operadores.
- **Social:** favorece equidad, transparencia y trazabilidad en el destino de recursos para poblaciones vulnerables.

### 1.7 Objetivo general

Diseñar, implementar y validar funcionalmente un prototipo basado en una arquitectura multiagente orquestada mediante *Model Context Protocol* (MCP) para la focalización, la validación cruzada y la asignación en programas de asistencia social, y caracterizar la problemática mediante indicadores sobre una línea base de reglas.

### 1.8 Objetivos específicos

1. **OE1:** diseñar la arquitectura conceptual y el flujo de orquestación de tres agentes especializados (Clasificador Socioeconómico, Auditor de Duplicidad y Asignador de Recursos) bajo un Supervisor determinista.
2. **OE2:** desarrollar un servidor MCP local que exponga herramientas seguras de acceso a bases relacionales, clasificadas por zona de privilegio e incorporando una capa perimetral de anonimización de PII.
3. **OE3:** validar funcionalmente el prototipo (propiedades de seguridad, integridad y trazabilidad; comportamiento operativo descriptivo) y caracterizar la problemática mediante indicadores de una línea base de reglas sobre el mismo conjunto de datos sintéticos.

### 1.9 Preguntas de investigación e hipótesis

**Preguntas**

- **PI-1:** ¿es posible diseñar e implementar una arquitectura multiagente basada en MCP que cumpla requisitos de privacidad, integridad transaccional y trazabilidad en un flujo de asistencia social?
- **PI-2:** ¿qué limitaciones muestra, sobre un conjunto sintético controlado, una línea base de reglas con cotejo exacto (duplicidad omitida, exclusión errónea de hogares elegibles, errores en casos límite)?

**Hipótesis de diseño (HD).** No son hipótesis estadísticas: se verifican por prueba (pasa o no pasa) o por conteo, y sus criterios de aceptación están en 3.10.

- **HD1:** ningún identificador personal cruza la frontera hacia el modelo de lenguaje (indicador V4).
- **HD2:** las herramientas de la Zona A no pueden modificar datos (V1).
- **HD3:** reserve_stock() es idempotente y el inventario nunca queda negativo bajo concurrencia (V2, V3).
- **HD4:** toda llamada a una herramienta MCP deja un registro firmado sin PII (V5).
- **HD5:** el grafo produce una decisión válida para todos los expedientes del lote, y cuando el modelo contradice la ruta determinista esa discrepancia queda registrada (V6 a V9).

**Hipótesis de la evaluación futura \[TF].** La hipótesis alternativa de la v3, que afirmaba una reducción del tiempo de validación de al menos $80\%$, una exactitud y una sensibilidad de duplicidad superiores a $95\%$ y $0\%$ de PII, pasa íntegra al trabajo futuro (sección 8.2). Para contrastarla hacen falta una línea base humana medida y un número mayor de duplicados.

### 1.10 Contribución del estudio

- **Tecnológica:** especificación e implementación de herramientas MCP para el dominio de subsidios, con dos zonas de privilegio, doble confirmación y bitácora firmada.
- **Arquitectónica:** patrón de orquestación en el que el modelo de lenguaje propone y justifica, pero la decisión la valida una ruta determinista (guardarraíl).
- **Empírica (acotada):** verificación de propiedades de privacidad e integridad y caracterización de los modos de falla de una línea base de reglas, sobre datos sintéticos.
- **Metodológica:** esquema de auditoría de PII con canarios y protocolo de evaluación inferencial reutilizable (statistical_test.py).

### 1.11 Alcance, delimitación y limitaciones

| Dentro del alcance | Fuera del alcance (trabajo futuro, sección 8) |
| --- | --- |
| Diseño de la arquitectura y del flujo de orquestación | Evaluación cuasiexperimental con contrastes de hipótesis |
| Servidor MCP con zonas A y B, y anonimización perimetral | Línea base humana y estudio de tiempos con operadores |
| Grafo multiagente con Supervisor y guardarraíl | Vía A: uso de padrones de una entidad y piloto institucional [TF] |
| Verificación de propiedades (V1 a V9) | Pruebas de carga y *throughput* (Locust) |
| Línea base de reglas con cotejo exacto, como caracterización | *Fuzzy matching* y *record linkage* |
| Resultados descriptivos sobre dos lotes independientes, S y C | k-anonimato y riesgo de reidentificación |
|  | Usabilidad con operadores (SUS) |

La vía A está bloqueada para esta entrega y se pospone como trabajo futuro [TF]. La fuente S es sintética. La fuente C utiliza perfiles socioeconómicos de la ENAHO con identidades y casos de prueba sintéticos, según la sección 3.4. [Decisión AD-02](../../DECISIONES.md) · [Fuentes aprobadas](../../DATOS.md)

La evaluación usa un baremo sintético y una referencia derivada de ese mismo baremo. La línea base fue definida por los autores. Las pruebas se ejecutaron con un modelo simulado y SQLite local. Estas condiciones delimitan la interpretación de los resultados.

## 2. ESTADO DEL ARTE / TRABAJOS RELACIONADOS

### 2.1 Estrategia de búsqueda

- **Bases de datos:** IEEE Xplore, Scopus, ACM Digital Library y arXiv (cs.AI, cs.SE).
- **Periodo:** 2022 – 2026.
- **Cadena canónica:** ("Multi-agent systems" OR "AI agents" OR "agent orchestration") AND ("Model Context Protocol" OR "MCP" OR "tool calling") AND ("social welfare" OR "public assistance" OR "resource allocation").
- **Inclusión:** artículos arbitrados o preprints fundacionales sobre interoperabilidad de agentes, arquitecturas de herramientas de contexto y soporte a decisiones en programas públicos.
- **Exclusión:** estudios teóricos de LLM sin prototipo ni validación empírica, y plataformas comerciales cerradas sin acceso a arquitectura.
- **Meta de selección:** mínimo 15 artículos indexados; el diagrama PRISMA y el conteo final los aporta el Integrante 2.
- **Estado:** búsqueda exploratoria en web abierta el 28 de septiembre de 2026 (nueve consultas, 26 fuentes retenidas: 8 arbitradas, 11 preprints y 7 de literatura gris). La cadena canónica aún no se ejecutó en Scopus ni en IEEE Xplore; no hay conteo PRISMA.

### 2.2 Investigaciones relacionadas (ejes temáticos)

#### 2.2.1 Orquestación multiagente y gobernanza

LangGraph representa los flujos de agentes como grafos con estado tipado, *checkpointing* y puntos de interrupción para intervención humana \[5]. Es una herramienta de ingeniería más que un objeto de estudio: no se encontró un artículo arbitrado que la evalúe, de modo que se cita su documentación oficial. Ese grafo admite ciclos y ramas condicionales; el carácter acíclico del prototipo es una restricción de diseño propia, no una propiedad del framework.

En gobernanza, el marco de la IMDA de Singapur describe MCP como protocolo para conectar agentes con herramientas y el patrón en que un agente supervisor invoca a otros especializados \[6]. *AgentMaster* presenta un marco multiagente que integra MCP y A2A, y lo valida en un estudio piloto \[7]. Krishnan propone una arquitectura de contexto compartido con MCP y la ilustra en tres dominios (gestión del conocimiento empresarial, investigación colaborativa y resolución distribuida de problemas) \[8]. Este último es un preprint de un solo autor y reporta mejoras porcentuales en despliegues gubernamentales cuyo origen no pudimos contrastar, por lo que se emplea únicamente como referencia de arquitectura.

#### 2.2.2 Model Context Protocol: seguridad y evaluación

Hou et al. ofrecen el análisis académico de referencia del ecosistema MCP: formalizan el ciclo de vida de los servidores y construyen una taxonomía de amenazas con cuatro tipos de atacante y 16 escenarios (entre ellos envenenamiento de herramientas, suplantación del instalador y acceso no autorizado) \[9]. Señalan además que la especificación ofrece capacidades limitadas de registro, auditoría e introspección, y que la autorización en entornos multi-inquilino es débil \[9]. Ambos puntos respaldan dos decisiones del prototipo: la bitácora firmada de cada llamada y la separación de herramientas por zona de privilegio.

Dos trabajos posteriores, ambos preprints, consideran la seguridad de MCP como propiedad del sistema completo: proponen cinco capas de control (autenticación y autorización, procedencia, aislamiento, políticas en línea y gobernanza por gateway) \[10] y sistematizan amenazas como el envenenamiento de herramientas y la inyección indirecta de instrucciones \[11].

En evaluación, los benchmarks existentes miden si un agente **usa correctamente** herramientas MCP: MCP-Bench (tareas de varios pasos con coordinación entre herramientas) \[12], MCP-AgentBench (33 servidores, 188 herramientas y 600 consultas) \[13], MCPToolBench++ (categorías amplias y soporte multilingüe) \[14] y LiveMCPBench (navegación en un catálogo grande de herramientas) \[15]. Ninguno mide la **sobrecarga de latencia del servidor MCP**, la **fuga de información personal** ni el desempeño en un **dominio de política social**.

#### 2.2.3 Focalización y asignación en protección social

Un informe del Banco Mundial sostiene que la tecnología (macrodatos, IA y aprendizaje automático) puede mejorar la precisión de la focalización, sobre todo al aprovechar datos existentes y nuevas fuentes \[1]. J-PAL advierte que muchos modelos de focalización con datos alternativos siguen necesitando encuestas o registros oficiales como verdad de referencia \[2], lo que ancla la validación en los padrones y no en el modelo.

Sobre LLM en beneficios públicos, el Digital Government Hub probó modelos de lenguaje para traducir reglas de elegibilidad de SNAP y Medicaid a código y para responder consultas de elegibilidad \[3]; es un informe de experimentación, no un estudio arbitrado. El *Social Welfare Function Leaderboard* evalúa 20 LLM como asignadores en una simulación y encuentra que la habilidad conversacional general predice mal la capacidad de asignar recursos escasos con criterios de eficiencia y equidad \[4]. El entorno simula oportunidades de trabajo, no beneficios sociales, por lo que su validez externa es limitada, pero respalda el diseño de dejar la decisión de asignación final en lógica determinista y no en el LLM.

#### 2.2.4 Detección de duplicados y resolución de entidades

La detección de duplicados tiene base teórica clásica en el modelo probabilístico de Fellegi y Sunter \[16] y en la revisión de Elmagarmid et al. \[17]. Trabajos recientes estudian el uso de LLM para emparejar registros \[18]. Ajustar modelos pequeños alcanza un rendimiento comparable al de modelos grandes con menor costo \[19]. Comparar registros entre sí supera en promedio 10.7 puntos de F1 al emparejamiento independiente (8 conjuntos de datos y 10 LLM) \[20]. Existen además estudios sobre agrupamiento en contexto \[21].

Implicación: un duplicado exacto por identificador es trivial de detectar; el problema difícil son los duplicados con variaciones. La línea base debería incluir un método de *record linkage* clásico y no solo “revisión manual”.

#### 2.2.5 Privacidad en agentes con herramientas

Se documenta un riesgo creciente de **reidentificación por inferencia**: un estudio evalúa si agentes LLM sintetizan rastros supuestamente anonimizados en hipótesis concretas de identidad \[22], y una investigación de 2026, citada en una nota de la Cloud Security Alliance, reporta que agentes LLM vincularon perfiles seudónimos con personas reales con 67 % de recall y 90 % de precisión \[23]. Una medición en un blog encontró que redactores de PII populares tienen recall de 62–85 % y dejan pasar PII dentro de los argumentos de llamadas a herramientas \[24]; es evidencia gris, útil como motivación.

Implicación: “cero tokens de PII” en los *prompts* no garantiza ausencia de riesgo de reidentificación cuando permanecen cuasi-identificadores (zona, carga familiar, discapacidad, quintil, ingreso).

### 2.3 Comparación crítica de enfoques existentes

| Enfoque / trabajo | Paradigma e integración de datos | Privacidad y seguridad | Evidencia reportada | Limitación frente a este problema |
| --- | --- | --- | --- | --- |
| **Sistemas legacy / reglas SQL** *(sin fuente aún)* | Monolítico, por lotes; consultas directas a BD | RBAC de base de datos | *(pendiente)* | Poca adaptabilidad a excepciones; alta auditoría manual |
| **RAG con LLM centralizado** *(sin fuente aún)* | Cliente-servidor; embeddings de expedientes | Datos en el contexto del proveedor | *(pendiente)* | Riesgo de fuga de PII y de errores en agregaciones |
| **LLM en beneficios públicos** \[3], \[4] | Traducción de reglas a código; LLM como asignador | No es el foco | Experimentos de reglas \[3]; simulación de asignación \[4] | Explicabilidad limitada; sesgo utilitarista al asignar \[4] |
| **MCP + multiagente genérico** \[6]–\[8] | Agentes con herramientas estandarizadas | Capa transversal de gobernanza \[6], \[8] | Piloto \[7]; casos ilustrativos \[8] | Sin dominio social ni medición de privacidad |
| **Seguridad de MCP** \[9]–\[11] | Taxonomías, capas de control | Amenazas y controles | Análisis conceptual y casos \[9]–\[11] | No evalúan un flujo de asignación con escritura |
| **Benchmarks MCP** \[12]–\[15] | Tareas de uso de herramientas | No evalúan PII | Tasas de éxito de uso de herramientas | No miden latencia del servidor ni privacidad |
| **Resolución de entidades con LLM** \[16]–\[21] | Emparejamiento y agrupamiento de registros | No es el foco | F1 sobre benchmarks de ER \[19], \[20] | No integran acceso gobernado a padrones |
| **Propuesta (Multiagente + MCP)** | Grafo LangGraph \[5] con servidor MCP local | Anonimización perimetral y dos zonas de privilegio | Validación funcional (Sección 5); evaluación comparativa en trabajo futuro (Sección 8) | Requiere esquemas formales por fuente y datos sintéticos |

### 2.4 Brecha identificada

Existen trabajos sobre MCP en arquitecturas multiagente \[6]–\[8], sobre sus amenazas de seguridad \[9]–\[11], sobre el uso de herramientas MCP por agentes \[12]–\[15], sobre LLM aplicados a beneficios públicos \[3], \[4] y sobre resolución de entidades con LLM \[16]–\[21]. En la búsqueda exploratoria **no identificamos** estudios que combinen (i) acceso a padrones sociales mediante un servidor MCP con **zonas de privilegio** (consulta de solo lectura frente a escritura transaccional idempotente), (ii) **anonimización perimetral** antes de emitir contexto al LLM y (iii) **verificación empírica de propiedades de privacidad e integridad transaccional** en un flujo de asistencia social.

La afirmación se limita a lo revisado y se reformulará cuando se ejecute la búsqueda sistemática en Scopus, IEEE Xplore y ACM (sección 2.1).

## 3. METODOLOGÍA

### 3.1 Enfoque y tipo de investigación

- **Enfoque:** cuantitativo descriptivo, con verificación de propiedades por prueba.
- **Tipo:** investigación aplicada bajo *Design Science Research* (DSR) \[25], \[26]. De las actividades de Peffers et al. \[26], este trabajo cubre la identificación del problema, la definición de objetivos, el diseño y desarrollo, la demostración y la evaluación **funcional** del artefacto. La evaluación comparativa inferencial queda para el trabajo futuro.

### 3.2 Diseño de investigación

Estudio de diseño con dos componentes, ambos sobre **el mismo lote** de expedientes:

1. **Verificación de propiedades del prototipo** (indicadores V1 a V9), con criterios de aceptación de tipo pasa o no pasa, o conteos.
2. **Caracterización de la problemática** con una línea base de reglas (indicadores C1 a C4) y descripción del comportamiento operativo del prototipo.

No es un diseño cuasiexperimental: no se contrastan hipótesis ni se reportan valores $p$. Procesar el mismo lote permite presentar ambos conjuntos de indicadores lado a lado de forma descriptiva y deja preparado el análisis pareado del trabajo futuro \[TF].

### 3.3 Contexto de estudio

Simulación controlada de un Sistema Municipal de Asistencia Social de Emergencia (canastas y subsidios de vulnerabilidad), con expedientes que incluyen ingresos, carga familiar, discapacidad y zona geográfica.

### 3.4 Conjunto de datos

El estudio utiliza dos fuentes y reporta sus resultados por separado. La unidad de análisis es el expediente de un hogar. La fuente S se genera íntegramente por simulación. La fuente C combina perfiles socioeconómicos de hogares de la ENAHO 2025 [27], [28] con identidades, historiales del prototipo y casos de prueba sintéticos. [Procedencia y política de datos](../../DATOS.md) · [Generación de los lotes](../../04_Evidencia/I1/I1-4.txt)

| Fuente | Expedientes por lote | Origen | Componente observado | Componente sintético | Indicadores previstos |
| :--- | ---: | :--- | :--- | :--- | :--- |
| S | 1.000 | Generador `generate_dataset.py` | Ninguno | Perfiles, identidades, sectores, padrón, casos de prueba y decisiones de referencia | C1 a C4 y V1 a V9 |
| C | 1.000 | ENAHO 2025, Instituto Nacional de Estadística e Informática (INEI) | Perfil socioeconómico del hogar | Identidades, sectores, padrón, casos inyectados y decisiones de referencia | C1 a C4, con las salvedades de esta sección |
| D (opcional) | — | CadÚnico, si procede | Registro administrativo | Identidades e inyecciones previstas para esta opción | Fuera de las corridas de S y C |

Para C, se derivaron perfiles de Sumaria, Miembros del hogar, Salud y Programas Sociales. Los hogares con datos faltantes de ingreso, integrantes o discapacidad se conservaron en el archivo de perfiles y quedaron fuera del marco de muestreo. La selección utilizó el peso anual `FACTOR07` sin reemplazo. La ayuda alimentaria afirmativa determinó la pertenencia a los grupos candidatos a duplicidad y subsidio cerrado. El departamento se conservó como atributo descriptivo y cada sector de atención se asignó al azar con la semilla de la corrida. [Mapeo ENAHO](../../DATOS.md) · [Verificación de perfiles](../../04_Evidencia/I1/I1-3.txt)

| Componente por fuente | Cantidad | Descripción |
| :--- | ---: | :--- |
| Expedientes | 1.000 | Total del lote |
| Duplicados deliberados | 100 | Casos con subsidio activo, con variantes de digitación en la identidad sintética |
| Casos límite | 150 | Puntaje en la banda inclusiva de ±0,03 alrededor del umbral de elegibilidad |
| Inconsistencias | 50 | Diferencia inducida entre el perfil declarado y el registrado |
| Normales | 700 | Incluyen 100 casos con subsidio cerrado fuera de la ventana |
| Registros de ruido | 1.500 | Hogares sintéticos adicionales en el padrón |

Se empleó la semilla 42 y la mezcla de duplicados definida en D-3. Los manifiestos registran parámetros, conteos y huellas SHA-256. Los cuatro dictámenes de referencia son `APROBADO`, `RECHAZADO_NO_ELEGIBLE`, `RECHAZADO_DUPLICADO` y `OBSERVADO_INCONSISTENTE`. La referencia se deriva del mismo baremo sintético que usa el prototipo. La exactitud expresa fidelidad a esa referencia en condiciones controladas. La ENAHO aporta perfiles del hogar, mientras que los duplicados, inconsistencias e historiales usados en la prueba se inyectaron. [Manifiestos verificados en I1-4](../../04_Evidencia/I1/I1-4.txt) · [Corrida S](../../04_Evidencia/I4/I4-1.txt) · [Corrida C](../../04_Evidencia/I4/I4-2.txt)

### 3.5 Variables y dimensiones

El estudio no maneja una variable dependiente a contrastar. Se organizan cuatro dimensiones de observación:

- **D1. Privacidad y seguridad:** PII hacia el LLM; separación de zonas de privilegio.
- **D2. Integridad transaccional y trazabilidad:** idempotencia, inventario, bitácora.
- **D3. Comportamiento operativo (descriptivo):** latencia por expediente, llamadas MCP, tokens, discrepancias y fallos de salida del modelo.
- **D4. Caracterización de la problemática:** desempeño de una línea base de reglas con cotejo exacto.

### 3.6 Indicadores

**Indicadores de verificación (V)**

| ID | Indicador | Definición | Criterio de aceptación |
| --- | --- | --- | --- |
| V1 | Escrituras desde la Zona A | Conteo de escrituras exitosas a través de herramientas o conexiones de la Zona A | $=0$ |
| V2 | Idempotencia de reserve_stock() | Un reintento con la misma idempotency_key devuelve la reserva original y descuenta el inventario una sola vez; una clave no puede reutilizarse en otro expediente | Pasa |
| V3 | Integridad del inventario bajo concurrencia | El stock nunca es negativo; con más solicitudes que stock, las reservas confirmadas igualan el stock disponible | Pasa |
| V4 | Índice de fuga de PII | Ver fórmula abajo | $=0$ canarios; se reporta el límite superior exacto |
| V5 | Completitud de la trazabilidad | Proporción de llamadas MCP con registro firmado y sin PII | $=100\%$ |
| V6 | Tasa de ejecución completa del grafo | Expedientes con decisión válida (4 clases) sobre $n$ | $=100\%$ |
| V7 | Tasa de discrepancia | Proporción de expedientes en que la salida del LLM contradice la ruta determinista | Se reporta (sin umbral) |
| V8 | Tasa de fallo de salida estructurada | Proporción de respuestas del LLM no válidas tras los reintentos permitidos | Se reporta (sin umbral) |
| V9 | Completitud de la justificación | Proporción de dictámenes con justificación y traza completas según el esquema de salida | Se reporta (sin umbral) |

${Índice}_{PII}=\frac{Tokens de PII detectados en prompts y argumentos hacia el LLM}{Total de tokens de entrada}\times100\%, meta=0.0\%$

**Indicadores descriptivos de operación**

- **Tiempo de procesamiento por expediente** $T_{proc}=\frac{1}{n}\sum_{i=1}^{n}{}(t_{fin,i}-t_{inicio,i})$, con desviación estándar, mediana y percentiles 95 y 99. Se reporta junto con la configuración de hardware y de modelo. La meta de diseño RNF02 es $\le3.0 s$; se informa la proporción de expedientes que la cumple.
- Llamadas MCP por expediente y tokens de entrada y salida.

**Indicadores de caracterización (C)**, calculados para la línea base y, de forma descriptiva, para el prototipo, con la decisión de referencia como patrón:

- **C1. Exactitud global:**

$Exactitud Global=\frac{TP+TN}{TP+TN+FP+FN}\times100\%$

- **C2. Sensibilidad de detección de duplicidad** (solo sobre los $D$ duplicados inyectados, con desglose por tipo de duplicado):

${Sensibilidad}_{dup}=\frac{TP_{dup}}{TP_{dup}+FN_{dup}}\times100\%$

- **C3. Tasa de Exclusión Errónea** (clase positiva = hogar elegible, es decir, decisión de referencia APROBADO):

$TEE=\frac{FN_{eleg}}{TP_{eleg}+FN_{eleg}}\times100\%$

- **C4. Tasa de error en casos límite**, sobre los 150 expedientes cercanos al umbral.

**La exactitud global y la sensibilidad de duplicidad son métricas distintas y no deben intercambiarse:** tienen denominadores distintos ($n$ frente a $D$).

### 3.7 Técnicas e instrumentos

- **Técnicas:** pruebas de integración y de propiedades, medición de tiempos, auditoría de *prompts* con canarios y análisis descriptivo.
- **Instrumentos:** pytest; time.perf_counter() en el orquestador; registro local de cada *prompt* y de los argumentos de herramientas; auditor de pii_canaries.json con expresiones regulares para DNI, correos y móviles; SciPy para intervalos exactos.
- **Trabajo futuro \[TF]:** Locust (carga), NER con spaCy y encuestas de usabilidad.

### 3.8 Procedimiento

1. **Generación del dataset** con los parámetros de 3.4 y registro del manifiesto.
2. **Verificación del servidor MCP:** ejecución de pytest sobre las pruebas de zonas, PII, idempotencia, concurrencia y bitácora.
3. **Línea base:** ejecución del procedimiento de reglas sobre los 1,000 expedientes, registrando tiempo de máquina y decisión por expediente.
4. **Prototipo:** ejecución del grafo sobre el mismo lote, registrando decisión, latencia, llamadas MCP, tokens, discrepancias y fallos de salida.
5. **Auditoría de PII** sobre el registro de *prompts*, con una prueba de control que inyecta un canario para comprobar que el auditor lo detecta.
6. **Análisis descriptivo** de los resultados (3.10 y 3.11).

**Entorno de ejecución.** Contenedor Docker basado en python:3.11-slim, definido con Dockerfile y docker-compose.yml; el código se monta en /app y los datos generados en /data. Las tres claves (WELFARE_HMAC_KEY, WELFARE_SUPERVISOR_KEY, WELFARE_AUDIT_KEY) se leen de un archivo .env que no se versiona. El generador se ejecuta con --n 1000 --n-dup 100 --seed 42 --dup-mix 0.4 0.3 0.1 0.2. El mismo resultado se obtuvo en Windows con Docker Desktop y en Linux.

**Prueba de humo previa al modelo.** Antes de integrar el LLM se ejecuta run_smoke.py, que recorre los 1,000 expedientes por la ruta determinista (sin modelo) sobre una copia de la base y compara con el *ground truth* (5.2.1). Sirve para confirmar la integración del flujo y fijar la referencia que el grafo con LLM debe reproducir.

Para la reproducibilidad, el LLM se ejecuta con temperatura $0$ y semilla fija, y se reportan las versiones exactas de modelo, runtime y SDK. Las claves de HMAC y de firma se pasan por variables de entorno y no se publican.

### 3.9 Tecnologías utilizadas y justificación

Python 3.11 (y verificado con paridad en Python 3.12 bajo WSL2 Linux); **LangGraph** 1.2.24 \[5] (grafo de estados acíclico con nodos deterministas y llamadas al LLM acotadas); **MCP SDK** 2.3.0 sobre JSON-RPC por stdio (con AnyIO 4.16.0); **SQLite** local (PostgreSQL como extensión \[TF]); **Pydantic** 2.14.2 para salidas estructuradas; **pytest**; **Faker**; **SciPy** y **statsmodels**.

**Modelo de lenguaje local y evaluación de hardware (fase F0, carril L4).** El diseño original contemplaba Llama-3-70B cuantizado a 4 bits con vLLM (~40 GB VRAM), y como configuración base prevista un modelo local de 7B a 9B parámetros (~5–10 GB VRAM). La evaluación de hardware en el equipo de L4 (Windows 11, Intel Core i7-8565U, 8 GB RAM, NVIDIA GeForce MX110 de 2.048 MiB VRAM) comprobó que ni el modelo de 70B ni uno de 7B–9B cuantizado caben en la VRAM local ni operan con holgura en CPU con 8 GB de RAM total ([Hardware F0](../../04_Evidencia/I3/I3-4_hardware_paolo.txt)). En consecuencia (D-1, H3), la validación funcional se ejecutó con `MockLLM`, y la evaluación de modelos de lenguaje reales, su cuantización y consumo de tokens quedan declarados como limitación y trabajo futuro (`[TF8]`).

### 3.10 Método de evaluación y criterios de aceptación

- **Propiedades V1 a V6:** se aceptan si cumplen el criterio de la tabla de 3.6. Un solo incumplimiento se reporta como defecto del prototipo y se corrige antes de la corrida final.
- **V4 (PII):** con $k=0$ canarios sobre $N$ tokens auditados, se reporta el límite superior exacto del $95\%$ (Clopper-Pearson unilateral, aproximadamente $3/N$). Un resultado de cero solo es creíble si la prueba de control detecta el canario inyectado.
- **V7 a V9 y los indicadores de operación:** se reportan como descriptivos, sin umbral.
- **C1 a C4:** se reportan como proporciones con intervalo exacto de Clopper-Pearson del $95\%$ y con matriz de confusión. **No se realizan contrastes de hipótesis** \[TF].

### 3.11 Análisis de datos

Medidas descriptivas (media, desviación estándar, mediana, percentiles 95 y 99), proporciones con intervalo exacto, matrices de confusión frente a la decisión de referencia, desglose de la sensibilidad por tipo de duplicado y tablas comparativas de carácter descriptivo. El protocolo inferencial completo (prueba $t$ pareada, McNemar, binomial exacta y corrección de Holm) se conserva en la sección 8.2.

### 3.12 Consideraciones éticas y de seguridad

- **Datos sintéticos:** no se usan registros de personas reales. Esto mitiga los riesgos frente a la Ley N.° 29733 (Protección de Datos Personales del Perú), cuyos principios se toman como referencia de diseño.

- **Aislamiento de PII:** ningún identificador (nombre, DNI, teléfono) cruza la frontera del servidor MCP hacia el LLM; se transmite solo un hash_id, calculado como HMAC-SHA256 con clave secreta (un hash simple de un DNI de 8 dígitos sería reversible por fuerza bruta).

- **Zonas de privilegio de las herramientas MCP** (conciliación de la observación 5):

  - **Zona A, inspección y consulta (solo lectura estricto):** query_padron(), check_subsidio() y get_stock(). Usan conexión de solo lectura y SQL parametrizado; no pueden modificar datos.
  - **Zona B, ejecución transaccional (escritura controlada):** reserve_stock(). Se ejecuta con aislamiento ACID, es idempotente por idempotency_key, exige doble confirmación (véase 4.5) y deja una traza firmada (HMAC) que referencia el exp_id y el hash_id, sin PII.

- **Auditoría:** cada llamada MCP queda registrada con marca de tiempo, herramienta, zona de privilegio y firma.

## 4. PROPUESTA Y DESARROLLO DEL PROTOTIPO

### 4.1 Requerimientos del sistema

**Requerimientos funcionales**

- **RF01:** recibir solicitudes en JSON con datos socioeconómicos anonimizados.
- **RF02:** el Agente Clasificador infiere el nivel de vulnerabilidad según baremos normativos predefinidos.
- **RF03:** el Agente Auditor consulta por MCP el padrón histórico para detectar subsidios activos simultáneos.
- **RF04:** el Agente Asignador verifica stock por MCP y formula la entrega física de canastas o bonos.
- **RF05:** toda escritura sobre inventario se realiza únicamente mediante la herramienta transaccional reserve_stock().

**Requerimientos no funcionales**

- **RNF01 (Seguridad):** ningún identificador personal (DNI, nombre completo) cruza la frontera del servidor MCP hacia el LLM.
- **RNF02 (Desempeño):** el procesamiento por expediente no debe exceder $3.0 s$ en entorno local (meta de diseño; se reporta de forma descriptiva en 5.3 y depende del hardware definido en la fase F0).
- **RNF03 (Interoperabilidad):** las herramientas se comunican exclusivamente por JSON-RPC de MCP.
- **RNF04 (Integridad):** las herramientas de la Zona A son de solo lectura estricta; la Zona B es ACID, idempotente y trazable sin exponer PII.

### 4.2 Diseño conceptual de la solución

El sistema desacopla la **capacidad de razonamiento** (LLM y agentes) del **acceso a la verdad fáctica persistente** (bases de datos). Los agentes no acceden directamente a datos: solicitan herramientas al orquestador, que las deriva al servidor MCP; este ejecuta la consulta local y devuelve solo el resultado anonimizado necesario. Las herramientas se separan en dos zonas de privilegio (véase 3.12 y 4.5).

### 4.3 Arquitectura del sistema

*Figura 1. Arquitectura por capas con separación de zonas de privilegio.*

### 4.4 Modelo de datos (esquema conceptual)

- **beneficiarios\_anon:** hash_id (PK), quintil_pobreza, ingreso_mensual_estimado, carga_familiar, discapacidad_flag, zona_geografica.
- **padron\_historico:** id (PK), hash_id (FK), programa_nombre, fecha_otorgamiento, estado_subsidio.
- **almacen\_inventario:** item_id (PK), tipo_recurso, stock_disponible, almacen_distrital.
- **reservas\_log** *(nueva, requerida por la Zona B)*: reserva_id (PK), idempotency_key (UNIQUE), exp_id, hash_id, item_id, cantidad, firma_hmac, estado, created_at.

### 4.5 Componentes y responsabilidades

1. **Supervisor / Graph Manager:** máquina de estados en LangGraph; transfiere contexto entre agentes y emite el confirm_token solo si Clasificador y Auditor aprobaron.
2. **Agente Clasificador:** emite una puntuación normalizada de vulnerabilidad $s\in[0,1]$ y usa query_padron() (Zona A).
3. **Agente Auditor:** invoca check_subsidio() (Zona A) y verifica apoyos en los últimos 6 meses.
4. **Agente Asignador:** consulta get_stock() (Zona A) y, si procede, invoca reserve_stock() (Zona B).
5. **Servidor MCP (social-welfare-mcp-server):** expone las herramientas por stdio o SSE, valida tokens de sesión y aplica la máscara de hash a los identificadores.

**Política de privilegio de las herramientas**

| Zona | Herramientas | Acceso a BD | Controles |
| --- | --- | --- | --- |
| **A. Inspección y consulta** | query_padron(), check_subsidio(), get_stock() | Solo lectura estricto (conexión de solo lectura; SQL parametrizado) | Validación de esquema; rechazo de PII; registro de auditoría |
| **B. Ejecución transaccional** | reserve_stock() | Escritura ACID sobre almacen_inventario y reservas_log | Idempotencia por idempotency_key; **doble confirmación**; firma HMAC de trazabilidad sin PII |

**Doble confirmación de reserve\_stock().** (i) el llamador presenta un confirm_token firmado por el Supervisor; (ii) el servidor MCP **revalida por su cuenta** elegible_normativa = true y subsidio_vigente = false para el hash_id antes de escribir. La transacción usa UPDATE ... SET stock_disponible = stock_disponible - :cantidad WHERE item_id = :id AND stock_disponible >= :cantidad, de modo que no hay stock negativo y un reintento con la misma idempotency_key devuelve la reserva original.

#### 4.5.1 Rol del modelo de lenguaje y guardarraíl determinista

La lógica que decide el resultado es determinista y verificable: el baremo del Clasificador, la regla de vigencia del Auditor y la disponibilidad de stock del Asignador. El modelo de lenguaje interviene en tres puntos acotados, siempre con salida estructurada validada por Pydantic:

1. **Elegir y parametrizar** las llamadas a herramientas MCP de cada nodo.
2. **Redactar la justificación** del dictamen a partir de los resultados de las herramientas.
3. **Señalar inconsistencias** entre el perfil declarado y el registrado.

El Supervisor recalcula la decisión por la ruta determinista. Si la salida del modelo la contradice, **prevalece la ruta determinista**, el expediente se marca para revisión humana y se cuenta como discrepancia (indicador V7). El diseño sigue la advertencia de \[4], donde la habilidad conversacional de un LLM predice mal su capacidad de asignar recursos con criterios de eficiencia y equidad. El orden de evaluación de la ruta determinista es: inconsistencia, duplicidad, elegibilidad y asignación.

### 4.6 Implementación

**Servidor MCP (implementado).** Código en Python 3.11 con el SDK de MCP. La Zona A abre SQLite con mode=ro y PRAGMA query_only=ON y rechaza cualquier sentencia que no sea SELECT; usa SQL parametrizado. La Zona B usa una conexión separada con transacción BEGIN IMMEDIATE, actualización condicionada del inventario, restricciones UNIQUE sobre idempotency_key y exp_id, y registro firmado en reservas_log. Todo argumento se valida contra una lista blanca de formatos y se rechaza lo que tenga forma de DNI, correo o móvil. Cada llamada se registra en una bitácora JSONL firmada que guarda solo el *digest* de los argumentos. Las herramientas devuelven un diccionario con error y detalle ante fallas de validación, de token o de revalidación, en lugar de lanzar excepciones al modelo.

**Anonimización.** El hash_id es un HMAC-SHA256 con secreto, truncado a 32 caracteres hexadecimales. Un hash simple de un DNI de 8 dígitos sería reversible por fuerza bruta. El hash_alt (HMAC de apellido paterno normalizado y fecha de nacimiento) permite detectar duplicados con DNI mal digitado.

**Orquestador \[BORRADOR, por implementar].** Grafo acíclico de LangGraph con estado tipado (SolicitudState), nodos Clasificador, Auditor y Asignador, y un Supervisor que emite el confirm_token. El modelo se accede mediante una interfaz intercambiable que registra cada *prompt* para la auditoría de PII.

### 4.7 Integración

El orquestador se comunica con el servidor MCP por stdio mediante JSON-RPC (RNF03). Solo expedientes_anon.jsonl entra al grafo; el archivo con PII sintética se usa únicamente para la línea base y para generar los canarios de la auditoría. La versión del SDK de MCP se fija y se declara (el servidor admite las ramas 1.x y 2.x).

### 4.8 Funcionamiento del flujo de ejecución

*Figura 2. Secuencia de procesamiento del expediente sintético EXP-9041.*

**Contrato JSON-RPC de la herramienta transaccional (sin PII):**

{\
"jsonrpc": "2.0",\
"id": "call-104",\
"method": "tools/call",\
"params": {\
"name": "reserve_stock",\
"arguments": {\
"item_id": 101,\
"cantidad": 1,\
"exp_id": "EXP-9041",\
"hash_id": "a8f3c7e9e512d6a693b1695de984e1b7",\
"idempotency_key": "b71c...e90",\
"confirm_token": "\<token firmado por el Supervisor>"\
}\
}\
}

### 4.9 Estado de implementación y trabajo pendiente

| Componente | Estado | Nota |
| --- | --- | --- |
| Esquema SQL, baremo, HMAC y token de confirmación | Implementado | welfare_common.py |
| Generador de dataset, base y canarios | Implementado | generate_dataset.py |
| Servidor MCP, Zonas A y B | Implementado y **verificado** | mcp_server.py; 19 de 19 pruebas aprobadas en el contenedor Docker (2-nov-2026) |
| Entorno Docker y variables de entorno | Implementado | Dockerfile, docker-compose.yml, .env.example |
| Prueba de humo de la ruta determinista (sin LLM) | Implementada y verificada | run_smoke.py; 984 de 1,000 coinciden con el *ground truth* (5.2.1) |
| Cliente MCP del orquestador | Implementado y **verificado** | `StdioClient` en `orchestrator/mcp_client.py`; paridad expediente por expediente en S ([I2-5](../../04_Evidencia/I2/I2-5.txt)) |
| Grafo y Supervisor con guardarraíl | Implementado y **verificado** | `orchestrator/`; 984/1.000 en S y control deliberado 4/4 ([I2-3](../../04_Evidencia/I2/I2-3.txt), [I2-4](../../04_Evidencia/I2/I2-4.txt)) |
| Integración del modelo local | No ejecutado (`[TF8]`) | Evaluación F0 en L4: 2.048 MiB VRAM insuficientes para 7B–70B; se evaluó con `MockLLM` ([I3-4](../../04_Evidencia/I3/I3-4_hardware_paolo.txt)) |
| Auditoría de PII sobre *prompts* | Implementado y **verificado** | `orchestrator/pii_audit.py`; 0 canarios en S y C + control positivo ([I3-1](../../04_Evidencia/I3/I3-1.txt)) |
| Línea base y generación de results.csv | Implementado y **verificado** | `baseline/run_baseline.py` y `run_batch.py` ([I3-2](../../04_Evidencia/I3/I3-2.txt), [I3-3](../../04_Evidencia/I3/I3-3.txt)) |
| Corrida final y captura de resultados | Ejecutado con `MockLLM` | Corridas S y C congeladas en el commit `4110198` ([I4-1](../../04_Evidencia/I4/I4-1.txt), [I4-2](../../04_Evidencia/I4/I4-2.txt), [G2-2](../../04_Evidencia/G2/G2-2_registro_congelamiento.md)) |

El detalle de fases, responsables y criterios de salida está en plan_prototipo_gesiti.md.

## 5. RESULTADOS Y VALIDACIÓN FUNCIONAL

Esta sección presenta las corridas S y C por separado y usa las decisiones de referencia de cada lote. Los intervalos son descriptivos. [Corridas y análisis](../../04_Evidencia/I4/I4-3.txt)

### 5.1 Caracterización de la problemática: línea base de reglas

La línea base calcula el puntaje con el perfil declarado y coteja el identificador exacto contra subsidios activos en la ventana especificada por el manifiesto. Los tiempos se miden en máquina. Las proporciones y los intervalos corresponden al lote identificado en cada tabla. [Línea base](../../04_Evidencia/I3/I3-2.txt)

**Fuente S.**

| Indicador | Línea base |
| --- | --- |
| C1. Exactitud global | 900/1000 (90.00%; IC 95 % [87.97%, 91.79%]) |
| C2. Sensibilidad de duplicidad | 50/100 (50.00%; IC 95 % [39.83%, 60.17%]) |
| C3. Tasa de exclusión errónea | 0/447 (0.00%; IC 95 % [0.00%, 0.82%]) |
| C4. Error en casos límite | 0/150 (0.00%; IC 95 % [0.00%, 2.43%]) |
| Inconsistencias no señaladas | 50/50 (100.00%; IC 95 % [92.89%, 100.00%]) |

**Duplicidad por tipo**

| Tipo | Casos | Línea base | Prototipo |
| --- | --- | --- | --- |
| Exacto | 40 | 40/40 (100.00%; IC 95 % [91.19%, 100.00%]) | 40/40 (100.00%; IC 95 % [91.19%, 100.00%]) |
| DNI con error | 33 | 0/33 (0.00%; IC 95 % [0.00%, 10.58%]) | 33/33 (100.00%; IC 95 % [89.42%, 100.00%]) |
| Apellido con error | 10 | 10/10 (100.00%; IC 95 % [69.15%, 100.00%]) | 10/10 (100.00%; IC 95 % [69.15%, 100.00%]) |
| DNI y apellido con error | 17 | 0/17 (0.00%; IC 95 % [0.00%, 19.51%]) | 1/17 (5.88%; IC 95 % [0.15%, 28.69%]) |

[Matrices y tablas completas de S](../../04_Evidencia/I4/tablas_S.md)

**Fuente C.**

| Indicador | Línea base |
| --- | --- |
| C1. Exactitud global | 900/1000 (90.00%; IC 95 % [87.97%, 91.79%]) |
| C2. Sensibilidad de duplicidad | 50/100 (50.00%; IC 95 % [39.83%, 60.17%]) |
| C3. Tasa de exclusión errónea | 0/170 (0.00%; IC 95 % [0.00%, 2.15%]) |
| C4. Error en casos límite | 0/150 (0.00%; IC 95 % [0.00%, 2.43%]) |
| Inconsistencias no señaladas | 50/50 (100.00%; IC 95 % [92.89%, 100.00%]) |

**Duplicidad por tipo**

| Tipo | Casos | Línea base | Prototipo |
| --- | --- | --- | --- |
| Exacto | 40 | 40/40 (100.00%; IC 95 % [91.19%, 100.00%]) | 40/40 (100.00%; IC 95 % [91.19%, 100.00%]) |
| DNI con error | 33 | 0/33 (0.00%; IC 95 % [0.00%, 10.58%]) | 33/33 (100.00%; IC 95 % [89.42%, 100.00%]) |
| Apellido con error | 10 | 10/10 (100.00%; IC 95 % [69.15%, 100.00%]) | 10/10 (100.00%; IC 95 % [69.15%, 100.00%]) |
| DNI y apellido con error | 17 | 0/17 (0.00%; IC 95 % [0.00%, 19.51%]) | 3/17 (17.65%; IC 95 % [3.80%, 43.43%]) |

[Matrices y tablas completas de C](../../04_Evidencia/I4/tablas_C.md)

### 5.2 Verificación de propiedades de diseño

| Propiedad | Indicador | Evidencia y resultado |
| :--- | :--- | :--- |
| Zona de consulta de solo lectura | V1 | Pasaron las pruebas de permisos de SQLite en Docker. |
| Idempotencia y doble confirmación | V2 | Pasaron las pruebas de reintento, reserva única e invalidación de tokens. |
| Inventario bajo concurrencia | V3 | Pasó la prueba con hilos sobre SQLite. |
| Canarios en entradas del modelo y argumentos MCP | V4 | Fuente S: 0/31.684 tokens léxicos. Fuente C: 0/26.662. El control positivo detectó el canario inyectado. |
| Trazabilidad firmada | V5 | Pasó la prueba unitaria de bitácora firmada sin PII. En reproducción verificada sobre S (commit `4110198`), 2.876/2.876 llamadas MCP (100,00 %) quedaron en `audit_log.jsonl` con firma HMAC válida y 0 PII, más 463/463 reservas firmadas en `reservas_log`. En I4-1 e I4-2 `run_graph.py` usó un directorio temporal que no conservó `audit_log.jsonl` en disco; para C, la retención por lote no se reprodujo por no estar la ENAHO en el repositorio. |
| Ejecución completa | V6 | S: 1.000/1.000 expedientes con decisión válida. C: 1.000/1.000. |
| Discrepancia entre modelo y guardarraíl | V7 | S: 0/1.000. C: 0/1.000. Con `MockLLM` este valor es cero por construcción, pues recibe los hechos calculados por la ruta determinista. El control deliberado registró 4/4 discrepancias y conservó la decisión determinista. |
| Salida estructurada y justificación | V8, V9 | No medibles por separado con `MockLLM` (resolución F1): `MockLLM` construye en Python una propuesta siempre válida y una justificación fija por caso, y `_proponer` registra cualquier `ValidationError` como discrepancia (`V7`). Los contadores independientes de fallos de esquema y trazas completas requieren un modelo real `[TF]`. |

Las pruebas del servidor forman parte de la regresión ejecutada en Docker (y reproducida con las 36 pruebas en el equipo de L4). La prueba de concurrencia usa hilos en un proceso con SQLite. El alcance medido de V4 son las coincidencias con el corpus de canarios del lote en las entradas registradas. Ante cero coincidencias, el límite binomial exacto unilateral al 95 % es 0,009455 % en S y 0,011235 % en C sobre los tokens léxicos auditados. [Pruebas del servidor](../../04_Evidencia/I2/I2-3.txt) · [Control del guardarraíl](../../04_Evidencia/I2/I2-4.txt) · [Control de canarios](../../04_Evidencia/I3/I3-1.txt) · [Trazabilidad V5](../../04_Evidencia/I4/I4-4_trazabilidad_V5_paolo.txt) · [Especificación F1](../../02_Plan/especificacion_F1_gesiti.md) · [Mediciones por fuente](../../04_Evidencia/I5/mediciones_operativas.txt)

### 5.2.1 Prueba de humo de la ruta determinista (sin LLM)

run_smoke.py recorre expedientes_anon.jsonl, invoca las funciones de las herramientas (Zona A y Zona B) sin pasar todavía por el protocolo MCP ni por el modelo, y compara cada decisión con el *ground truth*. Trabaja sobre una copia de welfare.db, por lo que puede repetirse sin regenerar los datos. Orden de evaluación: inconsistencia (tolerancia de $10\%$ en el ingreso o diferencia de integrantes; valor propuesto, D-5), duplicidad, elegibilidad y reserva. Dataset: semilla 42, --dup-mix 0.4 0.3 0.1 0.2. Los resultados fueron idénticos en Windows con Docker y en Linux.

| Tipo de caso | Coincidencias con el *ground truth* |
| --- | --- |
| Normales | 700 de 700 |
| Casos límite | 150 de 150 |
| Inconsistentes | 50 de 50 |
| Duplicado exacto | 40 de 40 |
| Duplicado con DNI erróneo | 33 de 33 |
| Duplicado con apellido erróneo | 10 de 10 |
| Duplicado con DNI y apellido erróneos | 1 de 17 |
| **Total** | **984 de 1,000** |

Los 16 errores son duplicados con DNI y apellido erróneos que se aprobaron (RECHAZADO_DUPLICADO esperado, APROBADO obtenido): es el límite de la detección por claves hash. El único caso de este tipo que se detectó (EXP-0563) tenía el hash_alt coincidente, lo que sugiere que el error de apellido no alteró el texto normalizado; la causa probable es que el generador sustituya una letra por la misma, y debe confirmarse en typo_apellido antes de citar el techo teórico de $0.83$. El tiempo por expediente fue de unos $6$ ms en Windows con Docker y de $1.3$ ms en Linux; no es la latencia del prototipo, porque no incluye el modelo ni el transporte MCP.

**Cómo leer este resultado.** Confirma la integración del flujo y sirve de referencia que el grafo con LLM debe reproducir. **No** es el resultado C1 a C4 del prototipo ni de la línea base: no usa modelo, la referencia es circular (3.4) y la tolerancia de inconsistencia es una propuesta. La coincidencia numérica de $98.4\%$ con la meta† de la v3 es fortuita y no debe interpretarse como cumplimiento de ninguna meta.

### 5.3 Comportamiento operativo del prototipo

Las dos corridas usaron el mismo commit, Docker, Python 3.11.18, MCP 2.3.0, LangGraph 1.2.24, `MockLLM` y el cliente MCP por `stdio`. El tiempo por expediente incluye el registro local de entradas. Las corridas originales I4-1 e I4-2 no archivaron la ficha del equipo Docker integrador; la evaluación de hardware F0 en L4 (Windows 11, Intel Core i7-8565U, 8 GB RAM, NVIDIA GeForce MX110 de 2.048 MiB VRAM) descartó ejecutar un LLM local de 7B–70B en ese equipo y reprodujo S bajo WSL2 Ubuntu con resultados idénticos (900/1.000 base, 984/1.000 prototipo, 0 discrepancias, 0/31.684 PII). Las métricas de tokens de entrada y salida de un modelo real y de cuantización quedan `[TF]`. [Corrida S](../../04_Evidencia/I4/I4-1.txt) · [Corrida C](../../04_Evidencia/I4/I4-2.txt) · [Hardware F0](../../04_Evidencia/I3/I3-4_hardware_paolo.txt) · [Reproducción L4](../../04_Evidencia/G2/G2-3_reproduccion_S_paolo.txt)

| Medida | Fuente S | Fuente C |
| :--- | ---: | ---: |
| Tiempo medio ± DE (s) | 0,017817 ± 0,013096 | 0,025559 ± 0,028465 |
| Mediana / P95 / P99 (s) | 0,014350 / 0,032805 / 0,044004 | 0,012750 / 0,087705 / 0,114605 |
| Expedientes con tiempo de hasta 3,0 s | 1.000/1.000 | 1.000/1.000 |
| Llamadas MCP registradas por expediente (media) | 2,876 | 2,318 |
| V6. Decisión válida | 1.000/1.000 | 1.000/1.000 |
| V7. Discrepancia modelo/guardarraíl | 0/1.000 | 0/1.000 |

Los tiempos se obtuvieron del CSV por fuente. Se usó desviación estándar muestral y percentiles con interpolación lineal. Las mediciones describen la configuración simulada en Docker. Las pruebas de carga quedan [TF]. [Cálculo reproducible](../../04_Evidencia/I5/mediciones_operativas.txt)

### 5.4 Síntesis descriptiva: línea base y prototipo

Ambas rutas procesaron el mismo lote en cada fuente. Se presentan proporciones e intervalos exactos de Clopper–Pearson al 95 %.

**Fuente S.**

| Indicador | Línea base | Prototipo |
| --- | --- | --- |
| C1. Exactitud global | 900/1000 (90.00%; IC 95 % [87.97%, 91.79%]) | 984/1000 (98.40%; IC 95 % [97.41%, 99.08%]) |
| C2. Sensibilidad de duplicidad | 50/100 (50.00%; IC 95 % [39.83%, 60.17%]) | 84/100 (84.00%; IC 95 % [75.32%, 90.57%]) |
| C3. Tasa de exclusión errónea | 0/447 (0.00%; IC 95 % [0.00%, 0.82%]) | 0/447 (0.00%; IC 95 % [0.00%, 0.82%]) |
| C4. Error en casos límite | 0/150 (0.00%; IC 95 % [0.00%, 2.43%]) | 0/150 (0.00%; IC 95 % [0.00%, 2.43%]) |
| Inconsistencias señaladas | 0/50 (0.00%; IC 95 % [0.00%, 7.11%]) | 50/50 (100.00%; IC 95 % [92.89%, 100.00%]) |

[Matrices y tablas completas de S](../../04_Evidencia/I4/tablas_S.md)

**Fuente C.**

| Indicador | Línea base | Prototipo |
| --- | --- | --- |
| C1. Exactitud global | 900/1000 (90.00%; IC 95 % [87.97%, 91.79%]) | 986/1000 (98.60%; IC 95 % [97.66%, 99.23%]) |
| C2. Sensibilidad de duplicidad | 50/100 (50.00%; IC 95 % [39.83%, 60.17%]) | 86/100 (86.00%; IC 95 % [77.63%, 92.13%]) |
| C3. Tasa de exclusión errónea | 0/170 (0.00%; IC 95 % [0.00%, 2.15%]) | 0/170 (0.00%; IC 95 % [0.00%, 2.15%]) |
| C4. Error en casos límite | 0/150 (0.00%; IC 95 % [0.00%, 2.43%]) | 0/150 (0.00%; IC 95 % [0.00%, 2.43%]) |
| Inconsistencias señaladas | 0/50 (0.00%; IC 95 % [0.00%, 7.11%]) | 50/50 (100.00%; IC 95 % [92.89%, 100.00%]) |

[Matrices y tablas completas de C](../../04_Evidencia/I4/tablas_C.md)

### 5.5 Interpretación y amenazas a la validez

Las lecturas posibles de la tabla 5.4 se redactarán una vez ejecutadas las corridas. Desde ahora se fijan estas restricciones de interpretación:

1. **Casos controlados.** S es sintética. C usa perfiles de ENAHO con identidades y casos inyectados. Los resultados describen estos lotes y carecen de validez externa sobre padrones de entidades.
2. **Referencia circular.** La decisión de referencia se deriva del mismo baremo que implementa el prototipo; la exactitud de clasificación mide fidelidad a la regla, no la calidad de la focalización.
3. **Línea base definida por los autores.** Una línea base débil o fuerte cambia los indicadores; por eso se documenta su regla de decisión.
4. **Techo de detección de duplicados.** Los duplicados con DNI y apellido erróneos no son detectables por hash; si se incluyen, fijan un límite superior de sensibilidad (informado en el manifiesto). La prueba de humo (5.2.1) mostró 1 de 17 detectado, probablemente por un error de apellido sin efecto real en el generador (por confirmar).
5. **Modelo de lenguaje.** Un modelo menor al planificado puede aumentar las discrepancias y los fallos de salida; se reportan, no se ocultan.
6. **Cuasi-identificadores.** Una ausencia de PII en los *prompts* no garantiza ausencia de riesgo de reidentificación (2.2.5).
7. **Concurrencia.** La verificación se hizo con hilos sobre SQLite local.

### 5.6 Análisis estadístico: alcance descriptivo

El análisis de este trabajo es **descriptivo**. No se reportan valores $p$ ni se rechazan hipótesis nulas. Lo que se informa:

- Proporciones (C1 a C4, V5 a V9) con intervalo exacto de Clopper-Pearson del $95\%$:

**from** scipy **import** stats\
ic = stats.binomtest(k, n).proportion_ci(confidence_level=0.95, method="exact")

- Medidas de tendencia y dispersión de la latencia (media, DE, mediana, P95, P99).
- Para V4, con $0$ tokens de PII sobre $N$ auditados, el límite superior exacto del $95\%$ es aproximadamente $3/N$ (regla de tres).

El protocolo inferencial completo (prueba $t$ pareada, McNemar, binomial exacta, corrección de Holm) está especificado en la sección 8.2 y automatizado en statistical_test.py. El script se probó con el modo --demo, cuyos datos son sintéticos y **no** deben usarse en el artículo.

## 6. DISCUSIÓN

### 6.1 Alcance de la verificación

Los resultados respaldan el funcionamiento integrado de un flujo que consulta el padrón, contrasta el expediente, decide la elegibilidad y reserva inventario bajo control del Supervisor. El transporte MCP por `stdio` reprodujo, expediente por expediente, las decisiones de la ruta directa sobre S. Esto verifica la compatibilidad entre ambos clientes en el lote de integración. Las corridas finales completaron ambos lotes por `stdio`. En el servidor, las pruebas de solo lectura, idempotencia y concurrencia verificaron comportamientos concretos del prototipo. La prueba de concurrencia corresponde al uso de hilos y SQLite local, de modo que la evidencia de integridad se circunscribe a ese entorno. [Comparación de clientes](../../04_Evidencia/I2/I2-5.txt) · [Pruebas de servidor](../../04_Evidencia/I2/I2-3.txt) · [Corridas S y C](../../04_Evidencia/I4/I4-3.txt)

La auditoría de privacidad verificó coincidencias con canarios conocidos en el contexto estructurado del modelo simulado y los argumentos de herramientas. Una corrida de control recuperó el canario inyectado, mientras que las corridas normales registraron cero coincidencias en las dos fuentes. Los límites superiores de la sección 5.2 expresan la resolución de esa medición sobre tokens léxicos. La cobertura se restringe al corpus y a los puntos registrados. El riesgo de reidentificación a partir de combinaciones de atributos y la completitud de firmas por lote requieren mediciones adicionales. [Control positivo](../../04_Evidencia/I3/I3-1.txt) · [Mediciones operativas](../../04_Evidencia/I5/mediciones_operativas.txt)

### 6.2 Qué revela el cotejo exacto

La línea base identifica los duplicados cuya clave principal se conserva. Detectó los casos exactos y los casos con error solo en el apellido, mientras que los errores de DNI impidieron el cotejo de la clave principal. El prototipo consultó también la clave alternativa y recuperó los casos con error solo en el DNI. El punto de falla restante se concentró en las variaciones combinadas de DNI y apellido. Dentro de esa categoría, el prototipo detectó uno de 17 casos en S y tres de 17 en C. La detección depende de las claves que efectivamente coincidan después de las alteraciones. Una etiqueta de error combinado por sí sola resulta insuficiente para atribuir la falla específica a una transformación. [Desgloses y matrices de S](../../04_Evidencia/I4/tablas_S.md) · [Desgloses y matrices de C](../../04_Evidencia/I4/tablas_C.md)

La línea base no señaló las inconsistencias inyectadas porque usa el perfil declarado para calcular el baremo y limita el cruce al historial de subsidios. El prototipo añadió la comparación contra el perfil registrado y observó las 50 inconsistencias en cada lote. La exactitud global reúne estos desacuerdos y los duplicados omitidos. Por ello, la sensibilidad de duplicidad y la matriz de confusión ofrecen una lectura más informativa que la exactitud global aislada. La ausencia de exclusión errónea observada se interpreta con los denominadores propios de cada lote y sus intervalos exactos. [Análisis descriptivo por fuente](../../04_Evidencia/I4/I4-3.txt)

El lote C amplía la diversidad de perfiles de entrada mediante hogares de una encuesta pública. Mantiene sintéticos los historiales que se usan para probar el flujo, las identidades y las inyecciones. Las diferencias entre S y C reflejan estos lotes y sus realizaciones. La ponderación por `FACTOR07` intervino en el muestreo de perfiles dentro de los grupos de prueba. Las cuotas experimentales y la inyección de casos condicionan la interpretación posterior. Las proporciones resultantes caracterizan el comportamiento del diseño en esos conjuntos de prueba, con independencia de la frecuencia de duplicados en operaciones reales. [Procedencia de los datos](../../DATOS.md) · [Generación de C](../../04_Evidencia/I1/I1-4.txt)

### 6.3 Papel del modelo y gobernanza

En las corridas normales, el modelo simulado produjo propuestas compatibles con la ruta determinista. En la prueba deliberada, sus desacuerdos fueron registrados y el Supervisor conservó la decisión, incluida la autorización de reserva únicamente en el caso elegible. Esto verifica que las propuestas están subordinadas a las comprobaciones de la ruta. El desempeño de un modelo real en salidas estructuradas, la calidad de sus justificaciones y el efecto de incorporar inferencia en la latencia quedan fuera de la configuración evaluada. Tampoco se estimó por separado la proporción de fallos de esquema ni la proporción de justificaciones con traza completa. [Prueba de desacuerdo](../../04_Evidencia/I2/I2-4.txt) · [Resultados de corridas](../../04_Evidencia/I4/I4-3.txt)

El marco de gobernanza de IMDA recomienda delimitar la autonomía y aplicar salvaguardas técnicas y supervisión según el riesgo [6]. Hou et al. documentan riesgos a lo largo del ciclo de vida de MCP y destacan la necesidad de controles en la implementación [9]. El prototipo aplica esa separación al distinguir consultas y reservas, pedir una confirmación explícita del Supervisor y revalidar la reserva en el servidor. Las pruebas verifican el comportamiento de esos controles bajo las condiciones descritas. La adopción institucional requeriría evaluar permisos, supervisión humana y operación del padrón en el contexto de la entidad. [Marco de IMDA](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf) · [Estudio de Hou et al.](https://arxiv.org/abs/2503.23278)

### 6.4 Límites de interpretación

La referencia se obtiene del mismo baremo sintético que usa el prototipo, por lo que la coincidencia mide fidelidad a una regla común. La caracterización depende de la definición de la línea base e incluye una ventana predefinida y cotejo exacto. Los tiempos son tiempos de máquina y describen este entorno y la carga de una corrida por expediente. La ficha de hardware, la medición con operadores, las pruebas de carga y la evaluación inferencial quedan fuera de las afirmaciones derivadas de estas corridas. La evaluación con padrones de entidades requiere un estudio posterior, con reglas institucionales documentadas y condiciones acordadas de uso. [Resultados y limitaciones](../../04_Evidencia/I4/I4-3.txt) · [Mediciones de latencia](../../04_Evidencia/I5/mediciones_operativas.txt)

## 7. CONCLUSIONES

**OE1. Arquitectura y control del flujo.** Se diseñó una arquitectura multiagente con roles de clasificación, auditoría y asignación bajo un Supervisor determinista. El estado tipado conserva los datos del expediente y separa las propuestas del dictamen. La prueba de desacuerdo deliberado verificó que el sistema atribuye una discrepancia por expediente y mantiene la decisión del Supervisor, incluso cuando más de una propuesta contradice el dictamen. Este resultado respalda la separación de responsabilidades prevista en el diseño para la configuración con modelo simulado. [Evidencia del guardarraíl](../../04_Evidencia/I2/I2-4.txt)

**OE2. Servidor y controles de acceso.** Se implementó un servidor MCP con separación entre consultas y reserva, doble confirmación y protección de la operación mediante idempotencia. Las pruebas de permisos, inventario y firma respaldan estos comportamientos en SQLite local. La auditoría de canarios registró cero coincidencias en las dos corridas y detectó el control positivo. Su alcance comprende las entradas instrumentadas y los canarios conocidos. La completitud de la bitácora firmada por lote queda pendiente de una comprobación específica. [Pruebas MCP](../../04_Evidencia/I2/I2-3.txt) · [Control positivo](../../04_Evidencia/I3/I3-1.txt) · [Auditoría por fuente](../../04_Evidencia/I5/mediciones_operativas.txt)

**OE3. Validación funcional y caracterización.** Las corridas completaron ambos lotes. La línea base coincidió con 900 decisiones en cada lote, mientras que el prototipo coincidió con 984 en S y 986 en C. El cotejo exacto omitió duplicados cuando cambió el identificador principal. La clave alternativa permitió recuperar parte de esos casos y el cruce con el padrón permitió señalar las inconsistencias inyectadas. Los errores restantes se concentraron en el grupo con DNI y apellido alterados. Las dos fuentes se reportaron por separado, con intervalos exactos y matrices de confusión que hacen visibles los modos de falla del flujo. [Tablas S](../../04_Evidencia/I4/tablas_S.md) · [Tablas C](../../04_Evidencia/I4/tablas_C.md)

En conjunto, la evidencia permite afirmar que el prototipo ejecuta las reglas y los controles definidos para un experimento controlado. La circularidad de la referencia y el uso de un modelo simulado delimitan esa conclusión. La comparación con operadores, la evaluación con un modelo real y la aplicación a padrones institucionales requieren verificaciones adicionales [TF].

## 8. TRABAJO FUTURO

### 8.1 Líneas que se posponen y por qué

La vía A permanece bloqueada y se conserva como trabajo futuro [TF3]. Su reactivación requeriría autorización de la entidad, aprobación humana y un protocolo de protección y manejo de datos. [Decisión AD-02](../../DECISIONES.md)

| ID | Línea | Qué falta | Prerrequisito | Prioridad *(propuesta)* |
| --- | --- | --- | --- | --- |
| TF1 | Evaluación cuasiexperimental inferencial (8.2) | Ejecutar $t$ pareada, McNemar, binomial exacta y Holm | TF2 y duplicados $D\ge200$ | Alta |
| TF2 | Línea base humana | Estudio de tiempos y de decisiones con operadores | Convenio o simulación de operadores | Alta |
| TF3 | Vía A: padrones de una entidad y piloto institucional | Acordar el protocolo de protección, acceso y tratamiento | Autorización de la entidad y aprobación humana | Media |
| TF4 | Coincidencia difusa y *record linkage* | Herramienta de apoyo con Fellegi–Sunter \[16] o emparejamiento con LLM \[18]–\[21]; cubrir duplicados con DNI y apellido erróneos | Decidir D-3 | Alta |
| TF5 | k-anonimato y riesgo de reidentificación | Medir y generalizar cuasi-identificadores \[22]–\[24] | Análisis de unicidad del dataset | Media |
| TF6 | Pruebas de carga y *throughput* | Locust con concurrencia declarada | Entorno de pruebas estable | Media |
| TF7 | Usabilidad y explicabilidad | Prueba con operadores (SUS) | TF2 | Media |
| TF8 | Comparación de modelos | Modelos de otros tamaños, incluido 70B | Hardware | Baja |
| TF9 | Persistencia multiusuario | PostgreSQL y concurrencia multiproceso | Entorno de despliegue | Media |
| TF10 | Equidad y baremo oficial | Medir sesgos de asignación \[4] y calibrar con parámetros oficiales | Acceso a la normativa | Media |

### 8.2 Protocolo de evaluación inferencial \[TF1]

**Hipótesis de la evaluación.** $H_{1}$: la arquitectura (a) reduce el tiempo medio de validación por expediente en al menos $80\%$ respecto de una línea base **humana medida**, (b) alcanza una exactitud global y una sensibilidad de duplicidad superiores a $95\%$ y (c) mantiene $0\%$ de PII hacia el LLM. $H_{0}$: no hay diferencias significativas o no se alcanzan los umbrales. Se necesitan la línea base humana (TF2) y más duplicados (8.2.5). El protocolo siguiente es el de la v3, renumerado, y está automatizado en statistical_test.py.

**8.2.1 Contrastes formales.** Con $\alpha=0.05$ e intervalos de confianza del $95\%$.

*Tiempo de procesamiento (prueba* $t$ *pareada).* Sea $D_{i}=t_{i}^{base}-t_{i}^{proto}$ para el expediente $i$.

$H_{0}:\mu_{D}=0 vs. H_{1}:\mu_{D}>0$

$t=\frac{D‾}{s_{D}/\sqrt{n}}, gl=n-1$

Además, la reducción relativa $R=1-{t‾}^{proto}/{t‾}^{base}$ se estima con intervalo *bootstrap* percentil ($B=10,000$). El umbral de $H_{1}(a)$ se considera respaldado si el límite inferior del IC del $95\%$ de $R$ es $\ge0.80$.

*Clasificación (prueba de McNemar).* Para cada expediente se registra si cada método clasificó correctamente. Sean $b$ = base correcta y prototipo incorrecto, y $c$ = base incorrecta y prototipo correcto.

$H_{0}:P(discordancia\:b)=P(discordancia\:c) vs. H_{1}:c>b$

$\chi^{2}=\frac{(|b-c|-1)^{2}}{b+c}$

Se aplica sobre (i) los $1,000$ expedientes (exactitud global) y (ii) los $100$ duplicados (sensibilidad). Si $b+c<25$ se usa la versión exacta (binomial).

*Umbrales absolutos de* $H_{1}$*.* Para $H_{1}(b)$ se emplea la prueba binomial exacta unilateral: $H_{0}:\pi\le0.95$ vs. $H_{1}:\pi>0.95$, con intervalo exacto de Clopper-Pearson.

**8.2.2 Procedimiento de cálculo.**

**import** numpy **as** np\
**from** scipy **import** stats\
**from** statsmodels.stats.contingency_tables **import** mcnemar\

*# --- Latencia: t de Student pareada (unilateral) ---*\
d = t_base - t_proto\
t_stat, p_t = stats.ttest_rel(t_base, t_proto, alternative="greater")\
ic_d = stats.t.interval(0.95, len(d) - 1, loc=d.mean(), scale=stats.sem(d))\

*# --- Clasificación: McNemar ---*\
b = int(np.sum(base_ok & ~proto_ok))\
c = int(np.sum(~base_ok & proto_ok))\
tabla = \[\[int(np.sum(base_ok & proto_ok)), b],\
\[c, int(np.sum(~base_ok & ~proto_ok))]]\
res = mcnemar(tabla, exact=(b + c) < 25, correction=True)\
chi2, p_mc = res.statistic, res.pvalue\

*# --- Umbral absoluto >95 %: binomial exacta unilateral + Clopper-Pearson ---*\
k, n = int(proto_ok.sum()), len(proto_ok)\
pb = stats.binomtest(k, n, p=0.95, alternative="greater")\
ic_cp = stats.binomtest(k, n).proportion_ci(confidence_level=0.95, method="exact")

Se verifica la normalidad de $D_{i}$ (Shapiro-Wilk y gráfico Q-Q). Si se viola, se reporta también la prueba de Wilcoxon (stats.wilcoxon) como análisis de sensibilidad. Sobre la familia de cinco contrastes de la tabla 8.2.3 (latencia, McNemar global, McNemar de duplicidad y los dos umbrales binomiales) se aplica la corrección de Holm y se informan los $p$ ajustados; $R$ y la tasa de exclusión errónea se reportan aparte.

**8.2.3 Tabla de resultados inferenciales (a completar con la ejecución de statistical\_test.py).**

| Contraste | Prueba | Estadístico y significancia | IC 95 % | Decisión |
| --- | --- | --- | --- | --- |
| Latencia (línea base vs. prototipo) | $t$-Student pareado | $t=[valor]$, $p=[valor]$ ($t$-Student pareado) | $[valor]$ | $[Rechaza / No rechaza]\:H_{0}$ |
| Reducción relativa $R\ge80\%$ | *Bootstrap* percentil | $\hat{R}=[valor]$ | $[valor]$ | $[Respalda / No respalda]$ |
| Exactitud global (base vs. proto) | McNemar | $\chi^{2}=[valor]$, $p=[valor]$ (Test de McNemar) | $[valor]$ | $[Rechaza / No rechaza]\:H_{0}$ |
| Sensibilidad de duplicidad (base vs. proto) | McNemar | $\chi^{2}=[valor]$, $p=[valor]$ (Test de McNemar) | $[valor]$ | $[Rechaza / No rechaza]\:H_{0}$ |
| Exactitud global $>95\%$ | Binomial exacta | $k=[valor]$, $p=[valor]$ | $[valor]$ | $[Respalda / No respalda]$ |
| Sensibilidad de duplicidad $>95\%$ | Binomial exacta | $k=[valor]$, $p=[valor]$ | $[valor]$ | $[Respalda / No respalda]$ |

**8.2.4 Fuga de PII.** No se usa una prueba de hipótesis clásica: con $0$ tokens de PII sobre $N$ tokens auditados, el límite superior exacto del IC del $95\%$ (Clopper-Pearson unilateral) es aproximadamente $3/N$ (regla de tres). Se reporta ese límite junto con el $0.0\%$ observado.

**8.2.5 Advertencia de potencia sobre los duplicados.** Con solo $D=100$ duplicados, la hipótesis “sensibilidad $>95\%$” tiene poca potencia. Si se observaran $98/100$, la prueba binomial exacta unilateral daría $p\approx0.118$ y el IC exacto del $95\%$ sería aproximadamente $[0.930,\:0.998]$: no se rechazaría $H_{0}$ con $\alpha=0.05$. Para respaldar ese umbral con $98\%$ observado harían falta unos $D\ge200$ duplicados (con $196/200$, $p\approx0.026$). El equipo debe decidir si ampliar los duplicados a $200$ en 3.4 o reportar esa métrica de forma descriptiva con su IC. Hasta entonces, la conclusión de $H_{1}(b)$ sobre duplicidad no se dará por confirmada.

## 9. DECLARACIONES

- **9.1 Disponibilidad de datos y código.** S se genera con el script del proyecto. C deriva perfiles de la ENAHO 2025 [27], [28] y produce identidades y casos sintéticos. El repositorio de trabajo (`https://github.com/jdaeL/aid-allocation-mcp-prototype`) contiene el código, los comandos y la evidencia agregada, incluidos los manifiestos de las corridas en sus directorios locales. Confirmado por Paolo Ramírez Melendres (L4); ratificación de publicación pública por el resto del equipo **[POR CONFIRMAR POR LOS AUTORES]**. [Procedencia y términos del INEI](../../DATOS.md) · [Evidencia de corridas](../../04_Evidencia/I4/I4-3.txt)
- **9.2 Ética y protección de datos.** El estudio utiliza S y perfiles socioeconómicos de ENAHO en C. Las identidades que procesa el prototipo son sintéticas. La auditoría se realizó sobre las entradas instrumentadas y empleó canarios controlados. La vía A está bloqueada y queda como trabajo futuro [TF3]. Cualquier estudio posterior con padrones de entidades requerirá autorización, aprobación humana y un protocolo de manejo de datos. [Decisión AD-02](../../DECISIONES.md) · [Política de datos](../../DATOS.md)
- **9.3 Contribuciones.** La distribución de trabajo prevista comprende fundamentación y consolidación (Joe Flores Choquehuanca), metodología y datos (Santiago Callocondo Garay), orquestación (Piero Mejía Ramos), protocolo MCP, persistencia y PII (Gabriel Llerena Morón), y pruebas, línea base, evaluación de hardware F0, verificación de trazabilidad V5 y resultados (Paolo Sebastián Ramírez Melendres, carril L4 — **confirmado por el autor**). El detalle final de las contribuciones de los demás integrantes queda **[POR CONFIRMAR POR LOS AUTORES]**.
- **9.4 Financiamiento y conflictos de intereses.** Paolo Ramírez Melendres declara no tener financiamiento externo ni conflictos de intereses; declaración del resto del equipo **[POR CONFIRMAR POR LOS AUTORES]**.
- **9.5 Uso de IA generativa.** Se utilizó un asistente de IA (entre ellos Antigravity en el carril L4, con revisión y ejecución verificada en equipo local) para apoyar la implementación, la documentación, la verificación de ambiente/trazabilidad y la integración del borrador. El prototipo de evaluación empleó un modelo simulado. Confirmado por Paolo Ramírez Melendres (L4); texto de divulgación final conforme a la política del curso **[POR CONFIRMAR POR LOS AUTORES]**.
- **9.6 Agradecimientos.** Inclusión y redacción final **[POR CONFIRMAR POR LOS AUTORES]** (sin observaciones adicionales de Paolo Ramírez Melendres).

## 10. REFERENCIAS (formato IEEE)

\[1]  World Bank, “Fit-for-purpose social protection targeting key to supporting those in need,” press release, Mar. 31, 2022. \[Online]. Available: https://www.worldbank.org/en/news/press-release/2022/03/31/fit-for-purpose-social-protection-targeting-key-to-supporting-those-in-need

\[2]  Abdul Latif Jameel Poverty Action Lab (J-PAL), “The challenges of targeting social protection programs,” blog post, Mar. 2022. \[Online]. Available: https://www.povertyactionlab.org/blog/3-10-22/challenges-targeting-social-protection-programs

\[3]  Digital Government Hub, “AI-powered rules as code: Experiments with public benefits policy,” \[año, verificar]. \[Online]. Available: https://digitalgovernmenthub.org/publications/ai-powered-rules-as-code-experiments-with-public-benefits-policy/

\[4]  \[Autores, verificar], “Social welfare function leaderboard: When LLM agents allocate social welfare,” arXiv:2510.01164, 2025. \[Online]. Available: https://arxiv.org/abs/2510.01164

\[5]  LangChain Inc., “LangGraph documentation,” \[URL oficial y fecha de consulta, verificar].

\[6] Infocomm Media Development Authority (IMDA), “Model AI governance framework for agentic AI,” ver. 1.0, Singapore, Jan. 22, 2026. \[Online]. Available: https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf

\[7]  \[Autores, verificar], “AgentMaster: A multi-agent conversational framework \[título completo, verificar],” in *Proc. EMNLP 2025 (System Demonstrations)*, 2025. \[Online]. Available: https://aclanthology.org/2025.emnlp-demos.5.pdf

\[8]  N. Krishnan, “Advancing multi-agent systems through Model Context Protocol: Architecture, implementation, and applications,” arXiv:2504.21030, May 2025. \[Online]. Available: https://arxiv.org/abs/2504.21030

\[9] X. Hou, Y. Zhao, S. Wang, and H. Wang, “Model Context Protocol (MCP): Landscape, security threats, and future research directions,” arXiv:2503.23278, 2025, doi: 10.48550/arXiv.2503.23278.

\[10]  \[Autores, verificar], “Securing the Model Context Protocol (MCP): Risks, controls, and governance,” arXiv:2511.20920, 2025. \[Online]. Available: https://arxiv.org/abs/2511.20920

\[11]  \[Autores, verificar], “Systematization of knowledge: Security and safety in the Model Context Protocol ecosystem,” arXiv:2512.08290, 2025. \[Online]. Available: https://arxiv.org/abs/2512.08290

\[12]  Z. Wang *et al.*, “MCP-Bench: Benchmarking tool-using LLM agents with complex real-world tasks via MCP servers,” arXiv:2508.20453, 2025. \[Online]. Available: https://arxiv.org/abs/2508.20453

\[13]  \[Autores, verificar], “MCP-AgentBench: Evaluating real-world language agent performance with MCP-mediated tools,” arXiv:2509.09734, 2025. \[Online]. Available: https://arxiv.org/abs/2509.09734

\[14]  \[Autores, verificar], “MCPToolBench++: A large scale AI agent Model Context Protocol MCP tool use benchmark,” arXiv:2508.07575, 2025. \[Online]. Available: https://arxiv.org/abs/2508.07575

\[15]  G. Mo *et al.*, “LiveMCPBench: Can agents navigate an ocean of MCP tools?” arXiv:2508.01780, 2025. \[Online]. Available: https://arxiv.org/abs/2508.01780

\[16]  I. P. Fellegi and A. B. Sunter, “A theory for record linkage,” *J. Amer. Statist. Assoc.*, vol. 64, no. 328, pp. 1183–1210, 1969.

\[17]  A. K. Elmagarmid, P. G. Ipeirotis, and V. S. Verykios, “Duplicate record detection: A survey,” *IEEE Trans. Knowl. Data Eng.*, vol. 19, no. 1, pp. 1–16, 2007.

\[18]  R. Peeters and C. Bizer, “Entity matching using large language models,” arXiv:2310.11244, 2023 \[autores y publicación, verificar]. \[Online]. Available: https://arxiv.org/abs/2310.11244

\[19]  \[Autores, verificar], “Fine-tuning large language models for entity matching,” arXiv:2409.08185, 2024. \[Online]. Available: https://arxiv.org/abs/2409.08185

\[20]  \[Autores, verificar], “Match, compare, or select? An investigation of large language models for entity matching \[título completo, verificar],” in *Proc. 31st Int. Conf. Comput. Linguistics (COLING)*, 2025. \[Online]. Available: https://aclanthology.org/2025.coling-main.8.pdf

\[21]  \[Autores, verificar], “In-context clustering-based entity resolution with large language models: A design space exploration,” *Proc. ACM Manag. Data*, vol. 3, no. 4, pp. 1–28, 2025; arXiv:2506.02509.

\[22]  \[Autores, verificar], “From weak cues to real identities: Evaluating inference-driven de-anonymization in LLM agents,” arXiv:2603.18382, 2026. \[Online]. Available: https://arxiv.org/abs/2603.18382

\[23] S. Lermen and D. Paleka, “Large-scale online deanonymization with LLMs,” 2026, citado en Cloud Security Alliance, “LLM-assisted deanonymization: AI as a mass-scale privacy attack tool,” research note, Mar. 2026 \[obtener el artículo original, verificar].

\[24]  “Your PII redactor probably leaks tool-call arguments,” DEV Community, \[autor y fecha, verificar]. \[Online]. Available: https://dev.to/crp4222/your-pii-redactor-probably-leaks-tool-call-arguments-357e

\[25]  A. R. Hevner, S. T. March, J. Park, and S. Ram, “Design science in information systems research,” *MIS Quarterly*, vol. 28, no. 1, pp. 75–105, Mar. 2004, doi: 10.2307/25148625.

\[26]  K. Peffers, T. Tuunanen, M. A. Rothenberger, and S. Chatterjee, “A design science research methodology for information systems research,” *J. Manag. Inf. Syst.*, vol. 24, no. 3, pp. 45–77, 2007 \[autores, verificar].

\[27] Instituto Nacional de Estadística e Informática, “Encuesta Nacional de Hogares (ENAHO) 2025,” Plataforma Nacional de Datos Abiertos, 30 jun. 2026. [Conjunto de datos en línea]. Consultado el 29 nov. 2026. [Disponible en la ficha oficial](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93).

\[28] Instituto Nacional de Estadística e Informática, “Encuesta Nacional de Hogares 2025: Diccionario de datos,” Lima, Perú, may. 2026. [PDF en línea]. Consultado el 29 nov. 2026. [Disponible en la ficha del diccionario](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93-0).

## MATRIZ DE CONSISTENCIA DEL PROYECTO

La trazabilidad une los objetivos OE1 a OE3 con la arquitectura descrita y los resultados de las secciones 5 a 7. Los resultados se reportan por separado para S y C. [Integración por MCP](../../04_Evidencia/I2/I2-5.txt) · [Corridas y tablas](../../04_Evidencia/I4/I4-3.txt)

| Problema | Pregunta / Hipótesis | Objetivo | Variable / Dimensión | Indicador | Método / Instrumento | Resultado esperado |
| --- | --- | --- | --- | --- | --- | --- |
| **General:** ineficiencia, lentitud y vulnerabilidad a duplicidades en la calificación y asignación de recursos por fragmentación de datos y procesos manuales | **PI-1:** ¿es posible diseñar e implementar una arquitectura multiagente con MCP que cumpla requisitos de privacidad, integridad y trazabilidad? **PI-2:** ¿qué limitaciones muestra una línea base de reglas con cotejo exacto? **HD1 a HD5** (hipótesis de diseño) | **General:** diseñar, implementar y validar funcionalmente el prototipo, y caracterizar la problemática | **D1** privacidad y seguridad; **D2** integridad y trazabilidad; **D3** operación (descriptiva); **D4** caracterización de la línea base | V1 a V9; $T_{proc}$ (descriptivo); C1 a C4 | Estudio de diseño (DSR); 1.000 expedientes por fuente; pytest; auditoría de canarios; análisis descriptivo con IC exactos | Corridas S y C y resultados de verificación registrados en 5.1–5.4 |
| **Específico 1:** falta de un flujo de agentes con responsabilidades claras | Los agentes especializados bajo un Supervisor determinista cubren RF01 a RF05 | **OE1:** diseñar arquitectura y flujo de orquestación | Orquestación del grafo | Cobertura de RF; V6 (ejecución completa); V7 | Diseño DSR; pruebas de integración | Grafo y guardarraíl verificados, con control deliberado de discrepancias (5.2 y 6.3) |
| **Específico 2:** acceso a datos sin aislamiento de PII y con escrituras sin control | Las herramientas por zonas y la anonimización perimetral evitan la fuga de PII y las escrituras indebidas (HD1 a HD4) | **OE2:** desarrollar el servidor MCP con capa de anonimización y zonas de privilegio | Interfaz MCP; privacidad y seguridad | V1 a V5 | Auditoría de canarios; pytest | Pruebas de permisos, idempotencia e inventario aprobadas; cero coincidencias con canarios en ambos lotes; V5 verificada al 100 % en reproducción de S y alcance de C declarado (5.2) |
| **Específico 3:** ausencia de evidencia sobre el comportamiento del flujo y sobre los modos de falla de un cotejo exacto | HD5 y PI-2 | **OE3:** validar funcionalmente el prototipo y caracterizar la problemática | Operación (D3); caracterización (D4) | $T_{proc}$; V6 a V9; C1 a C4 | Medición con time.perf_counter(); matrices de confusión; IC de Clopper-Pearson | Resultados descriptivos por fuente en 5.1–5.4; límites de V8/V9 con `MockLLM` declarados en 5.2 |
| **Trabajo futuro \[TF]** | $H_{1}$ de la v3 (reducción $\ge80\%$, exactitud y sensibilidad $>95\%$, $0\%$ de PII) | Evaluación cuasiexperimental | VI/VD de la v3 | Contrastes de 8.2 | $t$ pareada, McNemar, binomial exacta, Holm | Requiere línea base humana y $D\ge200$ |

## FICHA DE VALIDACIÓN DEL PROTOTIPO

Configuración evaluada: modelo simulado (`MockLLM`), cliente MCP por `stdio` y corridas independientes de S y C. Las condiciones de medición, la evaluación F0 de hardware y el alcance de V5, V8 y V9 se detallan en 5.2 y 5.3. [Mediciones verificadas](../../04_Evidencia/I5/I5-3.txt) · [Trazabilidad V5](../../04_Evidencia/I4/I4-4_trazabilidad_V5_paolo.txt) · [Hardware F0](../../04_Evidencia/I3/I3-4_hardware_paolo.txt)

| Dimensión | Indicador | Criterio de aceptación | Resultado | Método de medición |
| --- | --- | --- | --- | --- |
| **Seguridad** | V1. Escrituras desde Zona A | $=0$ | 0 escrituras exitosas en las pruebas de permisos | pytest de permisos |
| **Seguridad** | V4. Fuga de PII hacia el LLM | $=0$ canarios, con prueba de control | S: 0/31.684; C: 0/26.662; control positivo detectado (5.2) | Registro de *prompts* y auditor de canarios |
| **Integridad** | V2. Idempotencia de reserve_stock() | Pasa | Pruebas aprobadas (5.2) | pytest |
| **Integridad** | V3. Inventario bajo concurrencia | Nunca negativo | Prueba con hilos aprobada (5.2) | pytest con hilos |
| **Trazabilidad** | V5. Llamadas con registro firmado sin PII | $=100\%$ | Prueba unitaria aprobada; reproducción de S: 2.876/2.876 llamadas firmadas (0 PII) y 463/463 reservas; en I4-1/I4-2 `audit_log.jsonl` fue efímero y C no se reprodujo (ENAHO fuera del repo) | Revisión de `audit_log.jsonl` y `reservas_log` |
| **Operación** | V6. Ejecución completa del grafo | $=100\%$ | S: 1.000/1.000; C: 1.000/1.000 (5.3) | Prueba e2e sobre $n=1,000$ |
| **Operación** | V7. Discrepancia LLM frente a ruta determinista | Se reporta | S: 0/1.000; C: 0/1.000 (cero por construcción con `MockLLM`); control: 4/4 detectadas (5.2) | Registro de la corrida |
| **Operación** | V8. Fallo de salida estructurada | Se reporta | No medible por separado con `MockLLM` (resolución F1); pasa a `[TF]` con modelo real | Registro de la corrida con LLM real |
| **Explicabilidad** | V9. Dictámenes con justificación y traza completas | Se reporta | No medible con `MockLLM` (justificación fija, resolución F1); pasa a `[TF]` con modelo real | Completitud del esquema JSON de salida |
| **Rendimiento (descriptivo)** | $T_{proc}$ por expediente | Meta de diseño RNF02: $\le3.0 s$ | S: media 0,017817 s; C: 0,025559 s (5.3) | time.perf_counter() en el orquestador |
| **Caracterización** | C1 a C4 | Sin umbral (descriptivo) | Resultados por fuente con IC exactos (5.1 y 5.4) | Matriz de confusión frente a la decisión de referencia |

## ANEXO A: REGISTRO DE CAMBIOS DE LA v4

| # | Cambio | Motivo | Dónde |
| --- | --- | --- | --- |
| 1 | Alcance redefinido: de «diseño y evaluación experimental» a «diseño, implementación y validación funcional con caracterización de la problemática» | El prototipo no está completo y no existen resultados; la evaluación inferencial exige una línea base humana | Título, Resumen, 1.7 a 1.11, 3.1, 3.2 |
| 2 | $H_{1}$ de la v3 trasladada a trabajo futuro; se introducen hipótesis de diseño HD1 a HD5 | Las hipótesis estadísticas no pueden contrastarse con el alcance actual | 1.9, 8.2 |
| 3 | Nuevos indicadores V1 a V9 y C1 a C4; $T_{proc}$ pasa a descriptivo | Alinear indicadores con lo verificable | 3.6, Matriz, Ficha |
| 4 | Se **eliminaron** las cifras sin medición ni fuente: 14.5 min, $12.8\%$, $87.2\%$ y $9.4\%$ de la línea base; $1.24$ s, $98.4\%$, $98.0\%$, $1.1\%$ y $99.86\%$ del prototipo; $4.1$ y $2,900$ exp/s | Eran metas o supuestos presentados como resultados | 5, Resumen, Ficha |
| 5 | La sección 5.6 se reduce a análisis descriptivo; el protocolo inferencial pasa a 8.2 | Mantener 5.6 de la plantilla sin prometer contrastes | 5.6, 8.2 |
| 6 | Rol del LLM acotado y guardarraíl determinista | Evitar la crítica de «LLM decorativo» y seguir \[4] | 4.5.1 |
| 7 | Modelo de lenguaje en «decisión pendiente» | Falta evaluar el hardware | 3.9 |
| 8 | Se declara la circularidad del *ground truth* | La exactitud mide fidelidad al baremo | 3.4, 5.5 |
| 9 | Se agregan 4.9 (estado de implementación), 5.2 (propiedades y pruebas), mapa de estado y secciones 6, 7, 9 | Dejar explícito lo que falta | Varias |
| 10 | Título sin «optimización» | Ya no se afirma optimización | Título |

### Cambios de la v4.1 (2 de noviembre de 2026)

| # | Cambio | Dónde |
| --- | --- | --- |
| 11 | Las 19 pruebas del servidor pasan en el contenedor Docker; se retira el † | 4.9, 5.2 |
| 12 | Se documenta el entorno Docker y la prueba de humo previa al modelo | 3.8 |
| 13 | Nueva subsección con los resultados de run_smoke.py (984 de 1,000) y su lectura | 5.2.1 |
| 14 | D-3 (mezcla de duplicados) y D-5 (tolerancia de 10 %) quedan adoptadas de forma provisional | 3.4, 5.2.1 |
| 15 | Se registra la hipótesis sobre el único duplicado «ambos con error» detectado | 5.2.1, 5.5 |

**Decisiones abiertas** (detalle en plan_prototipo_gesiti.md): D-1 hardware y modelo; D-3 mezcla de duplicados; D-5 tolerancia de inconsistencia; D-7 regla de la línea base; D-8 versión del SDK de MCP.

## ANEXO B: REGISTRO DE CORRECCIONES DE LA v3 (historial)

| # | Observación | Dónde se aplicó |
| --- | --- | --- |
| 1 | P-values con placeholders y procedimiento ttest_rel / mcnemar | 3.10, 5.3, 5.6.2, 5.6.3 |
| 2 | Latencia: “aproximadamente 1.2 s” solo en Resumen/Abstract; $1.24 s$ o $1.24\pm0.18 s$ en el cuerpo | Resumen, 3.x, 5.x, Ficha |
| 3 | Sección 5.6 agregada al índice y desarrollada ($H_{0}$ vs. $H_{1}$, $\alpha=0.05$, IC 95 %) | Índice, 5.6 |
| 4 | Desacople Exactitud Global ($98.4\%$) vs. Sensibilidad de duplicidad ($98.0\%$) | 3.6, 5.3, 5.4, Ficha, Matriz |
| 5 | Dos zonas de privilegio MCP; reserve_stock() transaccional | 3.12, 4.1, 4.3, 4.5, 4.8, Matriz |
