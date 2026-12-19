from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[2]
COURSE = ROOT / "Matematicas_Aplicadas_IV"
OLD_TO_NEW = {
    "Colab_01_EDO_lineales_modelacion.ipynb": "Entrega_01_modelacion_EDO_lineales.ipynb",
    "Colab_02_Heun_RK4_convergencia.ipynb": "Entrega_02_Heun_RK4_convergencia.ipynb",
    "Colab_03_sistemas_lineales_espectro.ipynb": "Entrega_03_sistemas_lineales_espectro.ipynb",
    "Colab_04_retratos_fase_Euler_sistemas.ipynb": "Entrega_04_retratos_fase_Euler_sistemas.ipynb",
    "Colab_05_calibracion_dinamica.ipynb": "Entrega_05_calibracion_dinamica.ipynb",
    "Colab_06_no_linealidad_energia.ipynb": "Entrega_06_no_linealidad_energia.ipynb",
    "Colab_07_bifurcaciones_transcriticas_pitchfork.ipynb": "Entrega_07_bifurcaciones_transcriticas_pitchfork.ipynb",
}


def new_title(old: str, number: int) -> str:
    title = re.sub(r"^#\s*Colab\s+\d+\s*[—–:-]\s*", "", old.strip(), flags=re.I)
    title = re.sub(r"^#\s*Entrega\s+\d+\s*[.:—–-]?\s*", "", old.strip(), flags=re.I) if old.lstrip().lower().startswith("# entrega") else title
    return f"# Entrega {number:02d}. {title}"


for base in (COURSE / "04_Evaluacion_de_resultados/Evaluaciones", COURSE / "Paquete_Docente/Evaluaciones"):
    for old_name, new_name in OLD_TO_NEW.items():
        old_path, new_path = base / old_name, base / new_name
        if old_path.exists():
            old_path.rename(new_path)
        if not new_path.exists():
            raise FileNotFoundError(new_path)
        notebook = json.loads(new_path.read_text(encoding="utf-8"))
        number = int(re.search(r"_(\d+)_", new_name).group(1))
        for cell in notebook.get("cells", []):
            if cell.get("cell_type") != "markdown":
                continue
            source = "".join(cell.get("source", []))
            if source.lstrip().startswith("# Colab") or source.lstrip().startswith("# Entrega"):
                lines = source.splitlines()
                first = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
                if first is not None:
                    lines[first] = new_title(lines[first], number)
                    cell["source"] = lines
            else:
                cell["source"] = re.sub(r"\bColab (\d+)\b", r"Entrega \1", source).splitlines(keepends=True)
        metadata = notebook.get("metadata", {}).get("colab", {})
        if "name" in metadata:
            metadata["name"] = new_name.removesuffix(".ipynb").replace("_", " ")
        new_path.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

for file in COURSE.rglob("*"):
    if not file.is_file() or file.suffix not in {".md", ".yml", ".csv"}:
        continue
    if "_archivo" in file.parts or "_build" in file.parts or ".venv" in file.parts:
        continue
    text = file.read_text(encoding="utf-8", errors="replace")
    updated = text
    for old_name, new_name in OLD_TO_NEW.items():
        updated = updated.replace(old_name, new_name)
    updated = re.sub(r"\bColab (\d+)\b", r"Entrega \1", updated)
    if updated != text:
        file.write_text(updated, encoding="utf-8", newline="\n")

print("Entregas 1–7 de Aplicadas IV normalizadas en los paquetes estudiantil y docente.")
