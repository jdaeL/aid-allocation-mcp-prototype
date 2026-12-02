"""Genera la tabla LaTeX de la comparativa de focalización desde focalizacion.json (evidencia V2-1).

Uso: python generar_tabla_focalizacion.py <ruta a focalizacion.json> <salida .tex>
"""
import json
import sys
from pathlib import Path

datos = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
c = datos["comparativa"]

FILAS = [
    ("Ayuda alimentaria (cualquiera)", "alimentaria", "real", "modelo_misma_cobertura"),
    ("\\quad Vaso de Leche", "vaso_de_leche", "real", "modelo_misma_cobertura"),
    ("\\quad Comedor popular", "comedor_popular", "real", "modelo_misma_cobertura"),
    ("\\quad Wasi Mikuna$^{a}$", "wasi_mikuna", "real", "modelo_misma_cobertura"),
    ("Juntos (hogares con menores de 19)", "juntos_en_con_menor_19_vs_pobres", "real", "modelo_misma_cobertura"),
    ("Pensión 65 (hogares con 65 o más)", "pension_65_en_con_mayor_65_vs_pobres", "real", "modelo_misma_cobertura"),
    ("Pensión 65, frente a pobreza extrema", "pension_65_en_con_mayor_65_vs_extremos", "real", "modelo_misma_cobertura"),
]


def pct(x):
    return f"{100 * x:.1f}".replace(".", ",")


def miles(x):
    return f"{x / 1000:,.0f}".replace(",", "\\,")


lineas = []
for etiqueta, clave, real, modelo in FILAS:
    r, m = c[clave][real], c[clave][modelo]
    n = f"{r['n_muestral']:,}".replace(",", "\\,")
    lineas.append(
        f"{etiqueta} & {n}"
        + f" & {pct(r['cobertura'])} & {pct(r['filtracion'])} & {pct(m['filtracion'])}"
        + f" & {pct(r['subcobertura'])} & {pct(m['subcobertura'])}"
        + f" & {miles(r['hogares_pobres_alcanzados_expandidos'])} & {miles(m['hogares_pobres_alcanzados_expandidos'])} \\\\"
    )
Path(sys.argv[2]).write_text("\n".join(lineas) + "\n", encoding="utf-8")
print("\n".join(lineas))
