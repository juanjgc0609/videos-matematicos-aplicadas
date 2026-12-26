"""Comprueba en Chromium los índices publicados. Requiere playwright y Chromium."""
import argparse
from playwright.sync_api import sync_playwright


def verificar(base, ejecutable=None):
    errores = []
    total = 0
    with sync_playwright() as playwright:
        opciones = {"headless": True}
        if ejecutable:
            opciones["executable_path"] = ejecutable
        navegador = playwright.chromium.launch(**opciones)
        pagina = navegador.new_page()
        pagina.on("pageerror", lambda error: errores.append(f"{pagina.url}: {error}"))
        pagina.on("response", lambda respuesta: errores.append(f"{respuesta.status}: {respuesta.url}")
                  if respuesta.status >= 400 else None)
        for curso, esperado in (("I", 15), ("II", 11), ("III", 12), ("IV", 16)):
            raiz = f"{base.rstrip('/')}/Matematicas_Aplicadas_{curso}/simuladores/SIP/"
            pagina.goto(raiz + "index.html", wait_until="networkidle")
            enlaces = pagina.locator('article a[href$="/index.html"]')
            urls = enlaces.evaluate_all("(elementos) => elementos.map(e => e.href)")
            if len(urls) != esperado or len(set(urls)) != esperado:
                errores.append(f"{curso}: {len(urls)} enlaces, se esperaban {esperado}")
            for url in urls:
                pagina.goto(url, wait_until="load")
                pagina.locator("main.board").wait_for(timeout=10000)
                if not pagina.locator(".top h1").inner_text().strip():
                    errores.append(f"{url}: falta título")
                if not pagina.locator(".chart svg, .chart canvas").count():
                    errores.append(f"{url}: falta gráfica")
                control = pagina.locator('input[type="range"]').first
                if control.count():
                    control.focus()
                    control.press("ArrowRight")
                total += 1
            print(f"{curso}: {len(urls)} índices comprobados")
        navegador.close()
    if errores:
        raise SystemExit("\n".join(errores))
    print(f"{total} índices abiertos e interactuados sin errores de página")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="https://juanjgc0609.github.io/videos-matematicos-aplicadas")
    parser.add_argument("--ejecutable")
    args = parser.parse_args()
    verificar(args.base, args.ejecutable)
