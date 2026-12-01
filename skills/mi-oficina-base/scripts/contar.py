#!/usr/bin/env python3
"""Cuenta la racha de entregas aprobadas sin corregir por tarea. Uso: contar.py registro.csv [meta=5]"""
import csv, sys
VALE = {"aprobada", "corregida", "rechazada"}
def rachas(filas):
    r = {}
    for f in filas:
        k, res = ((f.get("oficina") or "").strip(), (f.get("tarea") or "").strip()), (f.get("resultado") or "").strip().lower()
        if not all(k) or res not in VALE: continue
        r[k] = r.get(k, 0) + 1 if res == "aprobada" else 0
    return r
if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    meta = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as a: r = rachas(csv.DictReader(a))
    except FileNotFoundError: sys.exit("Todavía no hay registro.")
    if not r: print("Sin entregas contables.")
    for (o, t), n in sorted(r.items(), key=lambda x: -x[1]): print(f"{'LISTA' if n >= meta else 'sigue'} · {o} · {t}: {n} de {meta}")
