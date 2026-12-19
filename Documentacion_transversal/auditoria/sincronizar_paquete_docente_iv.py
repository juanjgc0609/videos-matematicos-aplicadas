from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[2]
STUDENT = ROOT / "Matematicas_Aplicadas_IV/03_Experimentos_de_aprendizaje/Notebooks"
TEACHER = ROOT / "Matematicas_Aplicadas_IV/Paquete_Docente/Notebooks"


def headings(notebook: dict) -> dict[str, str]:
    result = {}
    for cell in notebook.get("cells", []):
        if cell.get("cell_type") != "markdown":
            continue
        source = "".join(cell.get("source", []))
        first = next((line for line in source.splitlines() if line.startswith("# ")), None)
        if first:
            result[first] = source
    return result


for student_path in sorted(STUDENT.glob("Unidad_*/Cuaderno_*.ipynb")):
    teacher_path = TEACHER / student_path.name
    if not teacher_path.exists():
        continue
    student = json.loads(student_path.read_text(encoding="utf-8"))
    teacher = json.loads(teacher_path.read_text(encoding="utf-8"))
    h1 = next(
        line
        for cell in student["cells"] if cell.get("cell_type") == "markdown"
        for line in "".join(cell.get("source", [])).splitlines()
        if line.startswith("# Cuaderno ")
    )
    for cell in teacher["cells"]:
        if cell.get("cell_type") != "markdown":
            continue
        lines = "".join(cell.get("source", [])).splitlines()
        for i, line in enumerate(lines):
            if line.startswith("# "):
                lines[i] = h1
                cell["source"] = lines
                break
        else:
            continue
        break

    if student_path.stem.endswith(("Cuaderno_02_modelos_de_edo_de_primer_orden_y_problemas_de_valor_inicial", "Cuaderno_05_aplicaciones_de_edo_y_metodos_de_orden_superior")):
        student_sections = {}
        for cell in student["cells"]:
            if cell.get("cell_type") != "markdown":
                continue
            source = "".join(cell.get("source", []))
            first = next((line for line in source.splitlines() if line.startswith("## ")), None)
            number = re.match(r"## (\d+)\.", first or "")
            if number:
                student_sections[number.group(1)] = source
        for i, cell in enumerate(teacher["cells"]):
            if cell.get("cell_type") != "markdown":
                continue
            source = "".join(cell.get("source", []))
            first = next((line for line in source.splitlines() if line.startswith("## ")), None)
            number = re.match(r"## (\d+)\.", first or "")
            if number and number.group(1) in student_sections:
                teacher["cells"][i]["source"] = student_sections[number.group(1)].splitlines(keepends=True)
    teacher_path.write_text(json.dumps(teacher, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

print("Títulos y desarrollos revisados sincronizados en los cuadernos docentes activos de Aplicadas IV.")
