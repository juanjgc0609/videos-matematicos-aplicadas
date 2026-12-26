"""Normaliza la presentación estudiantil de los cuatro cursos."""
from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parents[2]
COURSES = ("I", "II", "III", "IV")
BASE = "https://juanjgc0609.github.io/videos-matematicos-aplicadas"


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, text):
    path.write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")


def section(title, content, css):
    return f"::::{{div}}\n:class: {css}\n\n**{title}**\n\n{content}\n::::\n"


def convert_tables(text):
    # Preserve Markdown in the cells so that links, emphasis and math still render.
    pattern = r"(?m)^\|[^\n]+\n\|[ :|\-]+\|\n(?:\|[^\n]+(?:\n|$))+"
    def replace(match):
        lines = match.group().strip().splitlines()
        cells = lambda line: [v.strip() for v in line.strip().strip("|").split("|")]
        labels = cells(lines[0])
        blocks = []
        for line in lines[2:]:
            values = cells(line)
            if len(values) != len(labels):
                raise ValueError(f"Tabla irregular: {line}")
            title = values[0]
            if labels[0].lower() == "cuaderno" and title.isdigit():
                title = f"Cuaderno {title}"
            elif labels[0].lower() == "unidad" and title.isdigit():
                title = f"Unidad {title}"
            blocks.append(section(title, "\n\n".join(
                f"**{label}.** {value}" for label, value in zip(labels[1:], values[1:])
            ), "academic-card"))
        return "\n".join(blocks) + "\n"
    return re.sub(pattern, replace, text)


def calendar(text):
    pattern = r'<div class="calendar-scroll"[^>]*>.*?</tbody></table></div>'
    match = re.search(pattern, text, re.S)
    if not match:
        return convert_tables(text)
    weeks = []
    for row in re.findall(r"<tr data-unit=.*?</tr>", match.group(), re.S):
        week = re.search(r'class="calendar-week">(.*?)</span>', row, re.S).group(1)
        fields = re.findall(r'<td class="calendar-col-\d">(.*?)</td>', row, re.S)
        if len(fields) != 4:
            raise ValueError("Fila de calendario inesperada")
        fields = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in fields]
        unit, first, second, work = fields
        weeks.append(
            f":::::{{div}}\n:class: calendar-week-card\n\n### Semana {week}\n\n"
            f"**{unit}**\n\n::::{{div}}\n:class: calendar-classes\n\n"
            f":::{{div}}\n:class: calendar-class\n\n**Clase 1**\n\n{first}\n:::\n\n"
            f":::{{div}}\n:class: calendar-class\n\n**Clase 2**\n\n{second}\n:::\n::::\n\n"
            f"**Trabajo académico.** {work}\n:::::\n"
        )
    if not weeks:
        raise ValueError("Calendario sin semanas")
    return convert_tables(text[:match.start()] + "\n\n".join(weeks) + text[match.end():])


def organization(text, config):
    if "## Organización curricular" in text:
        return text
    units = {}
    for row in re.findall(r"<tr data-unit=.*?</tr>", text, re.S):
        week = int(re.search(r'class="calendar-week">(\d+)', row).group(1))
        label = re.search(r'<td class="calendar-col-1">(.*?)</td>', row, re.S).group(1)
        label = html.unescape(re.sub(r"<[^>]+>", "", label))
        match = re.match(r"([1-3])\.|Cierre de Unidad ([1-3])", label)
        if match:
            units.setdefault(int(match.group(1) or match.group(2)), []).append(week)
    blocks = []
    for match in re.finditer(r"(?ms)^    - title: Unidad (\d+)\. (.*?)(?=^    - (?:title|file):|\Z)", config):
        number, title = int(match.group(1)), match.group(2).splitlines()[0]
        notebooks = [int(n) for n in re.findall(r"Cuaderno_(\d+)", match.group())]
        weeks = units.get(number, [])
        if not notebooks or not weeks:
            raise ValueError(f"Unidad sin cuadernos o semanas: {number}")
        blocks.append(section(f"Unidad {number}. {title}",
            f"**Semanas.** {min(weeks)}–{max(weeks)}\n\n"
            f"**Cuadernos.** {min(notebooks)}–{max(notebooks)}", "academic-card"))
    if len(blocks) != 3:
        raise ValueError("Se esperaban tres unidades")
    return text + "\n\n## Organización curricular\n\n" + "\n".join(blocks)


def main():
    for roman in COURSES:
        course = ROOT / f"Matematicas_Aplicadas_{roman}"
        home = course / "README.md"
        original = read(home)
        intro = re.split(r"\n(?:\*\*Editor académico|## Resultados de aprendizaje)", original, maxsplit=1)[0]
        results = read(course / "01_Resultados_de_aprendizaje/README.md").split("\n", 1)[1].strip()
        license_text = read(course / "LICENCIA_Y_CREDITOS.md").split("\n", 1)[1].strip()
        license_text = re.sub(r"(?m)^## ", "### ", license_text)
        license_text = license_text.replace("  \n", "\n\n")
        write(home, f"{intro.strip()}\n\n## Resultados de aprendizaje\n\n{results}\n\n"
              f"## Licencia y créditos editoriales\n\n{license_text}")

        myst = course / "myst.yml"
        config = read(myst)
        config = re.sub(r"(?m)^    - file: (?:LICENCIA_Y_CREDITOS.md|01_Resultados_de_aprendizaje/README.md)\n", "", config)
        config = re.sub(r'logo_text: Matemáticas Aplicadas [IV]+', 'logo_text: Menú de cursos', config)
        if "Videos_disponibles.md" not in config:
            config = config.replace("    - file: 02_Recursos_digitales/README.md\n",
                "    - file: 02_Recursos_digitales/README.md\n"
                "      children:\n        - file: 02_Recursos_digitales/Videos_disponibles.md\n")
        write(myst, config)

        resource = course / "02_Recursos_digitales"
        write(resource / "README.md", f"""# Recursos digitales

Explora los modelos en los simuladores y consulta los videos conceptuales del curso.

- [Ir a los simuladores interactivos]({BASE}/Matematicas_Aplicadas_{roman}/simuladores/SIP/index.html)
- [Ir a los videos](Videos_disponibles.md)
""")
        videos = "# Videos conceptuales\n\n"
        if roman == "I":
            videos += (f"- [V000. Derivadas y tasa de cambio]({BASE}/Matematicas_Aplicadas_I/videos/V000_reproductor.html)\n"
                       f"- [V001. Integrales y acumulación]({BASE}/Matematicas_Aplicadas_I/videos/V001_reproductor.html)\n")
        else:
            videos += "Todavía no hay videos disponibles para este curso.\n"
        write(resource / "Videos_disponibles.md", videos)

        cal = course / "04_Evaluacion_de_resultados/Calendario_academico.md"
        def fix_div_classes(text):
            return re.sub(r"(?m)^(:{3,5})\{div\} (calendar-week-card|calendar-classes|calendar-class|academic-card)$",
                          r"\1{div}\n:class: \2\n", text)
        write(cal, fix_div_classes(calendar(organization(read(cal), config))))
        bib = course / "05_Documentacion_y_archivo/BIBLIOGRAFIA_Y_MAPA_DE_LECTURAS.md"
        write(bib, fix_div_classes(convert_tables(read(bib))))
        css = course / "_static/icesi.css"
        marker = "/* Academic reading layout shared by the four course sites. */"
        styles = read(css).split(marker, 1)[0].rstrip()
        write(css, styles + "\n\n" + read(ROOT / "Documentacion_transversal/sitio/academic-layout.css"))


if __name__ == "__main__":
    main()
