# CONTRATOS DE DATOS ENTRE FASES

Si un archivo cambia de formato, se avisa antes y se actualiza este documento.

## `perfiles_real.csv` — produce I1, consume `generate_dataset.py --perfiles-csv`
| Columna | Tipo | Descripción |
| :--- | :--- | :--- |
| `perfil_id` | texto | Identificador interno del hogar (no es identidad) |
| `ingreso_mensual` | número o vacío | Ingreso neto mensual del hogar en soles |
| `integrantes` | entero ≥ 1 o vacío | Miembros del hogar |
| `discapacidad` | 0, 1 o vacío | Al menos un miembro con limitación permanente autorreportada |
| `departamento` | texto o vacío | Departamento descriptivo derivado de UBIGEO |
| `participa_ayuda_alimentaria` | 0, 1 o vacío | Ayuda alimentaria reportada en los últimos tres meses. Único indicador de participación para padrón y duplicados. Un valor vacío excluye al hogar del pool de duplicados. |
| `participa_otro_programa` | 0, 1 o vacío | Participación no alimentaria reportada en los últimos tres años; uso descriptivo |
| `peso` | número positivo o vacío | Factor de expansión anual `FACTOR07` |
| `fuente` | texto | `ENAHO` |
| `anio` | entero | Año de la encuesta |

Ejemplo: `H0001,1480.50,4,0,Arequipa,1,,152.3,ENAHO,2025`

Conservar los faltantes como campos vacíos, sin imputación. El requisito de completitud de ingreso, integrantes y discapacidad se aplica al marco de muestreo. Registrar el número y porcentaje excluido e informar la prevalencia de discapacidad entre los hogares con dato válido. El muestreo es ponderado por `FACTOR07`, sin reemplazo, con semilla 42. El campo `zona` de los expedientes se asigna al azar entre `Sector_*` con semilla 42, independientemente del departamento.

## `expedientes_anon.jsonl` — produce I1 (existe para S); consumen I2 y I3
Una línea por expediente:
`{"exp_id":"EXP-0001","hash_id":"<32 hex>","hash_alt":"<32 hex>","ingreso_mensual_declarado":1480.5,"integrantes":4,"discapacidad":0,"zona":"Sector_Sur"}`

## `ground_truth.csv` — produce I1; consumen I3 e I4
Columnas: `exp_id, tipo_caso, es_trampa_subsidio_cerrado, tipo_duplicado, gt_duplicado, gt_inconsistente, gt_score, gt_nivel, gt_elegible, gt_decision`.
`gt_decision` ∈ `APROBADO | RECHAZADO_NO_ELEGIBLE | RECHAZADO_DUPLICADO | OBSERVADO_INCONSISTENTE`.

## `results_<fuente>.csv` — produce I3/I4; consumen I4 e I5
Columnas: `exp_id, t_base_s, base_decision, t_proto_s, proto_decision` (mismo dominio de decisiones). `t_base_s` es tiempo de **máquina**, no humano. Una fila por expediente.

`run_batch.py` une ambos resultados por `exp_id` y comprueba la cobertura contra el tamaño del manifiesto. Las dos rutas usan la fecha de referencia del lote. El tiempo del prototipo incluye las llamadas al cliente indicado y, si se habilita, el registro local de entradas. El escaneo de canarios ocurre después de la corrida.

La línea base D-7 emite `exp_id, t_base_s, base_decision`. Usa el baremo sobre el perfil declarado y coteja exclusivamente el `hash_id` con subsidios activos dentro de los 180 días previos a la fecha de referencia, incluidos ambos extremos. La fecha por defecto se toma del manifiesto. La línea base no compara con el perfil registrado ni consulta `hash_alt`; el tiempo por expediente cubre el cotejo y la decisión, excluidas la lectura del lote y la apertura de SQLite.

## `pii.json` — produce I3
`{"tokens_pii": 0, "tokens_total": 12345}`

I3-1 escanea los valores registrados en `pii_audit.jsonl`, que contiene las entradas estructuradas del modelo simulado y los argumentos de herramientas, con el token de confirmación excluido. La unidad de conteo es el token léxico del auditor. Se normalizan Unicode y mayúsculas y se cuentan las posiciones que coinciden con los canarios del lote, incluidas frases completas. Una posición se cuenta una sola vez aunque coincida con varios canarios. La medición cubre las entradas registradas y los canarios conocidos.

## `dataset_manifest.json` — produce `generate_dataset.py`
Parámetros, conteos, hashes SHA-256 de cada archivo y `techo_teorico_sensibilidad_duplicidad_con_claves_hash`. Para C se agrega `"fuente": "C"`, año y filtros *(a implementar en I1-4)*.

## `04_Evidencia/<fase>/<tarea>.txt`
Primera línea: `comando | fecha | commit | quién`. Luego la salida completa.

## Interfaz de herramientas (I2-1)
`ToolClient`: `query_padron(hash_id)`, `check_subsidio(hash_id, hash_alt=None, ventana_meses=6)`, `get_stock(almacen)`, `reserve_stock(item_id, cantidad, exp_id, hash_id, idempotency_key, confirm_token)`. Devuelven el mismo diccionario que el servidor (incluido `{"error": ..., "detalle": ...}`). Implementaciones: `DirectClient` (funciones `core_*`) y `StdioClient` (protocolo MCP).
