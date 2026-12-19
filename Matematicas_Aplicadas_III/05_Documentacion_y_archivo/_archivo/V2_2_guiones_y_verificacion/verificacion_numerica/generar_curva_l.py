#!/usr/bin/env python3
"""Genera la curva L editorial de V018 desde el ejemplo sintético declarado."""
from pathlib import Path
import csv
import numpy as np

A = np.diag([1.0, 0.01])
x_true = np.array([1.0, 1.0])
eta = np.array([0.0, 0.005])
b = A @ x_true + eta
L = np.eye(2)
lambdas = np.logspace(-4, 0, 9)
out = Path(__file__).with_name("curva_l.csv")
rows = []
for lam in lambdas:
    x_lam = np.linalg.solve(A.T @ A + lam**2 * (L.T @ L), A.T @ b)
    rows.append([lam, np.linalg.norm(A @ x_lam - b), np.linalg.norm(L @ x_lam), *x_lam])
with out.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["lambda", "norma_residuo_2", "norma_solucion_2", "x1_lambda", "x2_lambda"])
    writer.writerows(rows)
print(f"Escritos {len(rows)} puntos en {out}")
for row in rows:
    print("lambda={:.6g} residuo={:.9g} norma_Lx={:.9g}".format(*row[:3]))
