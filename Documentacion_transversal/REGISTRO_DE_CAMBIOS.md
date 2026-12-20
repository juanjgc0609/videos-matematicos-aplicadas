# Registro de cambios

- Consolidada la estructura raíz: cuatro cursos, documentación transversal y flujo de sitio; recursos audiovisuales anidados en Recursos digitales.
- Estandarizada la numeración de notebooks con el orden temático del cronograma y conservado el mapa de equivalencias.
- Homogeneizados los READMEs de cursos, recursos audiovisuales y paquetes docentes.
- Integrada la serie de guiones V000–V027 en sus carpetas de curso; se mantienen borradores fuera de la publicación web.
- Conservados V000 (derivadas) y V001 (integrales) como cortes finales aprobados disponibles en el catálogo de Aplicadas I.
- Integrada la biblia de guiones Aplicadas III V2.2 como fuente activa, reemplazando la versión V2.1; preservada la V2.1 original como antecedente.
- Integradas correcciones recibidas de Cuaderno 4 Aplicadas III y Colab 7 Aplicadas IV en carpetas estudiantiles y docentes.
- Normalizadas las configuraciones MyST para que los cuatro cursos construyan sitios estáticos con tema y rutas base.
- Añadido workflow de GitHub Pages y portal de selección de curso; sitio habilitado y publicado en https://juanjgc0609.github.io/videos-matematicos-aplicadas/.
- Generados los ocho ZIP separados, el maestro integrado y el ZIP de fuentes Manim.

- 2026-12-20: auditoría profunda de Aplicadas III/IV: secuencia y entregas sincronizadas, calendario/bibliografía homogeneizados, duplicación de títulos retirada, LaTeX reparado, simuladores de espectro y linealización diferenciados, cálculo vectorial aplicado integrado a Entrega 7 de III; builds MyST verificados.

- Aplicadas III/IV publicadas en GitHub Pages; el workflow de build y deploy terminó correctamente y ambas páginas responden HTTP 200.

- 2026-12-20: barrido editorial global I–IV de notebooks, entregas y laboratorios: se retiraron duplicaciones y notas de proceso, se corrigieron secuencias y formato matemático, se regeneraron salidas demostrativas completas y se ampliaron las reglas de la skill. Los simuladores y videos quedan fuera de esta fase.
- 2026-12-20: revisión complementaria de ejecución y gráficas: fallback estático para exploraciones con widgets en III, II C6/C8 e IV C5/C7; diagnóstico gráfico del condicionamiento de Hilbert en III C1; se ejecutaron los notebooks y entregas completos de Aplicadas IV.
- 2026-12-20: corregidas cinco rutas MyST de Aplicadas III cuya capitalización difería del nombre rastreado por Git y causaba que las páginas no se generaran en GitHub Pages. El auditor ahora valida capitalización de rutas con `git ls-files`.
- 2026-12-20: auditoría de 54 simuladores I–IV y 54 enlaces desde notebooks. Se corrigieron las rutas de despliegue, se reemplazaron rótulos genéricos en III/IV por métricas interpretables y se añadieron leyendas y preguntas de exploración que conectan cada control con el modelo y su representación. Se verificaron 108 scripts JavaScript, 48 referencias locales y los cuatro builds MyST.
- 2026-12-20: se incorporaron al índice Git siete simuladores HTML de Aplicadas III que una regla `*.html` del `.gitignore` estaba dejando fuera. El despliegue de GitHub Pages se completó y las 54 rutas públicas de simuladores responden HTTP 200.
