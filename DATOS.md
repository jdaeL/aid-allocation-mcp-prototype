# DATOS — Fuentes, transparencia y política

## 1. Fuentes
| Fuente | Qué es | Real | Sintético | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **S** | `generate_dataset.py` (semilla 42) | Nada | Todo | Existe y verificado |
| **C** | Hogares de la **ENAHO** (INEI) como perfiles; identidad, duplicados e inconsistencias inyectados | Perfil socioeconómico del hogar | Identidad, duplicados, inconsistencias, decisión de referencia | **Lote generado (I1-4)** |
| **D** *(opcional)* | Muestra desidentificada del **CadÚnico** (Brasil) | Registro administrativo real, de otro país | Igual que C | Solo si la descarga está confirmada el martes 1 dic |
| **A** | Muestra real de una entidad, anonimizada en origen | Todo | Nada | **Bloqueada: trabajo futuro** |

**Ninguna fuente pública trae duplicados reales ni decisión correcta etiquetada.** La decisión de referencia sale del baremo sintético, que es el mismo que usa el prototipo (referencia circular, se declara).

## 2. Tabla de transparencia (va en el informe, sección 3.4)
| Fuente | n | Origen | Real | Sintético | Métricas |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S | 1,000 | `generate_dataset.py` | Nada | Todo | C1 a C4, V1 a V9 |
| C | 1.000 expedientes ([I1-4](04_Evidencia/I1/I1-4.txt)) | ENAHO 2025 | Perfil del hogar | Identidad e inyecciones | C1 a C4 con salvedades |
| D | [si procede] | CadÚnico [año] | Registro administrativo | Identidad e inyecciones | C1 a C4 con salvedades |

## 3. Mapeo al esquema del prototipo
| Campo del prototipo | ENAHO | Qué se sintetiza |
| :--- | :--- | :--- |
| `ingreso_mensual_estimado` | Ingreso del hogar (sumaria) *(verificar variable, unidad y periodo)* | Conversión a mensual |
| `carga_familiar` | Miembros del hogar | — |
| `discapacidad_flag` | Al menos un miembro con limitación permanente autorreportada | — |
| `zona_geografica` | Departamento descriptivo derivado de UBIGEO | Asignación aleatoria de `Sector_*` con semilla 42, independiente del departamento |
| `padron_historico` | Solo se usa la participación alimentaria para el padrón y el pool de duplicados | Fechas dentro o fuera de la ventana de 6 meses |
| `hash_id`, `hash_alt` | No existen identificadores | Identidad sintética (DNI, apellido, nacimiento) |
| Duplicados, inconsistencias, decisión | No existen | Se inyectan igual que en S |

## 4. Procedencia, términos de uso y citas

### ENAHO 2025 — Registro de descarga (I1-1)

- **Fuente:** INEI, ENAHO 2025, [ficha oficial de la Plataforma Nacional de Datos Abiertos](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93).
- **Fecha:** descarga reportada e inspeccionada el 29 de noviembre de 2026 (America/Lima).
- **Ubicación local:** `03_Datos_publicos/enaho/2025/`.
- **`2025.zip`:** [recurso de datos completos](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93-2). El índice del ZIP contiene los módulos 01–05, 07–13, 15–18, 22–28, 34, 37, 77–78, 84–85, 1825 y 2081–2082, cada uno en un ZIP interno. Inventario comprobado sin extraer ni leer registros.
- **`Enaho01-2025-100.csv`:** [recurso de muestra](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93-1). Presencia comprobada.
- **H1:** confirmación humana de los términos de uso recibida en la conversación del proyecto el 29 de noviembre de 2026.
- **Diccionario:** `20_Diccionario_2025.pdf`, presente junto al ZIP. El módulo 34 incluye la documentación específica `Sumaria_2025.pdf`.
- **Publicación y licencia:** la ficha oficial indica lanzamiento el 30 de junio de 2026 y declara la Open Data Commons Open Database License (ODbL). El año de la encuesta es 2025. [Ficha oficial](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93).
- **Recursos utilizados en C:** del ZIP completo se usaron Sumaria (ZIP 34), Miembros del hogar (ZIP 02, cuestionario 200), Salud (ZIP 04, cuestionario 400) y Programas Sociales (ZIP 37, archivo del cuestionario 700). El CSV de muestra se conserva como recurso de inspección.

### Referencias IEEE (I1-5)

Los números son locales a esta sección y se ajustarán al orden de citación del artículo.

[1] Instituto Nacional de Estadística e Informática, “Encuesta Nacional de Hogares (ENAHO) 2025,” Plataforma Nacional de Datos Abiertos, 30 jun. 2026. [Conjunto de datos en línea]. Consultado el 29 nov. 2026. [Disponible en la ficha oficial](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93).

[2] Instituto Nacional de Estadística e Informática, “Encuesta Nacional de Hogares 2025: Diccionario de datos,” Lima, Perú, may. 2026. [PDF en línea]. Consultado el 29 nov. 2026. [Disponible en la ficha del diccionario](https://www.datosabiertos.gob.pe/dataset/encuesta-nacional-de-hogares-enaho-2025-instituto-nacional-de-estad%C3%ADstica-e-inform%C3%A1tica-%E2%80%93-0).

### Mapeo ENAHO 2025 (I1-2, aprobado en H2)

| Campo | Fuente y transformación propuesta | Referencia |
| :--- | :--- | :--- |
| `ingreso_mensual` | Sumaria, módulo 34: `INGHOG2D / 12`, ingreso neto total anual del hogar. | Sumaria, pp. 19 y 24 |
| `integrantes` | Sumaria: `MIEPERHO`, total de miembros. El módulo 200 permite identificar miembros con `P204` para el cruce con Salud. | Sumaria, pp. 2 y 21; diccionario, pp. 29–30 |
| `discapacidad` | Al menos un miembro con limitación permanente autorreportada. Salud (400): 1 si algún miembro responde sí en `P401H1`–`P401H6`; 0 si todos los miembros tienen seis respuestas negativas; faltante si no puede determinarse. Reportar prevalencia entre hogares con dato válido. | Diccionario, pp. 120–122 |
| `departamento` y `peso` | Derivar el departamento de los dos primeros dígitos de `UBIGEO`. Usar `FACTOR07` como peso anual de muestreo. | Diccionario, p. 7; Sumaria, pp. 2 y 24 |
| `participa_ayuda_alimentaria` | Opciones `P701$01`–`P701$10` del módulo 700 (ZIP 37), ayuda reportada en los últimos tres meses. Es la única variable de participación usada en duplicados y padrón; si falta, el hogar no entra al pool de duplicados. | Diccionario, pp. 77–78 |
| `participa_otro_programa` | Opciones `P710$*` del módulo 700 (ZIP 37), programas no alimentarios reportados en los últimos tres años. Campo descriptivo. | Diccionario, pp. 78–80 |

Cruzar por `CONGLOME`, `VIVIENDA` y `HOGAR`, añadiendo `CODPERSO` para unir los módulos de personas. Conservar ceros a la izquierda. Generar `perfil_id` interno y exportar únicamente los campos de `perfiles_real.csv`, sin las claves originales del cruce.

Conservar faltantes en `perfiles_real.csv`, sin imputación. Excluir del marco de muestreo los hogares con faltantes en ingreso, integrantes o discapacidad e informar cantidad y porcentaje sobre el total de hogares. Muestrear con `FACTOR07`, sin reemplazo y con semilla 42. En los expedientes del prototipo, asignar `Sector_*` al azar con semilla 42 y declarar que esa asignación es sintética.

El diagnóstico previo a I1-3 aplica el baremo sintético del prototipo a los hogares con datos completos. La banda de límite incluye ambos extremos de ±0.03 respecto del umbral; fuera de la banda, las categorías son no elegible por debajo y elegible por encima. El responsable confirmó el conteo antes de construir perfiles. Véase [la evidencia del diagnóstico](04_Evidencia/I1/I1-2.txt).

I1-3 genera `perfiles_real.csv` y `resumen_perfiles.json` en `03_Datos_publicos/enaho/2025/`. Para ambas columnas de participación, la opción explícita «No recibió» se registra como 0. En el resto de hogares, una selección afirmativa se registra como 1, todas las opciones de beneficio en 0 como 0, y los casos indeterminados se conservan vacíos. El resumen registra los faltantes por campo, las exclusiones del marco, la prevalencia de discapacidad y el conteo por banda. Véase [la ejecución verificada](04_Evidencia/I1/I1-3.txt).

I1-4 consume ese CSV con `generate_dataset.py --perfiles-csv`. Asigna primero los duplicados, luego los casos de subsidio cerrado, los casos límite y los demás casos. Cada selección usa `FACTOR07` entre los perfiles aún disponibles en su estrato. Los duplicados se seleccionan por encima de la banda y los casos de subsidio cerrado fuera de ella. Ambos requieren participación alimentaria afirmativa. El padrón de ruido sigue siendo sintético. El manifiesto de C registra el año y los filtros. Véase [la ejecución de I1-4](04_Evidencia/I1/I1-4.txt).

- CadÚnico: disponibilidad actual de la muestra y licencia: [pendiente].

## 5. Política
1. No hay datos personales reales en el proyecto. Los archivos de ENAHO/CadÚnico son anónimos y se guardan en `03_Datos_publicos/` (no versionar los crudos si pesan).
2. Todo resultado se reporta **por fuente**, nunca mezclado.
3. Los perfiles reales no se usan para inferir nada sobre personas; solo como distribución de entrada.
4. La vía A (entidad) está bloqueada: si algún día se retoma, aplica el protocolo de `06_Docente_Entidades/paquete_via_A_gesiti.md` y la regla de no usar IA en la nube con datos reales.
