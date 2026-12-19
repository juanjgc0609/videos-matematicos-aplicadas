from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[2]

for course in "I II III IV".split():
    folder = ROOT / f"Matematicas_Aplicadas_{course}"
    lab_roots = [folder / "03_Experimentos_de_aprendizaje/Laboratorios", folder / "Paquete_Docente/Laboratorios"]
    for lab_root in lab_roots:
        if not lab_root.exists():
            continue
        for path in lab_root.glob("Laboratorio_*.ipynb"):
            notebook = json.loads(path.read_text(encoding="utf-8"))
            changed = False
            for cell in notebook.get("cells", []):
                if cell.get("cell_type") != "markdown":
                    continue
                source = "".join(cell.get("source", []))
                updated = re.sub(r"[^\n.]*\[catálogo de videos\]\([^)]*\)[^.]*\.?", "", source, flags=re.I)
                if updated != source:
                    cell["source"] = updated.splitlines(keepends=True)
                    changed = True
            if changed:
                path.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

course = ROOT / "Matematicas_Aplicadas_I/03_Experimentos_de_aprendizaje/Notebooks"
for number, filename, title in (
    (13, "V000_reproductor.html", "Derivadas y tasa de cambio"),
    (19, "V001_reproductor.html", "Integrales y acumulación"),
):
    path = next(course.rglob(f"Cuaderno_{number:02d}_*.ipynb"))
    notebook = json.loads(path.read_text(encoding="utf-8"))
    block = (
        f"## Video de apoyo: {title}\n\n"
        f":::\u007biframe\u007d https://juanjgc0609.github.io/videos-matematicos-aplicadas/Matematicas_Aplicadas_I/videos/{filename}\n"
        f":width: 100%\n:title: Reproductor de video: {title}\n\n:::\n"
    )
    video_cell = next((cell for cell in notebook["cells"] if cell.get("cell_type") == "markdown" and "Video de apoyo" in "".join(cell.get("source", []))), None)
    if video_cell:
        video_cell["source"] = block.splitlines(keepends=True)
        path.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

print("Enlaces a videos y laboratorios depurados.")
