from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
RENAMES = {
    "I": {
        **{f"Entrega_{n}_": f"Entrega_{n:02d}_" for n in range(1, 8)},
    },
    "II": {"MA_II-Entrega_": "Entrega_"},
    "III": {
        "Entrega_01.ipynb": "Entrega_01_sistemas_lineales_rango_condicionamiento.ipynb",
        "Entrega_02.ipynb": "Entrega_02_subespacios_bases_independencia.ipynb",
        "Entrega_03.ipynb": "Entrega_03_ortogonalidad_proyecciones_QR.ipynb",
        "Entrega_04.ipynb": "Entrega_04_minimos_cuadrados.ipynb",
        "Entrega_05.ipynb": "Entrega_05_ajuste_datos_validacion.ipynb",
        "Entrega_06.ipynb": "Entrega_06_valores_propios_SVD.ipynb",
        "Entrega_07.ipynb": "Entrega_07_problemas_inversos_regularizacion.ipynb",
    },
    "IV": {},
}


for course, rules in RENAMES.items():
    folder = ROOT / f"Matematicas_Aplicadas_{course}"
    mapping = {}
    for file in list(folder.rglob("*.ipynb")):
        if any(part in {"_archivo", "_build", ".venv"} for part in file.parts):
            continue
        new_name = file.name
        for old, new in rules.items():
            if old.endswith(".ipynb"):
                if new_name == old:
                    new_name = new
            elif old in new_name:
                new_name = new_name.replace(old, new)
        new_name = re.sub(r"Laboratorio_([1-9])_", r"Laboratorio_0\1_", new_name)
        if new_name != file.name:
            mapping[file.name] = new_name
            target = file.with_name(new_name)
            file.rename(target)

    for file in folder.rglob("*"):
        if not file.is_file() or file.suffix not in {".md", ".yml", ".csv", ".ipynb"}:
            continue
        if any(part in {"_archivo", "_build", ".venv"} for part in file.parts):
            continue
        text = file.read_text(encoding="utf-8", errors="replace")
        updated = text
        for old, new in mapping.items():
            updated = updated.replace(old, new)
        updated = re.sub(r"Laboratorio_([1-9])_", r"Laboratorio_0\1_", updated)
        if course == "II":
            updated = updated.replace("MA_II-Entrega_", "Entrega_")
        if updated != text:
            file.write_text(updated, encoding="utf-8", newline="\n")
    print(f"Aplicadas {course}: {len(mapping)} nombres normalizados.")
