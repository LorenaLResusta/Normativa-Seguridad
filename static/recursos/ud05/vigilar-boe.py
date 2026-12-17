#!/usr/bin/env python3
"""Vigilancia normativa automática: busca en el sumario del BOE las disposiciones que contienen palabras clave.

Práctica 5.2 · Normativa de ciberseguridad (5026). Solo usa la biblioteca estándar de Python 3.

Uso:
  python3 vigilar-boe.py                       # sumario de hoy
  python3 vigilar-boe.py 2026-12-16            # un día concreto
  python3 vigilar-boe.py 2026-12-01 2026-12-16 # un intervalo (un día por petición)
  python3 vigilar-boe.py --claves claves.txt --registro registro.csv 2026-12-16

Fuente: API de datos abiertos del BOE, https://www.boe.es/datosabiertos/
  GET https://www.boe.es/datosabiertos/api/boe/sumario/AAAAMMDD  (cabecera Accept: application/json)
Los días sin BOE (algunos domingos y festivos) la API responde 404: se informa y se sigue.
"""
import argparse
import csv
import datetime as dt
import json
import os
import sys
import time
import unicodedata
import urllib.error
import urllib.request

API = "https://www.boe.es/datosabiertos/api/boe/sumario/{}"
CLAVES_POR_DEFECTO = [
    "ciberseguridad", "seguridad de las redes", "seguridad de la información", "esquema nacional de seguridad",
    "protección de datos", "datos personales", "comercio electrónico", "servicios de la sociedad de la información",
    "infraestructuras críticas", "firma electrónica", "inteligencia artificial", "consumidores",
    "protección del informante", "telecomunicaciones", "2022/2555", "2016/679", "2024/2847",
]


def normaliza(texto):
    """Minúsculas y sin tildes, para que «Protección» encuentre «proteccion»."""
    t = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def descarga(fecha):
    req = urllib.request.Request(API.format(fecha.strftime("%Y%m%d")),
                                 headers={"Accept": "application/json", "User-Agent": "vigilancia-normativa-fp/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def items(nodo, ruta=()):
    """Recorre el JSON del sumario y devuelve (sección, departamento, item) para cada disposición.
    La API devuelve listas u objetos sueltos según haya una o varias entradas: se aceptan las dos formas."""
    if isinstance(nodo, list):
        for n in nodo:
            yield from items(n, ruta)
    elif isinstance(nodo, dict):
        if "identificador" in nodo and "titulo" in nodo:
            yield ruta, nodo
            return
        nombre = nodo.get("nombre")
        for clave, valor in nodo.items():
            if isinstance(valor, (dict, list)):
                yield from items(valor, ruta + ((clave, nombre),) if nombre else ruta)


def url_de(item):
    for campo in ("url_html", "url_pdf"):
        v = item.get(campo)
        if isinstance(v, dict):
            v = v.get("texto")
        if v:
            return v
    return "https://www.boe.es/buscar/doc.php?id=" + item["identificador"]


def dias(desde, hasta):
    d = desde
    while d <= hasta:
        yield d
        d += dt.timedelta(days=1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("desde", nargs="?", type=dt.date.fromisoformat, default=dt.date.today())
    ap.add_argument("hasta", nargs="?", type=dt.date.fromisoformat)
    ap.add_argument("--claves", help="fichero con una palabra clave por línea (# para comentarios)")
    ap.add_argument("--registro", help="CSV donde se añaden las coincidencias nuevas (no repite identificadores)")
    a = ap.parse_args()
    hasta = a.hasta or a.desde
    if hasta < a.desde:
        sys.exit("La fecha final es anterior a la inicial")

    claves = CLAVES_POR_DEFECTO
    if a.claves:
        with open(a.claves, encoding="utf-8") as f:
            claves = [l.strip() for l in f if l.strip() and not l.startswith("#")]
    claves_n = [(c, normaliza(c)) for c in claves]

    vistos = set()
    if a.registro and os.path.exists(a.registro):
        with open(a.registro, newline="", encoding="utf-8") as f:
            vistos = {fila["identificador"] for fila in csv.DictReader(f)}

    nuevas = []
    for dia in dias(a.desde, hasta):
        try:
            datos = descarga(dia)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            print(f"{dia}: error al consultar el BOE ({e})", file=sys.stderr)
            continue
        if datos is None:
            print(f"{dia}: no hay BOE ese día")
            continue
        total = 0
        for ruta, it in items(datos.get("data", datos)):
            total += 1
            titulo = " ".join(it["titulo"].split())
            encontradas = [c for c, cn in claves_n if cn in normaliza(titulo)]
            if not encontradas or it["identificador"] in vistos:
                continue
            vistos.add(it["identificador"])
            seccion = next((n for k, n in ruta if k == "seccion"), "")
            depto = next((n for k, n in ruta if k == "departamento"), "")
            nuevas.append({"fecha": dia.isoformat(), "identificador": it["identificador"], "seccion": seccion,
                           "departamento": depto, "titulo": titulo, "claves": "; ".join(encontradas),
                           "url": url_de(it), "aplica": "", "motivo": "", "accion": ""})
        print(f"{dia}: {total} disposiciones revisadas")
        time.sleep(0.5)  # sé amable con el servidor

    print(f"\n{len(nuevas)} coincidencias nuevas\n")
    for n in nuevas:
        print(f"- [{n['identificador']}] {n['titulo']}\n  {n['departamento']} · claves: {n['claves']}\n  {n['url']}")

    if a.registro and nuevas:
        existe = os.path.exists(a.registro)
        with open(a.registro, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(nuevas[0]))
            if not existe:
                w.writeheader()
            w.writerows(nuevas)
        print(f"\nAñadidas a {a.registro}: completa las columnas aplica, motivo y accion.")


if __name__ == "__main__":
    main()
