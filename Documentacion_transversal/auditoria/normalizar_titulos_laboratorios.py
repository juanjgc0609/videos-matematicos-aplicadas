from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
TITLES = {
    "II": (
        "Transformaciones lineales y cadenas de Markov",
        "Geometría del gradiente y optimización",
        "Integración múltiple y Monte Carlo",
    ),
    "III": (
        "Condicionamiento y análisis de perturbaciones",
        "Proyecciones, ajuste y validación",
        "Problemas inversos, regularización y PCA",
    ),
    "IV": (
        "EDO y métodos numéricos de orden superior",
        "Sistemas lineales, estabilidad y rigidez",
        "Equilibrios no lineales y calibración",
    ),
}

for course, titles in TITLES.items():
    folder = ROOT / f"Matematicas_Aplicadas_{course}"
    for base in (folder / "03_Experimentos_de_aprendizaje/Laboratorios", folder / "Paquete_Docente/Laboratorios"):
        for number, title in enumerate(titles, start=1):
            path = next(base.glob(f"Laboratorio_{number:02d}_*.ipynb"))
            notebook = json.loads(path.read_text(encoding="utf-8"))
            for cell in notebook.get("cells", []):
                if cell.get("cell_type") != "markdown":
                    continue
                lines = "".join(cell.get("source", [])).splitlines()
                heading = next((i for i, line in enumerate(lines) if line.startswith("# Laboratorio ")), None)
                if heading is not None:
                    lines[heading] = f"# Laboratorio {number}. {title}"
                    cell["source"] = lines
                    break
            path.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

print("Títulos de laboratorios unificados en los paquetes estudiantiles y docentes.")
