"""Integra paquetes SIP locales conservando las versiones anteriores.

Uso: python integrar_sip.py DIRECTORIO_DE_ZIPS [RAIZ_REPOSITORIO]
"""
import csv
import hashlib
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath


def integrar(paquetes: Path, raiz: Path) -> None:
    cursos = [("I", "v12"), ("II", "v4"), ("III", "v4"), ("IV", "v4")]
    inventario = []
    for curso, version in cursos:
        carpeta = raiz / f"Matematicas_Aplicadas_{curso}"
        recursos = carpeta / "02_Recursos_digitales" / "Simuladores_y_herramientas"
        destino = recursos / "SIP"
        with zipfile.ZipFile(paquetes / f"aplicadas_{curso}_{version}.zip") as archivo:
            nombres = [i.filename for i in archivo.infolist() if not i.is_dir()]
            simuladores = {n for n in nombres if re.fullmatch(r"simulador_[\w]+\.html", n)}
            existentes = {p.name for p in recursos.glob("simulador_*.html")}
            if simuladores != existentes:
                raise ValueError(f"{curso}: diferencias de inventario: {simuladores ^ existentes}")
            for nombre in nombres:
                ruta = PurePosixPath(nombre)
                permitido = (nombre in simuladores or nombre == "index.html" or
                             re.fullmatch(r"assets/[\w.-]+", nombre))
                if not permitido or ruta.is_absolute() or ".." in ruta.parts:
                    raise ValueError(f"Entrada inesperada: {nombre}")
                contenido = archivo.read(nombre)
                salida = destino.joinpath(*ruta.parts)
                salida.parent.mkdir(parents=True, exist_ok=True)
                salida.write_bytes(contenido)
            for nombre in sorted(simuladores):
                inventario.append((curso, nombre, f"SIP/{nombre}",
                                   hashlib.sha256(archivo.read(nombre)).hexdigest()))

        # Los enlaces de los cuadernos usan la carpeta publicada «simuladores».
        for cuaderno in (carpeta / "03_Experimentos_de_aprendizaje" / "Notebooks").rglob("*.ipynb"):
            texto = cuaderno.read_text(encoding="utf-8")
            nuevo = re.sub(r"(simuladores/)(?!SIP/)(simulador_[\w]+\.html)",
                           lambda m: m[1] + "SIP/" + m[2] if m[2] in simuladores else m[0], texto)
            if nuevo != texto:
                cuaderno.write_text(nuevo, encoding="utf-8")
        readme = recursos / "README.md"
        texto = readme.read_text(encoding="utf-8")
        texto = re.sub(r"\]\((?!SIP/)(simulador_[\w]+\.html)\)",
                       lambda m: f"](SIP/{m[1]})" if m[1] in simuladores else m[0], texto)
        if "## Versiones de los simuladores" not in texto:
            texto += ("\n[Explorar la colección SIP](SIP/index.html).\n")
        else:
            texto = re.sub(r"\n## Versiones de los simuladores\n\nLos enlaces de esta lista abren la versión SIP\. La \[colección anterior\]\(\.\) permanece disponible en la carpeta superior de esta documentación\.\n?", "\n[Explorar la colección SIP](SIP/index.html).\n", texto)
        readme.write_text(texto, encoding="utf-8")

    salida = raiz / "Documentacion_transversal" / "arquitectura_digital_i_iv" / "INVENTARIO_SIP.csv"
    with salida.open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["curso", "archivo", "ruta_relativa_a_simuladores", "sha256"])
        escritor.writerows(inventario)

    # El manifiesto de archivo precede al estudiantil para evitar referencias circulares.
    for curso, _ in cursos:
        carpeta = raiz / f"Matematicas_Aplicadas_{curso}"
        doc = carpeta / "05_Documentacion_y_archivo"
        estudiante = doc / "SHA256SUMS_ESTUDIANTES.csv"
        archivo = doc / "MANIFIESTO_ARCHIVOS_SHA256.csv"
        manifiestos = ([archivo] if curso == "III" and archivo.exists() else []) + [estudiante]
        sip = carpeta / "02_Recursos_digitales" / "Simuladores_y_herramientas" / "SIP"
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
            with manifiesto.open("w", encoding="utf-8", newline="") as salida_csv:
                escritor = csv.writer(salida_csv, lineterminator="\n")
                escritor.writerow(campos)
                for ruta in dict.fromkeys(rutas):
                    datos = (carpeta / ruta).read_bytes()
                    escritor.writerow([ruta, hashlib.sha256(datos).hexdigest(), len(datos)])


if __name__ == "__main__":
    integrar(Path(sys.argv[1]), Path(sys.argv[2]) if len(sys.argv) > 2 else Path.cwd())
