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
    js = js.replace('<p>${T(sim.short)}</p>', '<p>${document.body.dataset.owner ? document.body.dataset.owner + " · " : ""}${T(sim.short)}</p>')
    app.write_text(js, encoding="utf-8")

    fuente = Path(__file__).parent / "fuentes_sip" / f"{curso}_index.html"
    diseno = fuente.read_text(encoding="utf-8")
    fichas = dict((m[1], (m[2], m[3])) for m in re.finditer(
        r'<a href="simulador_(\w+)\.html"><strong>(.*?)</strong><span class="d">(.*?)</span></a>', diseno))
    if set(fichas) != existentes:
        raise ValueError(f"{curso}: el índice original no coincide con los simuladores")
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
                partes.append("</ul></section>")
            partes.append(f"<section><h2>Unidad {unidad}</h2><ul>")
            readme.extend([f"## Unidad {unidad}", ""])
            unidad_anterior = unidad
        nombre_original, descripcion = fichas[identificador]
        partes.append(f'<li><a href="{identificador}/index.html"><strong>{nombre_original}</strong>'
                      f'<span class="cuaderno">{html.escape(titulo)}</span><span class="d">{descripcion}</span></a></li>')
        readme.append(f"- **{titulo}** — [{nombre}]({base}/{identificador}/index.html)")
    partes.append("</ul></section>")
    # Conserva la composición, la tipografía y los colores del índice entregado.
    catalogo = re.sub(r'<div class="temas">.*?(?=</main>)',
                      lambda _: '<div class="temas">' + "".join(partes) + '</div>',
                      diseno, count=1, flags=re.S)
    catalogo = catalogo.replace("Agarra la gráfica y mira qué cambia.", "Simuladores interactivos · Orden de los cuadernos")
    catalogo = catalogo.replace("</head>", """<style>
body{background:radial-gradient(ellipse at top left,#172b50 0%,#0a0f1c 62%);min-height:100vh}
.temas section{background:#111b30;border:1px solid var(--line);border-radius:12px;padding:16px}
.temas span.cuaderno{display:block;color:var(--sky);font-size:.77rem;line-height:1.4;margin-top:3px}
.temas a:focus-visible{outline:2px solid var(--sky);outline-offset:3px}
</style></head>""")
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
