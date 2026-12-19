from pathlib import Path
import json
import re


ROOT = Path(__file__).resolve().parents[2]
COURSES = ("I", "II", "III", "IV")
BASE = "https://juanjgc0609.github.io/videos-matematicos-aplicadas"
SUMMARIES = {
    "I": "Fundamentos de cálculo, aproximación y métodos numéricos para problemas de ingeniería y ciencias.",
    "II": "Álgebra lineal, cálculo multivariable, optimización e integración múltiple para la modelación de problemas aplicados.",
    "III": "Álgebra lineal numérica, problemas inversos y análisis de datos para aplicaciones de ingeniería y ciencias.",
    "IV": "Ecuaciones diferenciales ordinarias, estabilidad y calibración de modelos dinámicos.",
}
INTRODUCTIONS = {
    "I": "Durante el semestre se estudian sucesiones y aproximaciones, métodos para raíces e interpolación, derivadas y optimización, integración y modelos diferenciales.",
    "II": "El curso avanza desde vectores, matrices y datos hasta el cálculo multivariable, la optimización y la integración sobre regiones planas y espaciales.",
    "III": "El curso desarrolla sistemas lineales, subespacios y ortogonalidad, mínimos cuadrados, métodos espectrales, problemas inversos y análisis de datos.",
    "IV": "El curso parte de ecuaciones diferenciales ordinarias y problemas de valor inicial, y avanza hacia sistemas dinámicos, estabilidad, métodos numéricos y calibración.",
}
WORDS = {"I": "veinte", "II": "once", "III": "once", "IV": "dieciséis"}
SIMULATOR_TITLES = {
    "simulador_convergencia_error": "Convergencia y error de aproximaciones",
    "simulador_derivada": "Derivada y aproximación local",
    "simulador_edo_separable": "Ecuaciones diferenciales separables",
    "simulador_integral_cuadratura": "Integración y cuadratura",
    "simulador_interpolacion": "Interpolación de funciones",
    "simulador_optimizacion_1d": "Optimización en una variable",
    "simulador_raices": "Búsqueda de raíces",
    "simulador_gradiente_superficies": "Gradiente y superficies",
    "simulador_integracion_multiple": "Integración múltiple",
    "simulador_markov": "Cadenas de Markov",
    "simulador_optimizacion_multivariable": "Optimización multivariable",
    "simulador_transformaciones": "Transformaciones lineales",
    "simulador_condicionamiento": "Condicionamiento de sistemas lineales",
    "simulador_espectro_svd": "Valores singulares y SVD",
    "simulador_pca": "Componentes principales",
    "simulador_proyecciones_ajuste": "Proyecciones y ajuste de datos",
    "simulador_regularizacion": "Regularización de problemas inversos",
    "simulador_calibracion_dinamica": "Calibración de modelos dinámicos",
    "simulador_edo_campos": "Campos de direcciones",
    "simulador_heun_rk4": "Métodos de Euler, Heun y Runge–Kutta",
    "simulador_lyapunov_bifurcaciones": "Estabilidad y bifurcaciones",
    "simulador_no_lineal": "Equilibrios y nulclinas",
    "simulador_rigidez": "Rigidez y estabilidad numérica",
    "simulador_sistemas_lineales": "Sistemas lineales y retratos de fase",
}
EMOJI_RE = re.compile("[\\U0001F000-\\U0001FAFF\\u2600-\\u27BF]")


def write(path: Path, text: str) -> None:
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def public_calendar(course: str, path: Path) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("| Semana | Unidad y cuadernos"))
    rows = []
    for line in lines[start + 1 :]:
        if not line.startswith("|"):
            break
        parts = [item.strip() for item in line.strip("|").split("|")]
        if len(parts) < 5 or parts[0].startswith("---"):
            continue
        week, unit, meeting_a, meeting_b, evaluation = parts[:5]
        manual_units = {
            "I": {"1": "U1 — Cuadernos 1–3", "2": "U1 — Cuadernos 4–7", "3": "U1 — Cuadernos 5–6 y 8", "4": "U1 — Cuaderno 8", "5": "U1 — Cuadernos 8–10", "6": "U1 — Cuadernos 9–12"},
        }
        unit = manual_units.get(course, {}).get(week, unit)
        cutoff = meeting_b.find(". Se asigna")
        if cutoff >= 0:
            meeting_b = meeting_b[:cutoff]
        meeting_b = re.split(r"\.\s*(?:[Ss]e asigna|[Cc]ierre de \*\*Entrega|[Cc]ierre de \*\*Colab)", meeting_b)[0]
        content = f"{meeting_a.rstrip('.')}. {meeting_b.rstrip('.')}".replace(";", ".")
        content = re.sub(r"\s+", " ", content)
        content = content.replace(". .", ".").replace("notebooks", "cuadernos")
        content = content.replace(" (instrumento reservado)", "")
        content = re.sub(r"\. Sin contenidos de U\d+ ni entrega ordinaria\.?", "", content)
        content = re.sub(r"\*\*Colab (\d+)\*\*", r"**Entrega \1**", content)
        content = re.sub(r"\bColab (\d+)\b", r"Entrega \1", content)
        evaluation = re.sub(r"\*\*Colab (\d+)\*\*", r"**Entrega \1**", evaluation)
        evaluation = re.sub(r"\bColab (\d+)\b", r"Entrega \1", evaluation).replace(";", ".")
        evaluation = re.sub(r"\. Sin contenidos de U\d+ ni entrega ordinaria\.?", "", evaluation)
        content = re.sub(r"\.(\s+)([a-záéíóúñ])", lambda m: "." + m.group(1) + m.group(2).upper(), content)
        evaluation = re.sub(r"\.(\s+)([a-záéíóúñ])", lambda m: "." + m.group(1) + m.group(2).upper(), evaluation)
        rows.append(f"| {week} | {unit.replace('·', '—')} | {content} | {evaluation} |")
    body = "\n".join(rows)
    write(
        ROOT / f"Matematicas_Aplicadas_{course}/04_Evaluacion_de_resultados/Calendario_academico.md",
        f"""# Calendario académico

Secuencia semanal de contenidos, actividades y entregas de Matemáticas Aplicadas {course}. La organización puede ajustarse de acuerdo con el desarrollo del curso.

| Semana | Unidad y cuadernos | Contenidos y actividades | Entregas y evaluaciones |
|---:|---|---|---|
{body}

Las entregas se identifican por su función académica. Google Colab es el entorno de trabajo cuando una actividad requiere ejecución computacional.""",
    )


def ordered_toc(course: str, config: Path) -> None:
    folder = config.parent
    lines = config.read_text(encoding="utf-8").splitlines()
    toc_start = next(i for i, line in enumerate(lines) if line == "  toc:")
    toc_end = next(i for i in range(toc_start + 1, len(lines)) if lines[i] == "site:")
    toc = lines[toc_start + 1 : toc_end]
    unit_blocks = []
    for i, line in enumerate(toc):
        if line.startswith("    - title: Unidad"):
            end = next((j for j in range(i + 1, len(toc)) if toc[j].startswith("    - ")), len(toc))
            unit_blocks.append((line.strip().split("Unidad ", 1)[1], toc[i + 1 : end]))
    unit_titles = [title for title, _ in unit_blocks]
    unit_labels = ["Unidad " + title.split(".", 1)[0] for title in unit_titles]
    if len(unit_blocks) != 3:
        raise ValueError(f"Se esperaban tres unidades en {config}")

    all_files = [re.search(r"file: (.+)$", line).group(1) for line in toc if re.search(r"file: (.+)$", line)]
    for subdir in ("04_Evaluacion_de_resultados/Entregas", "04_Evaluacion_de_resultados/Evaluaciones"):
        directory = folder / subdir
        if directory.exists():
            all_files.extend(str(path.relative_to(folder)).replace("\\", "/") for path in directory.glob("Entrega*.ipynb"))
    by_key = {}
    for file in all_files:
        base = Path(file).stem
        notebook = re.search(r"Cuaderno_0*(\d+)", base, re.I)
        delivery = re.search(r"Entrega_0*(\d+)", base, re.I)
        if notebook:
            by_key[f"c{int(notebook.group(1))}"] = file
        elif delivery:
            by_key[f"e{int(delivery.group(1))}"] = file

    sequences = {
        "I": (("c1", "c2", "c3", "e1", "c4", "c5", "c6", "c7", "c8", "e2", "c9", "c10", "e3", "c11", "c12"),
              ("c13", "c14", "c15", "c16", "e4", "c17", "c18", "e5"), ("c19", "e6", "c20", "e7")),
        "II": (("c1", "e1", "c2", "e2", "c3", "e3"), ("c4", "e4", "c5", "c6", "e5", "c7"),
               ("c8", "e6", "c9", "c10", "e7", "c11")),
        "III": (("c1", "e1", "c2", "e2", "c3", "e3"), ("c4", "e4", "c5", "c6", "e5", "c7", "c8"),
                ("c9", "e6", "c10", "e7", "c11")),
        "IV": (("c1", "c2", "e1", "c3", "c4", "c5", "e2"),
               ("c6", "c7", "e3", "c8", "e4", "c9", "c10", "c11"),
               ("c12", "c13", "e5", "c14", "e6", "c15", "e7", "c16")),
    }
    new_lines = [
        "    - file: README.md",
        "    - file: 01_Resultados_de_aprendizaje/README.md",
        "    - file: 02_Recursos_digitales/README.md",
        "    - file: 02_Recursos_digitales/Simuladores_y_herramientas/README.md",
        "    - title: Calendario y lecturas",
        "      children:",
        "        - file: 04_Evaluacion_de_resultados/Calendario_academico.md",
        "        - file: 05_Documentacion_y_archivo/BIBLIOGRAFIA_Y_MAPA_DE_LECTURAS.md",
    ]
    for index, (title, _) in enumerate(unit_blocks):
        new_lines.append(f"    - title: Unidad {title}")
        new_lines.append("      children:")
        for key in sequences[course][index]:
            file = by_key.get(key)
            if file:
                new_lines.append(f"        - file: {file}")
    if course == "III":
        complement_file = next((str(path.relative_to(folder)).replace("\\", "/") for path in folder.glob("03_Experimentos_de_aprendizaje/Notebooks/Complementario/*.ipynb")), None)
        if complement_file:
            new_lines.extend([
                "    - title: Material complementario",
                "      children:",
                f"        - file: {complement_file}",
            ])
    project = next((f for f in all_files if "/Proyecto/" in f), None)
    if project:
        new_lines.append(f"    - file: {project}")
    labs = []
    lab_block = next((i for i, line in enumerate(toc) if "title: Laboratorios" in line or "title: Laboratorios guiados" in line), None)
    if lab_block is not None:
        for line in toc[lab_block + 1 :]:
            if line.startswith("    - "):
                break
            if line.startswith("        - file:"):
                labs.append(line)
    if labs:
        new_lines.extend(["    - title: Laboratorios", "      children:", *labs])
    lines = lines[: toc_start + 1] + new_lines + lines[toc_end:]
    config.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def normalize_notebooks(course: str, folder: Path) -> None:
    simulator_names = {file.name for file in (folder / "02_Recursos_digitales/Simuladores_y_herramientas").glob("*.html")}
    notebook_roots = [
        folder / "03_Experimentos_de_aprendizaje/Notebooks",
        folder / "03_Experimentos_de_aprendizaje/Laboratorios",
        folder / "04_Evaluacion_de_resultados/Entregas",
        folder / "04_Evaluacion_de_resultados/Evaluaciones",
        folder / "Paquete_Docente/Notebooks",
        folder / "Paquete_Docente/Entregas",
        folder / "Paquete_Docente/Evaluaciones",
        folder / "Paquete_Docente/Laboratorios",
    ]
    student_titles = {}
    for source_path in (folder / "03_Experimentos_de_aprendizaje/Notebooks").rglob("Cuaderno_*.ipynb"):
        source_nb = json.loads(source_path.read_text(encoding="utf-8"))
        source_title = next((line for cell in source_nb["cells"] if cell.get("cell_type") == "markdown" for line in "".join(cell.get("source", [])).splitlines() if line.startswith("# Cuaderno ")), None)
        if source_title:
            student_titles[source_path.stem] = source_title
    for notebook_root in notebook_roots:
        if not notebook_root.exists():
            continue
        for path in notebook_root.rglob("*.ipynb"):
            notebook = json.loads(path.read_text(encoding="utf-8"))
            dirty = False
            match = re.search(r"Cuaderno_0*(\d+)", path.stem, re.I)
            delivery = re.search(r"Entrega[_-]?0*(\d+)", path.stem, re.I)
            lab = re.search(r"Laboratorio[_-]?0*(\d+)", path.stem, re.I)
            for cell in notebook.get("cells", []):
                source = "".join(cell.get("source", []))
                if cell.get("cell_type") == "markdown":
                    original_source = source
                    source = EMOJI_RE.sub("", source)
                    source = re.sub(r"\s*También se encuentra en `[^`]*`\.?", "", source)
                    source = re.sub(r"[^\n.]*\[catálogo de videos\]\([^)]*\)[^.]*\. ?", "", source, flags=re.I)
                    source = re.sub(
                        r"\]\((?:\.\./)+02_Recursos_digitales/Simuladores_y_herramientas/([^)#]+\.html)\)",
                        lambda m: f"]({BASE}/{folder.name}/simuladores/{m.group(1)})" if m.group(1) in simulator_names else m.group(0),
                        source,
                    )
                    if match and path.parent != folder / "Paquete_Docente/Notebooks" and re.search(r"^# ", source, re.M):
                        lines = source.splitlines()
                        title_line = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
                        if title_line is not None:
                            existing = re.sub(r"^#\s*Cuaderno\s+\d+\s*[.:—–-]?\s*", "", lines[title_line], flags=re.I)
                            if existing == lines[title_line]:
                                existing = lines[title_line][2:].strip()
                            lines[title_line] = f"# Cuaderno {int(match.group(1))}. {existing}"
                            source = "\n".join(lines)
                    elif match and path.parent == folder / "Paquete_Docente/Notebooks" and path.stem in student_titles:
                        lines = source.splitlines()
                        title_line = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
                        if title_line is not None:
                            lines[title_line] = student_titles[path.stem]
                            source = "\n".join(lines)
                    elif delivery and re.search(r"^# ", source, re.M):
                        lines = source.splitlines()
                        title_line = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
                        if title_line is not None:
                            existing = re.sub(r"^#\s*(?:Entrega|Colab)\s+\d+\s*[.:—–-]?\s*", "", lines[title_line], flags=re.I)
                            if existing == lines[title_line]:
                                existing = lines[title_line][2:].strip()
                            lines[title_line] = f"# Entrega {int(delivery.group(1)):02d}. {existing}"
                            source = "\n".join(lines)
                    elif lab and not re.search(r"^# ", source, re.M):
                        title = re.sub(r"^Laboratorio[_-]?0*\d+[_-]?", "", path.stem, flags=re.I).replace("_", " ").replace("-", " ")
                        title = title[:1].upper() + title[1:]
                        source = f"# Laboratorio {int(lab.group(1)):02d}. {title}\n\n" + source
                    if source != original_source:
                        cell["source"] = source.splitlines(keepends=True)
                        dirty = True
            if dirty:
                path.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

    if course == "I":
        for number, filename, label in (
            (13, "V000_final_1080p30.mp4", "Derivadas y tasa de cambio"),
            (19, "V001_final_1080p30.mp4", "Integrales y acumulación"),
        ):
            path = next((folder / "03_Experimentos_de_aprendizaje/Notebooks").rglob(f"Cuaderno_{number:02d}_*.ipynb"))
            notebook = json.loads(path.read_text(encoding="utf-8"))
            dirty = False
            block = (
                f"## Video de apoyo: {label}\n\n"
                f"![Video de apoyo: {label}](../../../02_Recursos_digitales/Videos/Finales/{filename})"
            )
            existing = next((cell for cell in notebook.get("cells", []) if cell.get("cell_type") == "markdown" and "Video de apoyo" in "".join(cell.get("source", []))), None)
            if existing:
                source_lines = block.splitlines(keepends=True)
                source_lines[-1] += "\n"
                if "".join(existing.get("source", [])) != "".join(source_lines):
                    existing["source"] = source_lines
                    dirty = True
            else:
                first_markdown = next(i for i, cell in enumerate(notebook["cells"]) if cell.get("cell_type") == "markdown")
                notebook["cells"].insert(first_markdown + 1, {
                    "cell_type": "markdown",
                    "metadata": {},
                    "source": block.splitlines(keepends=True),
                })
                notebook["cells"][first_markdown + 1]["source"][-1] += "\n"
                dirty = True
            if dirty:
                path.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


for course in COURSES:
    folder = ROOT / f"Matematicas_Aplicadas_{course}"
    old_home = (folder / "README.md").read_text(encoding="utf-8")
    affiliation = re.search(r"\*\*Universidad Icesi[^\n]+", old_home)
    affiliation = affiliation.group(0) if affiliation else f"**Universidad Icesi · Matemáticas Aplicadas {course}**"
    write(
        folder / "README.md",
        f"""# Matemáticas Aplicadas {course}

{affiliation}
{SUMMARIES[course]}

{INTRODUCTIONS[course]} Los {WORDS[course]} cuadernos presentan los contenidos en la secuencia de aprendizaje del curso.

## Comienza aquí

- [Resultados de aprendizaje](01_Resultados_de_aprendizaje/README.md)
- [Calendario académico](04_Evaluacion_de_resultados/Calendario_academico.md)
- [Cuadernos y laboratorios](03_Experimentos_de_aprendizaje/README.md)
- [Entregas y proyecto](04_Evaluacion_de_resultados/README.md)
- [Simuladores interactivos](02_Recursos_digitales/Simuladores_y_herramientas/README.md)

Los videos disponibles están incorporados en los cuadernos relacionados con cada tema.""",
    )

    outcomes = folder / "01_Resultados_de_aprendizaje/README.md"
    old_outcomes = outcomes.read_text(encoding="utf-8")
    bullet_rows = re.findall(r"^- \*\*RA\d+\..*$", old_outcomes, re.M)
    write(
        outcomes,
        "# Resultados de aprendizaje\n\n"
        f"Al finalizar Matemáticas Aplicadas {course}, el estudiante podrá:\n\n"
        + "\n".join(bullet_rows)
        + "\n\nEstos resultados orientan el trabajo con los cuadernos, las actividades y los problemas aplicados del curso.",
    )

    write(
        folder / "02_Recursos_digitales/README.md",
        "# Recursos digitales\n\n"
        "Explora los conceptos del curso mediante aplicaciones interactivas. Los videos disponibles acompañan los cuadernos en los que se estudia cada tema.\n\n"
        "- [Abrir simuladores interactivos](Simuladores_y_herramientas/README.md)",
    )
    simulator_dir = folder / "02_Recursos_digitales/Simuladores_y_herramientas"
    rows = []
    for file in sorted(simulator_dir.glob("*.html")):
        title = SIMULATOR_TITLES.get(file.stem, file.stem.replace("simulador_", "").replace("_", " ").capitalize())
        url = f"{BASE}/{folder.name}/simuladores/{file.name}"
        rows.append(f"| [{title}]({url}) | [Abrir simulador]({url}) |")
    write(
        simulator_dir / "README.md",
        "# Simuladores interactivos\n\n"
        "Estas herramientas permiten explorar conceptos, modificar parámetros y contrastar conjeturas. Úsalas junto con las explicaciones y actividades de los cuadernos.\n\n"
        "| Recurso | Acceso |\n|---|---|\n"
        + "\n".join(rows),
    )

    public_calendar(course, folder / "05_Documentacion_y_archivo/DISTRIBUCION_PROPUESTA_16_SEMANAS.md")
    ordered_toc(course, folder / "myst.yml")
    normalize_notebooks(course, folder)

print("Vistas estudiantiles y calendarios preparados para Matemáticas Aplicadas I–IV.")
