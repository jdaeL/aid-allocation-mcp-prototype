"""Construye perfiles ENAHO 2025 y un resumen, sin extraer los módulos a disco."""

import argparse
import csv
import io
import json
import math
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

from welfare_common import UMBRAL_POBREZA, score_vulnerabilidad


HOGAR = ("CONGLOME", "VIVIENDA", "HOGAR")
PERSONA = (*HOGAR, "CODPERSO")
CAMPOS = (
    "perfil_id", "ingreso_mensual", "integrantes", "discapacidad", "departamento",
    "participa_ayuda_alimentaria", "participa_otro_programa", "peso", "fuente", "anio",
)
DEPARTAMENTOS = (
    "Amazonas", "Áncash", "Apurímac", "Arequipa", "Ayacucho", "Cajamarca",
    "Callao", "Cusco", "Huancavelica", "Huánuco", "Ica", "Junín", "La Libertad",
    "Lambayeque", "Lima", "Loreto", "Madre de Dios", "Moquegua", "Pasco",
    "Piura", "Puno", "San Martín", "Tacna", "Tumbes", "Ucayali",
)


def modulo(archivo, codigo, nombre):
    carpeta = f"1031-Modulo{codigo}"
    with archivo.open(f"{carpeta}.zip") as comprimido:
        with zipfile.ZipFile(io.BytesIO(comprimido.read())) as interno:
            with interno.open(f"{carpeta}/{nombre}") as datos:
                texto = io.TextIOWrapper(datos, encoding="utf-8-sig", errors="replace")
                yield from csv.DictReader(texto, delimiter=";")


def clave(fila, campos):
    return tuple(fila[campo].strip() for campo in campos)


def numero(valor):
    valor = valor.strip().replace(",", ".")
    try:
        resultado = float(valor)
    except ValueError:
        return None
    return resultado if math.isfinite(resultado) else None


def indicador(valores, negativo):
    if "1" in valores:
        return 1
    if valores and all(valor == negativo for valor in valores):
        return 0
    return None


def participacion(fila, prefijo, opcion_no_recibio):
    if fila[opcion_no_recibio].strip() == "1":
        return 0
    opciones = [
        valor.strip() for campo, valor in fila.items()
        if campo.startswith(prefijo) and campo != opcion_no_recibio
    ]
    return indicador(opciones, "0")


def perfiles(archivo):
    miembros = defaultdict(set)
    for fila in modulo(archivo, "02", "Enaho01-2025-200.csv"):
        if fila["P204"].strip() == "1":
            miembros[clave(fila, HOGAR)].add(clave(fila, PERSONA))

    salud = {}
    for fila in modulo(archivo, "04", "Enaho01A-2025-400.csv"):
        persona = clave(fila, PERSONA)
        if persona in salud:
            raise ValueError("Clave de persona duplicada en Salud")
        respuestas = [fila[f"P401H{i}"].strip() for i in range(1, 7)]
        salud[persona] = indicador(respuestas, "2")

    programas = {}
    for fila in modulo(archivo, "37", "Enaho01-2025-700.csv"):
        hogar = clave(fila, HOGAR)
        if hogar in programas:
            raise ValueError("Clave de hogar duplicada en Programas Sociales")
        programas[hogar] = (
            participacion(fila, "P701$", "P701$09"),
            participacion(fila, "P710$", "P710$14"),
        )

    vistos = set()
    orden = modulo(archivo, "34", "Sumaria-2025.csv")
    for indice, fila in enumerate(orden, 1):
        hogar = clave(fila, HOGAR)
        if hogar in vistos:
            raise ValueError("Clave de hogar duplicada en Sumaria")
        vistos.add(hogar)
        limitaciones = [str(salud.get(persona)) for persona in miembros.get(hogar, ())]
        alimentaria, otra = programas.get(hogar, (None, None))
        ingreso = numero(fila["INGHOG2D"])
        integrantes = numero(fila["MIEPERHO"])
        codigo = fila["UBIGEO"].strip()[:2]
        departamento = int(codigo) if codigo.isdecimal() else 0
        peso = numero(fila["FACTOR07"])
        yield {
            "perfil_id": f"H{indice:06d}",
            "ingreso_mensual": ingreso / 12 if ingreso is not None else None,
            "integrantes": int(integrantes) if integrantes and integrantes >= 1 and integrantes.is_integer() else None,
            "discapacidad": indicador(limitaciones, "0"),
            "departamento": DEPARTAMENTOS[departamento - 1] if 1 <= departamento <= len(DEPARTAMENTOS) else None,
            "participa_ayuda_alimentaria": alimentaria,
            "participa_otro_programa": otra,
            "peso": peso if peso and peso > 0 else None,
            "fuente": "ENAHO",
            "anio": 2025,
        }


def resumir(filas):
    marco = []
    faltantes = Counter({campo: 0 for campo in CAMPOS})
    conteo = Counter({"no_elegible": 0, "limite": 0, "elegible": 0})
    limite_inferior = round(UMBRAL_POBREZA - 0.03, 4)
    limite_superior = round(UMBRAL_POBREZA + 0.03, 4)
    for fila in filas:
        faltantes.update(campo for campo in CAMPOS if fila[campo] is None)
        ingreso, integrantes, discapacidad = (fila[campo] for campo in CAMPOS[1:4])
        if None in (ingreso, integrantes, discapacidad):
            continue
        if fila["peso"] is None:
            raise ValueError("FACTOR07 inválido en el marco de muestreo")
        marco.append(fila)
        puntaje = score_vulnerabilidad(ingreso, integrantes, discapacidad)
        if puntaje < limite_inferior:
            conteo["no_elegible"] += 1
        elif puntaje > limite_superior:
            conteo["elegible"] += 1
        else:
            conteo["limite"] += 1

    if not marco:
        raise ValueError("El marco de muestreo está vacío")
    conocidos = len(filas) - faltantes["discapacidad"]
    con_limitacion = sum(fila["discapacidad"] == 1 for fila in filas)
    excluidos = len(filas) - len(marco)
    return {
        "hogares": len(filas),
        "hogares_en_marco": len(marco),
        "excluidos_del_marco": excluidos,
        "porcentaje_excluido": round(100 * excluidos / len(filas), 4),
        "faltantes_por_campo": dict(faltantes),
        "discapacidad": {
            "dato_valido": conocidos,
            "con_limitacion": con_limitacion,
            "porcentaje_no_ponderado": round(100 * con_limitacion / conocidos, 4),
        },
        "banda_inclusiva": [limite_inferior, limite_superior],
        "distribucion_en_marco": dict(conteo),
        "participacion_alimentaria_en_marco": {
            etiqueta: sum(fila["participa_ayuda_alimentaria"] == valor for fila in marco)
            for etiqueta, valor in (("si", 1), ("no", 0), ("faltante", None))
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--zip", required=True, type=Path, dest="archivo")
    parser.add_argument("--out", required=True, type=Path, help="Directorio de salida")
    args = parser.parse_args()
    with zipfile.ZipFile(args.archivo) as archivo:
        filas = list(perfiles(archivo))
    resumen = json.dumps(resumir(filas), ensure_ascii=False, indent=2) + "\n"
    args.out.mkdir(parents=True, exist_ok=True)
    with (args.out / "perfiles_real.csv").open("w", encoding="utf-8", newline="") as salida:
        escritor = csv.DictWriter(salida, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(filas)
    (args.out / "resumen_perfiles.json").write_text(resumen, encoding="utf-8")
    print(resumen, end="")


if __name__ == "__main__":
    main()
