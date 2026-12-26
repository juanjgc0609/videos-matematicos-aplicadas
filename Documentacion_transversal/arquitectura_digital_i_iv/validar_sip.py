"""Comprueba rutas, archivos, cuadernos y manifiestos de la colección SIP."""
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

raiz = Path(__file__).resolve().parents[2]
errores = []
with (raiz / "Documentacion_transversal/arquitectura_digital_i_iv/INVENTARIO_SIP.csv").open(encoding="utf-8", newline="") as f:
    inventario = list(csv.DictReader(f))
for curso in ("I", "II", "III", "IV"):
    carpeta = raiz / f"Matematicas_Aplicadas_{curso}"
    recursos = carpeta / "02_Recursos_digitales/Simuladores_y_herramientas"
    filas = [r for r in inventario if r["curso"] == curso]
    propietarios = defaultdict(set)
    for cuaderno in (carpeta / "03_Experimentos_de_aprendizaje/Notebooks").rglob("*.ipynb"):
        documento = json.loads(cuaderno.read_text(encoding="utf-8"))
        for celda in documento["cells"]:
            if celda["cell_type"] == "markdown":
                for nombre in re.findall(r"simuladores/SIP/(\w+)/index\.html", "".join(celda["source"])):
                    propietarios[f"simulador_{nombre}.html"].add(cuaderno.name)
    for fila in filas:
        ruta = recursos / fila["ruta_relativa_a_simuladores"]
        if not ruta.is_file() or hashlib.sha256(ruta.read_bytes()).hexdigest() != fila["sha256"]:
            errores.append(f"{curso}: archivo distinto al inventario {ruta.name}")
            continue
        if len(propietarios[ruta.name]) != 1:
            errores.append(f"{curso}: propietarios de {ruta.name}: {sorted(propietarios[ruta.name])}")
        indice = ruta.parent / ruta.stem.removeprefix("simulador_") / "index.html"
        if not indice.is_file() or '<base href="../">' not in indice.read_text(encoding="utf-8"):
            errores.append(f"{curso}: índice ausente o sin base de recursos {indice}")
        for enlace in re.findall(r'(?:src|href)="(assets/[^"#]+)"', ruta.read_text(encoding="utf-8")):
            if not (ruta.parent / enlace).is_file():
                errores.append(f"{curso}: falta {enlace} para {ruta.name}")
    doc = carpeta / "05_Documentacion_y_archivo"
    for manifiesto in [doc / "SHA256SUMS_ESTUDIANTES.csv"] + ([doc / "MANIFIESTO_ARCHIVOS_SHA256.csv"] if curso == "III" else []):
        with manifiesto.open(encoding="utf-8-sig", newline="") as f:
            for fila in csv.DictReader(f):
                ruta = carpeta / (fila.get("path") or fila.get("ruta"))
                if not ruta.is_file() or hashlib.sha256(ruta.read_bytes()).hexdigest() != fila["sha256"] or ruta.stat().st_size != int(fila["bytes"]):
                    errores.append(f"{curso}: manifiesto desactualizado para {ruta}")
    print(f"{curso}: {len(filas)} SIP, {len(propietarios)} enlaces únicos por nombre")
if errores:
    raise SystemExit("\n".join(errores))
print("Validación SIP completada")
