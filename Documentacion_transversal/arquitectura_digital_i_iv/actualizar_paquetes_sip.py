"""Actualiza las fuentes SIP desde los ZIP y regenera índices y enlaces."""
import csv
import hashlib
import re
import sys
import zipfile
from pathlib import Path
from publicar_indices_sip import ROOT, publicar, actualizar_manifiestos, SITE


def actualizar(directorio):
    inventario = []
    fuentes = Path(__file__).parent / "fuentes_sip"
    fuentes.mkdir(exist_ok=True)
    paquetes = (("I", 14), ("II", 6), ("III", 6), ("IV", 6))
    for curso, version in paquetes:
        carpeta = ROOT / f"Matematicas_Aplicadas_{curso}"
        recursos = carpeta / "02_Recursos_digitales/Simuladores_y_herramientas"
        sip = recursos / "SIP"
        with zipfile.ZipFile(directorio / f"aplicadas_{curso}_v{version}.zip") as paquete:
            nombres = [n for n in paquete.namelist() if not n.endswith("/")]
            simuladores = {n for n in nombres if re.fullmatch(r"simulador_\w+\.html", n)}
            if simuladores != {p.name for p in sip.glob("simulador_*.html")}:
                raise ValueError(f"{curso}: cambió el inventario de simuladores")
            for nombre in nombres:
                if not (nombre == "index.html" or nombre in simuladores or
                        re.fullmatch(r"assets/[\w.-]+", nombre)):
                    raise ValueError(f"Entrada inesperada {nombre}")
                datos = paquete.read(nombre).replace(b"\r\n", b"\n")
                if nombre == "index.html":
                    (fuentes / f"{curso}_index.html").write_bytes(datos)
                else:
                    destino = sip / nombre
                    destino.parent.mkdir(parents=True, exist_ok=True)
                    destino.write_bytes(datos)
            for nombre in sorted(simuladores):
                inventario.append((curso, nombre, f"SIP/{nombre}",
                                   hashlib.sha256((sip / nombre).read_bytes()).hexdigest()))
        base = f"{SITE}/Matematicas_Aplicadas_{curso}/simuladores/SIP/index.html"
        (carpeta / "02_Recursos_digitales/README.md").write_text(
            "# Recursos digitales\n\n"
            "Los videos conceptuales acompañan a los cuadernos del curso. "
            "Los simuladores permiten explorar los modelos en el orden de aprendizaje.\n\n"
            f"[Ir a los simuladores interactivos]({base})\n", encoding="utf-8")
        myst = carpeta / "myst.yml"
        texto = myst.read_text(encoding="utf-8")
        texto = re.sub(r"^    - file: 02_Recursos_digitales/Simuladores_y_herramientas/README\.md\n", "", texto, flags=re.M)
        if '    - "02_Recursos_digitales/Simuladores_y_herramientas/README.md"' not in texto:
            texto = texto.replace("  exclude:\n", '  exclude:\n    - "02_Recursos_digitales/Simuladores_y_herramientas/README.md"\n', 1)
        myst.write_text(texto, encoding="utf-8")
        publicar(curso)
    salida = ROOT / "Documentacion_transversal/arquitectura_digital_i_iv/INVENTARIO_SIP.csv"
    with salida.open("w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f, lineterminator="\n")
        escritor.writerow(["curso", "archivo", "ruta_relativa_a_simuladores", "sha256"])
        escritor.writerows(inventario)
    for curso, _ in paquetes:
        actualizar_manifiestos(curso)


if __name__ == "__main__":
    actualizar(Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Downloads")
