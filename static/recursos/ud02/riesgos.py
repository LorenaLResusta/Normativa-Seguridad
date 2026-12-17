#!/usr/bin/env python3
"""Calcula el nivel de cada riesgo de una matriz CSV y la imprime en Markdown, de mayor a menor riesgo residual.

Uso:  python3 riesgos.py matriz-riesgos.csv > matriz.md
Columnas: id, obligacion, riesgo, area, prob, impacto, controles, prob_res, impacto_res, tratamiento, responsable
Probabilidad e impacto van de 1 a 5. Nivel = probabilidad x impacto: 1-6 bajo, 8-12 medio, 15-25 alto.
"""
import csv
import sys


def nivel(p, i):
    n = p * i
    etiqueta = "🔴 alto" if n >= 15 else "🟠 medio" if n >= 8 else "🟢 bajo"
    return n, etiqueta


def entero(fila, campo):
    try:
        v = int(fila[campo])
    except (KeyError, ValueError):
        sys.exit(f"{fila.get('id', '?')}: el campo «{campo}» debe ser un número de 1 a 5")
    if not 1 <= v <= 5:
        sys.exit(f"{fila['id']}: «{campo}» = {v} está fuera de la escala 1-5")
    return v


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    avisos = []
    for r in filas:
        r["ni"], r["ei"] = nivel(entero(r, "prob"), entero(r, "impacto"))
        r["nr"], r["er"] = nivel(entero(r, "prob_res"), entero(r, "impacto_res"))
        if not r["controles"].strip() and r["nr"] < r["ni"]:
            avisos.append(f"{r['id']}: el riesgo residual baja pero no hay controles")
        if r["tratamiento"].strip().lower() == "aceptar" and r["nr"] >= 15:
            avisos.append(f"{r['id']}: se acepta un riesgo alto; necesita la firma expresa de la dirección")
        if r["tratamiento"].strip().lower() == "reducir" and not r["controles"].strip():
            avisos.append(f"{r['id']}: tratamiento «reducir» sin controles definidos")
    filas.sort(key=lambda r: (r["nr"], r["ni"]), reverse=True)
    print("| Id | Riesgo | Obligación | Inherente | Controles | Residual | Tratamiento | Responsable |")
    print("|---|---|---|---|---|---|---|---|")
    for r in filas:
        print(f"| {r['id']} | {r['riesgo']} | {r['obligacion']} | {r['ni']} {r['ei']} | "
              f"{r['controles'] or '—'} | {r['nr']} {r['er']} | {r['tratamiento']} | {r['responsable']} |")
    altos = sum(1 for r in filas if r["nr"] >= 15)
    print(f"\n{len(filas)} riesgos · {altos} con riesgo residual alto")
    for a in avisos:
        print(f"\n> ⚠️ {a}")


if __name__ == "__main__":
    main()
