"""Compara la focalización del baremo del prototipo con la distribución real de programas (ENAHO 2025).

Script de análisis: no participa en las corridas congeladas (G2) ni modifica datos.
Lee el ZIP de la ENAHO sin extraerlo y escribe SOLO agregados ponderados con FACTOR07;
nunca imprime ni guarda registros de hogares.

Uso (desde codigo/ o en Docker con 03_Datos_publicos montado):
    python analisis_focalizacion.py --zip ../03_Datos_publicos/enaho/2025/2025.zip \
        --perfiles ../03_Datos_publicos/enaho/2025/perfiles_real.csv --out data/V2

Referencia de necesidad: POBREZA de la Sumaria (1 pobre extremo, 2 pobre no extremo, 3 no pobre),
diccionario ENAHO 2025, p. 375. Programas: P701 (últimos 3 meses) y P710 (últimos 3 años),
diccionario pp. 77-80.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import zipfile
from collections import defaultdict
from pathlib import Path

import welfare_common as wc
from build_perfiles import HOGAR, PERSONA, clave, indicador, modulo, numero

# Opciones de P701 (ayuda alimentaria, últimos 3 meses) y P710 (programas, últimos 3 años).
P701 = {"vaso_de_leche": ["P701$01"], "comedor_popular": ["P701$02"],
        "wasi_mikuna": ["P701$03", "P701$04"], "cuna_mas_alimentaria": ["P701$05"],
        "canasta_municipal": ["P701$10"]}
P701_NO_RECIBIO = "P701$09"
P710 = {"juntos": ["P710$04"], "pension_65": ["P710$05"]}
P710_NO_RECIBIO = "P710$14"


def opcion(fila, campos):
    """1 si alguna opción está marcada, 0 si todas están en 0, None si falta el dato."""
    valores = [fila.get(c, "").strip() for c in campos]
    if "1" in valores:
        return 1
    if valores and all(v == "0" for v in valores):
        return 0
    return None


def bloque(fila, prefijo, no_recibio):
    """Cualquier opción del bloque, como en build_perfiles.participacion."""
    if fila.get(no_recibio, "").strip() == "1":
        return 0
    campos = [c for c in fila if c.startswith(prefijo) and c != no_recibio]
    return opcion(fila, campos)


def cargar(archivo_zip: Path) -> tuple[list[dict], dict]:
    with zipfile.ZipFile(archivo_zip) as archivo:
        miembros = defaultdict(set)
        edades = defaultdict(list)  # P208A: edad en años cumplidos (diccionario ENAHO 2025)
        for fila in modulo(archivo, "02", "Enaho01-2025-200.csv"):
            if fila["P204"].strip() == "1":
                miembros[clave(fila, HOGAR)].add(clave(fila, PERSONA))
                edad = numero(fila["P208A"])
                if edad is not None:
                    edades[clave(fila, HOGAR)].append(edad)

        salud = {}
        for fila in modulo(archivo, "04", "Enaho01A-2025-400.csv"):
            salud[clave(fila, PERSONA)] = indicador([fila[f"P401H{i}"].strip() for i in range(1, 7)], "2")

        programas = {}
        for fila in modulo(archivo, "37", "Enaho01-2025-700.csv"):
            p = {"alimentaria": bloque(fila, "P701$", P701_NO_RECIBIO),
                 "otro_programa": bloque(fila, "P710$", P710_NO_RECIBIO)}
            p.update({k: (0 if fila.get(P701_NO_RECIBIO, "").strip() == "1" else opcion(fila, v))
                      for k, v in P701.items()})
            p.update({k: (0 if fila.get(P710_NO_RECIBIO, "").strip() == "1" else opcion(fila, v))
                      for k, v in P710.items()})
            programas[clave(fila, HOGAR)] = p

        hogares, columnas = [], None
        for fila in modulo(archivo, "34", "Sumaria-2025.csv"):
            if columnas is None:
                columnas = set(fila)
                faltan = {"POBREZA", "FACTOR07", "INGHOG2D", "MIEPERHO", "ESTRATO"} - columnas
                if faltan:
                    raise SystemExit(f"La Sumaria no trae las columnas {sorted(faltan)}")
            hogar = clave(fila, HOGAR)
            ingreso = numero(fila["INGHOG2D"])
            integrantes = numero(fila["MIEPERHO"])
            peso = numero(fila["FACTOR07"])
            pobreza = numero(fila["POBREZA"])
            estrato = numero(fila["ESTRATO"])
            limitaciones = [str(salud.get(persona)) for persona in miembros.get(hogar, ())]
            hogares.append({
                "ingreso_mensual": ingreso / 12 if ingreso is not None else None,
                "integrantes": int(integrantes) if integrantes and integrantes >= 1 and integrantes.is_integer() else None,
                "discapacidad": indicador(limitaciones, "0"),
                "peso": peso if peso and peso > 0 else None,
                "pobreza": int(pobreza) if pobreza in (1.0, 2.0, 3.0) else None,
                "rural": None if estrato is None else int(estrato >= 6),
                "con_mayor_65": int(any(e >= 65 for e in edades.get(hogar, ()))),
                "con_menor_19": int(any(e < 19 for e in edades.get(hogar, ()))),
                **programas.get(hogar, {}),
            })
    return hogares, {"columnas_sumaria_verificadas": True}


def ponderado(filas, numerador, denominador=lambda h: True):
    den = sum(h["peso"] for h in filas if denominador(h))
    num = sum(h["peso"] for h in filas if denominador(h) and numerador(h))
    return num / den if den else float("nan")


def errores(filas, asignado, pobre):
    """Cobertura, filtración (beneficiarios no pobres) y subcobertura (pobres sin beneficio)."""
    return {
        "n_muestral": len(filas),
        "hogares_expandidos": round(sum(h["peso"] for h in filas)),
        "hogares_asignados_expandidos": round(sum(h["peso"] for h in filas if asignado(h))),
        "hogares_pobres_alcanzados_expandidos": round(sum(h["peso"] for h in filas if asignado(h) and pobre(h))),
        "hogares_no_pobres_asignados_expandidos": round(sum(h["peso"] for h in filas if asignado(h) and not pobre(h))),
        "cobertura": ponderado(filas, asignado),
        "filtracion": ponderado(filas, lambda h: not pobre(h), asignado),
        "subcobertura": ponderado(filas, lambda h: not asignado(h), pobre),
        "pobres_alcanzados": ponderado(filas, asignado, pobre),
    }


def modelo_igual_cobertura(filas, cobertura):
    """Hogares de mayor puntaje del baremo hasta igualar la cobertura ponderada del programa."""
    total = sum(h["peso"] for h in filas)
    elegidos, acumulado = set(), 0.0
    for i in sorted(range(len(filas)), key=lambda i: -filas[i]["puntaje"]):
        if acumulado >= cobertura * total:
            break
        elegidos.add(i)
        acumulado += filas[i]["peso"]
    return {id(filas[i]) for i in elegidos}


def redondear(x):
    if isinstance(x, float):
        return None if math.isnan(x) else round(x, 4)
    if isinstance(x, dict):
        return {k: redondear(v) for k, v in x.items()}
    return x


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--zip", required=True, type=Path)
    ap.add_argument("--perfiles", type=Path, help="perfiles_real.csv para comprobar que el marco coincide")
    ap.add_argument("--out", required=True, type=Path)
    a = ap.parse_args()

    hogares, meta = cargar(a.zip)
    marco = [h for h in hogares if h["ingreso_mensual"] is not None and h["integrantes"] is not None
             and h["discapacidad"] is not None and h["peso"] is not None]
    for h in marco:
        h["puntaje"] = wc.score_vulnerabilidad(h["ingreso_mensual"], h["integrantes"], h["discapacidad"])
        h["modelo"] = int(wc.elegible_normativo(h["puntaje"]))
    bajo, alto = round(wc.UMBRAL_POBREZA - 0.03, 4), round(wc.UMBRAL_POBREZA + 0.03, 4)
    resumen = {
        "hogares_sumaria": len(hogares),
        "hogares_en_marco": len(marco),
        "marco_por_banda": {
            "no_elegible": sum(h["puntaje"] < bajo for h in marco),
            "limite": sum(bajo <= h["puntaje"] <= alto for h in marco),
            "elegible": sum(h["puntaje"] > alto for h in marco),
        },
        "ingresos_no_positivos_en_marco": sum(h["ingreso_mensual"] <= 0 for h in marco),
        "aprobados_por_baremo_muestral": sum(h["modelo"] for h in marco),
        "pobreza_sin_dato_en_marco": sum(h["pobreza"] is None for h in marco),
        **meta,
    }
    if a.perfiles:
        with open(a.perfiles, encoding="utf-8-sig", newline="") as f:
            filas = list(csv.DictReader(f))
        resumen["coincide_con_perfiles_real"] = {
            "hogares": len(filas) == len(hogares),
            "marco": sum(all(r[c].strip() for c in ("ingreso_mensual", "integrantes", "discapacidad"))
                         for r in filas) == len(marco),
        }

    con_pobreza = [h for h in marco if h["pobreza"] is not None]
    pobre = lambda h: h["pobreza"] in (1, 2)
    extremo = lambda h: h["pobreza"] == 1
    peso_personas = lambda filas: sum(h["peso"] * h["integrantes"] for h in filas)
    resumen["hogares_expandidos_marco"] = round(sum(h["peso"] for h in con_pobreza))
    resumen["hogares_pobres_expandidos_marco"] = round(sum(h["peso"] for h in con_pobreza if pobre(h)))
    resumen["personas_expandidas_marco"] = round(peso_personas(con_pobreza))
    resumen["tasas_de_pobreza_en_marco"] = {
        "hogares_pobres": ponderado(con_pobreza, pobre),
        "hogares_pobres_extremos": ponderado(con_pobreza, extremo),
        "personas_pobres": sum(h["peso"] * h["integrantes"] for h in con_pobreza if pobre(h)) / peso_personas(con_pobreza),
        "personas_pobres_extremas": sum(h["peso"] * h["integrantes"] for h in con_pobreza if extremo(h)) / peso_personas(con_pobreza),
    }

    comparativa = {"modelo_baremo": errores(con_pobreza, lambda h: h["modelo"] == 1, pobre)}
    programas = ["alimentaria", "vaso_de_leche", "comedor_popular", "wasi_mikuna",
                 "cuna_mas_alimentaria", "canasta_municipal", "juntos", "pension_65", "otro_programa"]
    for prog in programas:
        universo = [h for h in con_pobreza if h.get(prog) is not None]
        real = errores(universo, lambda h, p=prog: h[p] == 1, pobre)
        elegidos = modelo_igual_cobertura(universo, real["cobertura"])
        igual = errores(universo, lambda h: id(h) in elegidos, pobre)
        comparativa[prog] = {"real": real, "modelo_misma_cobertura": igual,
                             "sin_dato_de_participacion": len(con_pobreza) - len(universo)}
    for prog in ("juntos", "pension_65"):
        universo = [h for h in con_pobreza if h.get(prog) is not None]
        comparativa[f"{prog}_vs_extremos"] = {
            "real": errores(universo, lambda h, p=prog: h[p] == 1, extremo),
            "modelo_baremo": errores(universo, lambda h: h["modelo"] == 1, extremo),
        }

    # Comparación dentro de la población demográfica de cada programa: el modelo solo puede
    # elegir hogares de ese grupo, como el programa real.
    grupos = {"pension_65": ("con_mayor_65", (pobre, extremo)),
              "juntos": ("con_menor_19", (pobre,))}
    for prog, (grupo, referencias) in grupos.items():
        universo = [h for h in con_pobreza if h.get(prog) is not None and h[grupo] == 1]
        for nombre, ref in zip(("pobres", "extremos"), referencias):
            real = errores(universo, lambda h, p=prog: h[p] == 1, ref)
            elegidos = modelo_igual_cobertura(universo, real["cobertura"])
            comparativa[f"{prog}_en_{grupo}_vs_{nombre}"] = {
                "real": real,
                "modelo_misma_cobertura": errores(universo, lambda h: id(h) in elegidos, ref),
            }

    salida = {"resumen": redondear(resumen), "comparativa": redondear(comparativa),
              "notas": ["Estimaciones puntuales ponderadas por FACTOR07 (hogares) sin corrección por diseño muestral.",
                        "Pobreza: variable POBREZA de la Sumaria (INEI), medida con gasto; el baremo usa ingreso.",
                        "P701 cubre 3 meses y P710 3 años; Wasi Mikuna no se asigna por pobreza del hogar."]}
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "focalizacion.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(salida, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
