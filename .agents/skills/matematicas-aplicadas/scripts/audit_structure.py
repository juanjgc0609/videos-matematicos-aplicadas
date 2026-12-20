#!/usr/bin/env python3
"""Read-only structural checks for the four-course repository."""
from __future__ import annotations
import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from pathlib import PurePosixPath

COURSES = [f"Matematicas_Aplicadas_{roman}" for roman in ("I", "II", "III", "IV")]
REQUIRED = ("01_Resultados_de_aprendizaje", "02_Recursos_digitales", "03_Experimentos_de_aprendizaje", "04_Evaluacion_de_resultados", "05_Documentacion_y_archivo")
EXCLUDED = {"Paquete_Docente", "_archivo", "_paquetes_fuente", "_build", "node_modules"}
SIM_RE = re.compile(r"simulador_[a-z0-9_-]+\.html", re.I)
TOC_FILE_RE = re.compile(r"^\s*- file:\s*(.+?)\s*$", re.M)

def path_exists_exact(root: Path, relative: str, tracked: set[str] | None = None) -> bool:
    """Check each path component with exact spelling, including on Windows."""
    if tracked is not None:
        return relative.replace("\\", "/") in tracked
    current = root
    for part in PurePosixPath(relative).parts:
        if part in {"", "."}:
            continue
        try:
            names = {child.name for child in current.iterdir()}
        except OSError:
            return False
        if part not in names:
            return False
        current = current / part
    return current.is_file()

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[4], help="Raíz del repositorio")
    root = parser.parse_args().root.resolve()
    try:
        tracked_paths = set(subprocess.check_output(["git", "ls-files"], cwd=root, text=True, encoding="utf-8").splitlines())
    except (OSError, subprocess.CalledProcessError):
        tracked_paths = None
    errors: list[str] = []
    warnings: list[str] = []
    total_notebooks = 0
    for course_name in COURSES:
        course = root / course_name
        if not course.is_dir():
            errors.append(f"Falta el curso {course_name}")
            continue
        missing = [name for name in REQUIRED if not (course / name).is_dir()]
        if missing:
            warnings.append(f"{course_name}: carpetas de arquitectura ausentes: {', '.join(missing)}")
        config = course / "myst.yml"
        if config.exists():
            config_text = config.read_text(encoding="utf-8")
            for entry in TOC_FILE_RE.findall(config_text):
                entry = entry.strip().strip("'\"")
                if not path_exists_exact(course, f"{course_name}/{entry}", tracked_paths):
                    errors.append(f"{course_name}: ruta MyST inexistente o con mayúsculas distintas: {entry}")
            authors = re.findall(r"^\s+- name:\s*['\"]?(.+?)['\"]?\s*$", config_text, re.M)
            approved_names = {"Aníbal Sosa", "Aníbal Sosa (editor académico)"}
            unexpected = [author for author in authors if author.strip() not in approved_names]
            if unexpected:
                errors.append(f"{course_name}: autores/editoriales fuera del crédito vigente en myst.yml: {', '.join(unexpected)}")
        else:
            warnings.append(f"{course_name}: falta myst.yml; no se comprobó la atribución")
        credits = course / "LICENCIA_Y_CREDITOS.md"
        if not credits.exists():
            warnings.append(f"{course_name}: falta la página de crédito editorial vigente")
        active_notebook_dir = course / "03_Experimentos_de_aprendizaje" / "Notebooks"
        if active_notebook_dir.exists() and (root / "README.md").exists():
            count = sum(1 for p in active_notebook_dir.rglob("*.ipynb") if not EXCLUDED.intersection(p.parts))
            root_readme = (root / "README.md").read_text(encoding="utf-8")
            row = next((line for line in root_readme.splitlines() if f"Matemáticas Aplicadas {course_name.rsplit('_', 1)[-1]}" in line), "")
            stated = re.search(r"\|\s*(\d+)\s+cuadernos", row)
            if stated and int(stated.group(1)) != count:
                warnings.append(f"{course_name}: README declara {stated.group(1)} cuadernos y la ruta activa tiene {count}")
        active_roots = [course / "03_Experimentos_de_aprendizaje", course / "04_Evaluacion_de_resultados"]
        notebooks: list[Path] = []
        for folder in active_roots:
            if folder.exists():
                notebooks.extend(p for p in folder.rglob("*.ipynb") if not EXCLUDED.intersection(p.parts))
        owners: dict[str, set[str]] = defaultdict(set)
        referenced: set[str] = set()
        for notebook in sorted(set(notebooks)):
            total_notebooks += 1
            try:
                data = json.loads(notebook.read_text(encoding="utf-8"))
            except Exception as exc:  # malformed/not UTF-8 notebook is actionable
                errors.append(f"{notebook.relative_to(root)}: notebook inválido: {exc}")
                continue
            for cell in data.get("cells", []):
                if cell.get("cell_type") != "markdown":
                    continue
                source = cell.get("source", "")
                text = "".join(source) if isinstance(source, list) else source
                for simulator in SIM_RE.findall(text):
                    referenced.add(simulator)
                    owners[simulator.casefold()].add(notebook.name)
        shared = {name: sorted(names) for name, names in owners.items() if len(names) > 1}
        if shared:
            for name, names in shared.items():
                errors.append(f"{course_name}: simulador {name} está enlazado desde varios notebooks: {', '.join(names)}")
        sim_dir = course / "02_Recursos_digitales" / "Simuladores_y_herramientas"
        if sim_dir.is_dir():
            pages = {p.name for p in sim_dir.glob("*.html")}
            for name in sorted(referenced - pages):
                errors.append(f"{course_name}: referencia a simulador inexistente: {name}")
            for name in sorted(pages - referenced):
                warnings.append(f"{course_name}: simulador no enlazado desde notebooks activos: {name}")
        elif referenced:
            errors.append(f"{course_name}: hay enlaces a simuladores pero falta {sim_dir.relative_to(root)}")
        print(f"{course_name}: {len(notebooks)} notebooks activos; {len(referenced)} simuladores enlazados")
    print()
    print(f"Resultado: {total_notebooks} notebooks inspeccionados")
    for warning in warnings:
        print(f"AVISO: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    print(f"{len(errors)} errores; {len(warnings)} avisos")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
