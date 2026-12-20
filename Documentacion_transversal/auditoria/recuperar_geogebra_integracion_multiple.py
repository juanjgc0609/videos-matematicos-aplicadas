import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
COURSE=ROOT/"Matematicas_Aplicadas_II"
APP_MAP={
    9:[
        ("https://www.geogebra.org/classic/auHB2YWq","Applet original: particiones rectangulares para integrales dobles"),
        ("https://www.geogebra.org/classic/kXwzQEKV","Applet original: suma de contribuciones sobre una región rectangular"),
    ],
    10:[("https://www.geogebra.org/classic/yeghkab5","Applet original: integración doble sobre regiones generales")],
    11:[
        ("https://www.geogebra.org/3d/p3exnn6j","Applet original de Jornada: sólido W con excesos"),
        ("https://www.geogebra.org/calculator/hwcscrba","Applet original de Jornada: sólido W"),
        ("https://www.geogebra.org/classic/j5mfau56","Applet original de Jornada: sólido S"),
    ],
}

for number,applets in APP_MAP.items():
    path=next((COURSE/"03_Experimentos_de_aprendizaje/Notebooks").rglob(f"Cuaderno_{number:02d}_*.ipynb"))
    nb=json.loads(path.read_text(encoding="utf-8"))
    cells=nb["cells"]
    cells[:]=[c for c in cells if not (c.get("cell_type")=="markdown" and "GeoGebra: exploración de integrales múltiples" in "".join(c.get("source",[])))]
    block=["### GeoGebra: exploración de integrales múltiples\n\n",
           "Estos applets se recuperaron de los repositorios originales y corresponden a la unidad de integración múltiple de Matemáticas Aplicadas II.\n\n"]
    for url,label in applets:
        block.extend([f'<iframe src="{url}?embed" width="100%" height="500" style="border:0" title="{label}" loading="lazy" allowfullscreen></iframe>\n\n',f"[{label} — abrir en GeoGebra]({url})\n\n"])
    cell={"cell_type":"markdown","metadata":{},"source":block}
    ref=next((i for i,c in enumerate(cells) if c.get("cell_type")=="markdown" and any(t in "".join(c.get("source",[])).lower() for t in ("referencias","bibliografía","bibliografia"))),len(cells))
    cells.insert(ref,cell)
    path.write_text(json.dumps(nb,ensure_ascii=False,indent=1)+"\n",encoding="utf-8",newline="\n")

print("Applets originales de integrales dobles y triples del archivo antiguo de Aplicadas III asociados a los Cuadernos 9, 10 y 11 de Aplicadas II.")
