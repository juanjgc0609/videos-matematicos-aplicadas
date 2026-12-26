"""Genera índices navegables para los SIP y enlaces compatibles con MyST Pages."""
import html
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://juanjgc0609.github.io/videos-matematicos-aplicadas"
LINK = re.compile(r"\[([^\]\n]+)\]\((?:(?:\.\./){4}simuladores/SIP/simulador_(\w+)\.html|" + re.escape(SITE) + r"/Matematicas_Aplicadas_(?:I|II|III|IV)/simuladores/SIP/(\w+)/index\.html)\)")


def publicar(curso):
    carpeta = ROOT / f"Matematicas_Aplicadas_{curso}"
    recursos = carpeta / "02_Recursos_digitales/Simuladores_y_herramientas"
    sip = recursos / "SIP"
    base = f"{SITE}/Matematicas_Aplicadas_{curso}/simuladores/SIP"
    registros = []
    notebooks = carpeta / "03_Experimentos_de_aprendizaje/Notebooks"
    for archivo in sorted(notebooks.rglob("Cuaderno_*.ipynb")):
        texto = archivo.read_text(encoding="utf-8")
        numero = int(re.search(r"Cuaderno_(\d+)", archivo.name)[1])
        unidad = int(re.search(r"Unidad_(\d+)", str(archivo))[1])
        celdas = json.loads(texto)["cells"]
        titulo = re.search(r"^#\s+(.+)", "".join(celdas[0]["source"]))[1].strip()
        for m in LINK.finditer(texto):
            identificador = m[2] or m[3]
            registros.append((unidad, numero, titulo, identificador))

        def reemplazar(m):
            identificador = m[2] or m[3]
            return f"[Abrir simulador]({base}/{identificador}/index.html)"

        nuevo = LINK.sub(reemplazar, texto)
        if nuevo != texto:
            archivo.write_text(nuevo, encoding="utf-8")

    registros.sort(key=lambda r: (r[0], r[1], r[3]))
    existentes = {p.stem.removeprefix("simulador_") for p in sip.glob("simulador_*.html")}
    ids = [r[3] for r in registros]
    if len(ids) != len(set(ids)) or set(ids) != existentes:
        raise ValueError(f"{curso}: asignaciones incompletas o repetidas {set(ids) ^ existentes}")
    # Los títulos visibles proceden del modelo que se ejecuta, no del nombre del archivo.
    leer_titulos = ("const fs=require('fs'),vm=require('vm'),c={window:{},M:{num:()=>''}};"
                    "vm.runInNewContext(fs.readFileSync(process.argv[1],'utf8'),c);"
                    "console.log(JSON.stringify(Object.fromEntries(Object.entries(c.window.SIMS).map(([k,v])=>[k,v.title]))))")
    titulos = json.loads(subprocess.check_output(
        ["node", "-e", leer_titulos, str(sip / "assets/sims.js")], encoding="utf-8"))
    (sip / "catalogo.js").write_text("window.SIP_ORDER = " + json.dumps(ids) + ";\n", encoding="utf-8")
    app = sip / "assets/app.js"
    js = app.read_text(encoding="utf-8")
    js = re.sub(r"const SEQ=.*?;", "const SEQ=window.SIP_ORDER||Object.keys(SIMS);", js, count=1)
    js = js.replace('href="simulador_${SEQ[k]}.html"', 'href="${SEQ[k]}/index.html"')
    js = js.replace('<p>${sim.short}</p>', '<p>${document.body.dataset.owner ? document.body.dataset.owner + " · " : ""}${sim.short}</p>')
    app.write_text(js, encoding="utf-8")

    partes = []
    unidad_anterior = None
    readme = ["# Simuladores interactivos", "", "Explore los simuladores en el orden de los cuadernos del curso.", "",
              f"[Abrir índice de simuladores]({base}/index.html)", ""]
    for unidad, numero, titulo, identificador in registros:
        original = (sip / f"simulador_{identificador}.html").read_text(encoding="utf-8")
        nombre = titulos[identificador]
        owner = f"Unidad {unidad} · {titulo}"
        pagina = original.replace("<head>", '<head><base href="../">', 1)
        pagina = pagina.replace("<body ", f'<body data-owner="{html.escape(owner, quote=True)}" ', 1)
        pagina = pagina.replace('<script src="assets/app.js">', '<script src="catalogo.js"></script><script src="assets/app.js">')
        destino = sip / identificador / "index.html"
        destino.parent.mkdir(exist_ok=True)
        destino.write_text(pagina, encoding="utf-8")
        if unidad != unidad_anterior:
            if unidad_anterior is not None:
                partes.append("</section>")
            partes.append(f"<section><h2>Unidad {unidad}</h2>")
            readme.extend([f"## Unidad {unidad}", ""])
            unidad_anterior = unidad
        partes.append(f'<article><h3>{html.escape(titulo)}</h3><p>{html.escape(nombre)}</p><a href="{identificador}/index.html">Abrir simulador</a></article>')
        readme.append(f"- **{titulo}** — [{nombre}]({base}/{identificador}/index.html)")
    partes.append("</section>")
    catalogo = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Simuladores · Matemáticas Aplicadas {curso}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f3f5fa;color:#182741;font:16px/1.55 system-ui,sans-serif}}
main{{max-width:1100px;margin:auto;padding:32px 20px}}h1{{line-height:1.2;margin:0}}header{{border-bottom:3px solid #4756b8;padding-bottom:18px}}
section{{margin:26px 0}}h2{{color:#34469c}}article{{background:white;border:1px solid #d6dcea;border-radius:10px;padding:16px;margin:10px 0}}
h3,p{{margin:0 0 8px}}a{{color:#3045a8;font-weight:600}}a:focus-visible{{outline:3px solid #536bdf;outline-offset:3px}}
</style></head><body><main><header><h1>Simuladores interactivos</h1><p>Matemáticas Aplicadas {curso}</p></header>
<p>Explore cada recurso siguiendo el orden de los cuadernos.</p>
{''.join(partes)}</main></body></html>'''
    (sip / "index.html").write_text(catalogo, encoding="utf-8")
    (recursos / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")
    print(curso, len(registros))


def actualizar_manifiestos(curso):
    carpeta = ROOT / f"Matematicas_Aplicadas_{curso}"
    doc = carpeta / "05_Documentacion_y_archivo"
    estudiante = doc / "SHA256SUMS_ESTUDIANTES.csv"
    archivo = doc / "MANIFIESTO_ARCHIVOS_SHA256.csv"
    sip = carpeta / "02_Recursos_digitales/Simuladores_y_herramientas/SIP"
    manifiestos = ([archivo] if curso == "III" and archivo.exists() else []) + [estudiante]
    for manifiesto in manifiestos:
        with manifiesto.open(encoding="utf-8-sig", newline="") as entrada:
            lector = csv.DictReader(entrada)
            campos = lector.fieldnames
            rutas = [fila[campos[0]] for fila in lector]
        rutas = [r for r in rutas if carpeta / r != manifiesto and carpeta / r != estudiante]
        if manifiesto == estudiante:
            rutas.extend(p.relative_to(carpeta).as_posix() for p in sip.rglob("*") if p.is_file())
            if curso == "III" and archivo.exists():
                rutas.append(archivo.relative_to(carpeta).as_posix())
        with manifiesto.open("w", encoding="utf-8", newline="") as salida:
            escritor = csv.writer(salida, lineterminator="\n")
            escritor.writerow(campos)
            for ruta in dict.fromkeys(rutas):
                datos = (carpeta / ruta).read_bytes()
                escritor.writerow([ruta, hashlib.sha256(datos).hexdigest(), len(datos)])


if __name__ == "__main__":
    for curso in ("I", "II", "III", "IV"):
        publicar(curso)
        actualizar_manifiestos(curso)
