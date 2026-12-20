# Estado de trabajo: Matemáticas Aplicadas I–IV

**Actualizado:** 2026-12-20
**Base:** rama `master`; barrido editorial global de contenido completado localmente.

## Fase actual: simuladores I–IV

Se revisaron los notebooks activos, evaluaciones y laboratorios de los cuatro cursos. Se eliminaron títulos duplicados con inicial perdida, se retiraron notas editoriales estudiantiles, se corrigieron fórmulas de matrices y fracciones, se completaron explicaciones puntuales y se sincronizó el orden de las entregas con sus prerrequisitos. En Aplicadas II, Entrega 5 está después del Cuaderno 8; en Aplicadas IV, Entregas 5 y 6 aparecen en ese orden. Los bloques computacionales de IV se presentan como casos aplicados o integradores.

La skill incluye reglas contra encabezados Setext accidentales, duplicados `uaderno`/`ntrega`, consignas incompletas y la confusión entre celdas demostrativas que deben mostrar salidas y celdas de trabajo del estudiante.

Se ejecutaron y guardaron salidas demostrativas completas de Aplicadas I (Cuadernos 3, 10, 13, 15 y 19) y la figura de subespacios de III (Cuaderno 2). Se conservan vacías las respuestas y plantillas que debe resolver el estudiante.

## Validación local

- `python .agents/skills/matematicas-aplicadas/scripts/audit_structure.py`: 102 notebooks activos; 0 errores y 0 avisos.
- `git diff --check`: sin errores.
- `npx --yes mystmd build --html` en cada carpeta de curso: construcciones locales de I, II, III y IV completadas.
- NotebookClient: celdas demostrativas completas ejecutadas; no se usó para rellenar celdas de respuesta.
- El paquete local de la skill se regeneró con `python .agents/skills/matematicas-aplicadas/scripts/package_skill.py`.

## Auditoría de simuladores

Se revisaron los 54 simuladores de los cuatro cursos. Los 54 enlaces incluidos en notebooks activos se normalizaron a las rutas de despliegue bajo `/<curso>/simuladores/` y se validó que cada enlace corresponda al archivo existente del mismo curso. En Aplicadas III y IV se reemplazaron los indicadores genéricos y los controles ambiguos por nombres de magnitudes, leyendas y una pregunta de exploración ligada al concepto de cada modelo.

Validación técnica: 108 scripts JavaScript incrustados sin errores de sintaxis, 48 referencias locales de recursos sin rutas rotas, cuatro construcciones MyST completadas y `git diff --check` sin errores. El despliegue de GitHub Pages se completó; las 54 rutas públicas de simuladores responden HTTP 200. Las simulaciones de II para superficies y cuadratura incluyen rotación 3D, curvas/secciones o prismas y lectura matemática explícita.

La comprobación HTTP posterior al despliegue confirmó las 54 rutas. No se hizo una prueba visual automatizada de todas las combinaciones posibles de controles.

## Revisión complementaria de ejecución y representación

Tras la revisión del estudiante, se confirmó que Unidad 1 de Aplicadas III enumera Cuaderno 3 (ortogonalidad, proyecciones y QR) antes de Entrega 3; la ruta también está en `myst.yml`. En el Cuaderno 1 se capturó la advertencia esperada de mal condicionamiento y se añadieron gráficas de número de condición, error hacia delante y residuo frente al tamaño de la matriz de Hilbert.

En Aplicadas III, las exploraciones que antes terminaban con `No module named 'ipywidgets'` ahora conservan una visualización estática con parámetros de referencia. En Aplicadas II se añadió la misma salida estática a los Cuadernos 6 y 8. Se reejecutaron los 12 notebooks activos de III, los 16 notebooks de contenido de IV, sus siete entregas y el proyecto; también los Cuadernos 6 y 8 de II. Las celdas de respuesta y de laboratorio que debe completar el estudiante siguen vacías.

Validación complementaria: 0 errores de ejecución; 0 salidas activas de Aplicadas III con error de importación de `ipywidgets`; todos los notebooks activos que contienen código de gráfica dejan una imagen renderizada.

El sitio público no mostraba Cuaderno 3 porque MyST usaba cinco rutas de archivos con capitalización distinta a la que Git registra (QR, SVD, Gershgorin, GN_LM y PCA). Se corrigieron las rutas en la navegación y los índices; el auditor de estructura ahora compara las rutas MyST con el índice exacto de Git para detectar este problema también desde Windows.
