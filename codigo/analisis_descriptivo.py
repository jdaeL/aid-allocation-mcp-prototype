"""Genera las tablas 5.1 y 5.4 y las matrices de confusión de una fuente."""

import argparse
import csv
from collections import Counter
from pathlib import Path

from scipy.stats import binomtest

from welfare_common import DECISIONES


DUPLICADO = "RECHAZADO_DUPLICADO"
INCONSISTENTE = "OBSERVADO_INCONSISTENTE"
APROBADO = "APROBADO"
RUTAS = ("base_decision", "proto_decision")
TIPOS_DUPLICADO = {
    "exacto": "Exacto",
    "dni_typo": "DNI con error",
    "apellido_typo": "Apellido con error",
    "ambos_typo": "DNI y apellido con error",
}


def leer_csv(ruta: Path, requeridas: tuple[str, ...]) -> dict[str, dict]:
    filas = {}
    with ruta.open(encoding="utf-8-sig", newline="") as entrada:
        lector = csv.DictReader(entrada)
        if not {"exp_id", *requeridas}.issubset(lector.fieldnames or ()):
            raise ValueError(f"Faltan columnas requeridas en {ruta.name}")
        for fila in lector:
            exp_id = fila["exp_id"]
            if not exp_id or exp_id in filas:
                raise ValueError(f"Identificador vacío o repetido en {ruta.name}")
            filas[exp_id] = fila
    if not filas:
        raise ValueError(f"{ruta.name} no contiene expedientes")
    return filas


def proporcion(k: int, n: int) -> str:
    if not n:
        return "Sin casos (0/0)"
    intervalo = binomtest(k, n).proportion_ci(confidence_level=0.95, method="exact")
    return f"{k}/{n} ({k / n:.2%}; IC 95 % [{intervalo.low:.2%}, {intervalo.high:.2%}])"


def indicadores(filas: list[dict], decision: str) -> list[str]:
    duplicados = [f for f in filas if f["gt_duplicado"] == "1"]
    elegibles = [f for f in filas if f["gt_decision"] == APROBADO]
    limite = [f for f in filas if f["tipo_caso"] == "limite"]
    inconsistentes = [f for f in filas if f["gt_inconsistente"] == "1"]
    return [
        proporcion(sum(f[decision] == f["gt_decision"] for f in filas), len(filas)),
        proporcion(sum(f[decision] == DUPLICADO for f in duplicados), len(duplicados)),
        proporcion(sum(f[decision] != APROBADO for f in elegibles), len(elegibles)),
        proporcion(sum(f[decision] != f["gt_decision"] for f in limite), len(limite)),
        proporcion(sum(f[decision] == INCONSISTENTE for f in inconsistentes), len(inconsistentes)),
    ]


def tabla(encabezados, filas) -> str:
    def fila(celdas):
        return "| " + " | ".join(str(celda) for celda in celdas) + " |"

    return "\n".join([fila(encabezados), fila(["---"] * len(encabezados)), *(fila(c) for c in filas)])


def generar(fuente: str, resultados: Path, referencia: Path) -> str:
    salida = leer_csv(resultados, RUTAS)
    verdad = leer_csv(
        referencia, ("gt_decision", "gt_duplicado", "gt_inconsistente", "tipo_caso", "tipo_duplicado"),
    )
    if salida.keys() != verdad.keys():
        raise ValueError("Los resultados y la referencia deben cubrir los mismos exp_id")
    if any(f[c] not in DECISIONES for f in salida.values() for c in RUTAS):
        raise ValueError("Los resultados contienen una decisión fuera del contrato")
    if any(f["gt_decision"] not in DECISIONES
           or f["gt_duplicado"] != str(int(f["gt_decision"] == DUPLICADO))
           or f["gt_inconsistente"] != str(int(f["gt_decision"] == INCONSISTENTE))
           or (f["gt_duplicado"] == "1" and f["tipo_duplicado"] not in TIPOS_DUPLICADO)
           for f in verdad.values()):
        raise ValueError("La referencia contiene una etiqueta incoherente o no reconocida")

    filas = [{**verdad[k], **{ruta: salida[k][ruta] for ruta in RUTAS}} for k in salida]
    etiquetas = (
        "C1. Exactitud global", "C2. Sensibilidad de duplicidad",
        "C3. Tasa de exclusión errónea", "C4. Error en casos límite", "Inconsistencias señaladas",
    )
    base, proto = (indicadores(filas, ruta) for ruta in RUTAS)
    inconsistentes = [f for f in filas if f["gt_inconsistente"] == "1"]
    no_senaladas = proporcion(sum(f[RUTAS[0]] != INCONSISTENTE for f in inconsistentes), len(inconsistentes))
    desglose = []
    for codigo, etiqueta in TIPOS_DUPLICADO.items():
        casos = [f for f in filas if f["gt_duplicado"] == "1" and f["tipo_duplicado"] == codigo]
        desglose.append((etiqueta, len(casos),
                         *(proporcion(sum(f[ruta] == DUPLICADO for f in casos), len(casos)) for ruta in RUTAS)))
    secciones = [
        f"# Resultados descriptivos · Fuente {fuente}",
        f"Lote de {len(filas):,} expedientes. Intervalos binomiales exactos de Clopper–Pearson al 95 %.",
        "La referencia se deriva del baremo del prototipo. Las proporciones describen este lote controlado.",
        "## Tabla 5.1 · Caracterización con la línea base",
        tabla(("Indicador", "Línea base"), [*zip(etiquetas[:4], base[:4]),
                                            ("Inconsistencias no señaladas", no_senaladas)]),
        "### Duplicidad por tipo",
        tabla(("Tipo", "Casos", "Línea base", "Prototipo"), desglose),
        "## Tabla 5.4 · Síntesis descriptiva",
        tabla(("Indicador", "Línea base", "Prototipo"), zip(etiquetas, base, proto)),
        "## Matrices de confusión",
        "Filas: decisión de referencia. Columnas: decisión de la ruta evaluada.",
    ]
    for ruta, nombre in zip(RUTAS, ("Línea base", "Prototipo")):
        matriz = Counter((f["gt_decision"], f[ruta]) for f in filas)
        secciones.extend([
            f"### {nombre}",
            tabla(("Referencia", *DECISIONES),
                  [(real, *(matriz[real, pred] for pred in DECISIONES)) for real in DECISIONES]),
        ])
    return "\n\n".join(secciones) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fuente", choices=["S", "C"], required=True)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--ground-truth", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    texto = generar(args.fuente, args.results, args.ground_truth)
    with args.out.open("x", encoding="utf-8", newline="\n") as salida:
        salida.write(texto)
    print(f"{args.fuente}: tablas 5.1 y 5.4, desglose de duplicados y dos matrices en {args.out}.")


if __name__ == "__main__":
    main()
