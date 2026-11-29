# DATOS — Fuentes, transparencia y política

## 1. Fuentes
| Fuente | Qué es | Real | Sintético | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **S** | `generate_dataset.py` (semilla 42) | Nada | Todo | Existe y verificado |
| **C** | Hogares de la **ENAHO** (INEI) como perfiles; identidad, duplicados e inconsistencias inyectados | Perfil socioeconómico del hogar | Identidad, duplicados, inconsistencias, decisión de referencia | **Por construir (I1)** |
| **D** *(opcional)* | Muestra desidentificada del **CadÚnico** (Brasil) | Registro administrativo real, de otro país | Igual que C | Solo si la descarga está confirmada el martes 1 dic |
| **A** | Muestra real de una entidad, anonimizada en origen | Todo | Nada | **Bloqueada: trabajo futuro** |

**Ninguna fuente pública trae duplicados reales ni decisión correcta etiquetada.** La decisión de referencia sale del baremo sintético, que es el mismo que usa el prototipo (referencia circular, se declara).

## 2. Tabla de transparencia (va en el informe, sección 3.4)
| Fuente | n | Origen | Real | Sintético | Métricas |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S | 1,000 | `generate_dataset.py` | Nada | Todo | C1 a C4, V1 a V9 |
| C | [definir en I1] | ENAHO [año] | Perfil del hogar | Identidad e inyecciones | C1 a C4 con salvedades |
| D | [si procede] | CadÚnico [año] | Registro administrativo | Identidad e inyecciones | C1 a C4 con salvedades |

## 3. Mapeo al esquema del prototipo
| Campo del prototipo | ENAHO | Qué se sintetiza |
| :--- | :--- | :--- |
| `ingreso_mensual_estimado` | Ingreso del hogar (sumaria) *(verificar variable, unidad y periodo)* | Conversión a mensual |
| `carga_familiar` | Miembros del hogar | — |
| `discapacidad_flag` | Limitaciones permanentes *(verificar módulo)* | Si falta, se asigna con la tasa observada y se declara |
| `zona_geografica` | Departamento o ubigeo | Mapeo a `Sector_*` |
| `padron_historico` | Participación en programas sociales *(verificar módulo)*, **sin fechas** | Fechas dentro o fuera de la ventana de 6 meses |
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
- **Pendiente:** aprobación humana del mapeo (H2) y cita IEEE (I1-5).

### Propuesta de mapeo ENAHO 2025 (I1-2, pendiente de H2)

| Campo | Fuente y transformación propuesta | Referencia |
| :--- | :--- | :--- |
| `ingreso_mensual` | Sumaria, módulo 34: `INGHOG2D / 12`, ingreso neto total anual del hogar. | Sumaria, pp. 19 y 24 |
| `integrantes` | Sumaria: `MIEPERHO`, total de miembros. El módulo 200 permite identificar miembros con `P204` para el cruce con Salud. | Sumaria, pp. 2 y 21; diccionario, pp. 29–30 |
| `discapacidad` | Salud, módulo 400: 1 si algún miembro del hogar responde sí en `P401H1`–`P401H6`. Mantener como faltante los hogares cuya información no permite concluir. | Diccionario, pp. 120–122 |
| `zona` y `peso` | Derivar el departamento de los dos primeros dígitos de `UBIGEO`; usar `FACTOR07` como peso anual. | Diccionario, p. 7; Sumaria, pp. 2 y 24 |
| `participa_programa` | Propuesta inicial: ayuda alimentaria reportada en los últimos tres meses, con las opciones `P701$01`–`P701$10` del módulo 700 (ZIP 37). Confirmar en H2 si se incorporan programas no alimentarios y si un hogar sin respuesta válida queda como faltante. Las fechas para el padrón del prototipo se sintetizan. | Diccionario, pp. 77–85 |

Cruce propuesto por `CONGLOME`, `VIVIENDA` y `HOGAR`, añadiendo `CODPERSO` para unir los módulos de personas. Conservar ceros a la izquierda. Generar `perfil_id` interno y exportar únicamente los campos de `perfiles_real.csv`, sin las claves originales del cruce.

- CadÚnico: disponibilidad actual de la muestra y licencia: [pendiente].

## 5. Política
1. No hay datos personales reales en el proyecto. Los archivos de ENAHO/CadÚnico son anónimos y se guardan en `03_Datos_publicos/` (no versionar los crudos si pesan).
2. Todo resultado se reporta **por fuente**, nunca mezclado.
3. Los perfiles reales no se usan para inferir nada sobre personas; solo como distribución de entrada.
4. La vía A (entidad) está bloqueada: si algún día se retoma, aplica el protocolo de `06_Docente_Entidades/paquete_via_A_gesiti.md` y la regla de no usar IA en la nube con datos reales.
