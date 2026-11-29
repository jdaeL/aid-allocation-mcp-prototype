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
- **Pendiente:** confirmación humana de la revisión y aceptación de los términos aplicables (H1), diccionario oficial 2025 para el mapeo (H2) y cita IEEE (I1-5).

- CadÚnico: disponibilidad actual de la muestra y licencia: [pendiente].

## 5. Política
1. No hay datos personales reales en el proyecto. Los archivos de ENAHO/CadÚnico son anónimos y se guardan en `03_Datos_publicos/` (no versionar los crudos si pesan).
2. Todo resultado se reporta **por fuente**, nunca mezclado.
3. Los perfiles reales no se usan para inferir nada sobre personas; solo como distribución de entrada.
4. La vía A (entidad) está bloqueada: si algún día se retoma, aplica el protocolo de `06_Docente_Entidades/paquete_via_A_gesiti.md` y la regla de no usar IA en la nube con datos reales.
