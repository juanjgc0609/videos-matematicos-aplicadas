# Integración general — Matemáticas Aplicadas I–IV

Este repositorio reúne los cuatro cursos bajo una arquitectura uniforme. Cada curso mantiene cinco áreas educativas y una distribución docente separada. Los recursos de video y simulación pertenecen a Recursos digitales; los cuadernos y laboratorios están bajo Experimentos de aprendizaje; las evaluaciones conservan sus entregas y Colabs.

## Contenido integrado

- Cuatro repositorios estudiantiles y cuatro paquetes docentes.
- Notebooks con nombres `Cuaderno_XX_tema.ipynb`, numerados en el orden del cronograma; el mapa CSV relaciona los nombres heredados.
- 28 guiones audiovisuales V000–V027. V000 corresponde a derivadas, V001 a integrales; ambos tienen corte aprobado. V002–V027 están en preparación escrita y revisión narrativa.
- Corrección del Cuaderno 4 de Aplicadas III, corrección del Colab 7 de Aplicadas IV y biblia de guiones V2.2 de Aplicadas III integradas. Las fuentes originales se conservan en archivos ZIP en las carpetas de archivo.
- Matrices de trazabilidad, mapas curriculares y documentación de integración.
- Sitio MyST de cuatro cursos y portal de selección para GitHub Pages.

## Distribución

`paquetes_finales/` se genera localmente con ocho ZIP separados (estudiantes/docentes por curso), el maestro integrado y el proyecto Manim. Los ZIP de salida se excluyen del control de versiones para evitar duplicar el repositorio. Los materiales docentes, los guiones en revisión, el histórico, los paquetes fuente y Manim están excluidos del sitio estudiantil. Pages no pudo habilitarse porque el plan actual no permite publicarlo desde el repositorio privado; el workflow solo despliega si Pages queda habilitado y se define la variable `ENABLE_GITHUB_PAGES=true`.

## Uso

Empieza en el README raíz y en el README del curso. Para el estado global consulta [estado del repositorio](estado_repositorio_i_iv.md), [matriz audiovisual](MATRIZ_MAESTRA_VIDEOS.csv) e [informe técnico](INFORME_DE_VALIDACION_TECNICA.md). La numeración didáctica se verifica con [MAPA_RENUMERACION_CUADERNOS.csv](MAPA_RENUMERACION_CUADERNOS.csv).
