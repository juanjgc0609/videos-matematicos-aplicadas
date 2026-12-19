# Validación técnica — Matemáticas Aplicadas II (rediseño v4)


> **Nota de alcance del cierre editorial (17 de diciembre de 2026):** los resultados de ejecución que figuran en este informe corresponden a las verificaciones realizadas en la versión previa registrada aquí. En este cierre se ajustaron cronogramas y consignas, pero no se volvieron a ejecutar todas las celdas. La comprobación global actual cubre estructura `nbformat` de 154 notebooks activos y sintaxis de 574 celdas Python (sin errores; una celda con magia IPython se omitió). No se certificó runtime posterior a las últimas ediciones ni compilación de MyST/Jupyter Book.

## Ejecución local

- **19/19 notebooks activos** ejecutados individualmente en kernels limpios (11 cuadernos, 7 Entregas y 1 proyecto).
- **120 celdas de código** ejecutadas; cero excepciones de celda.
- Python 3.13.5, `nbclient` y kernel `python3`.
- Los dos cuadernos de Entrega renumerados (2 sistemas/Markov; 3 funciones multivariables) se volvieron a ejecutar después del cambio de nombre: ambos PASS.

El registro por archivo y tiempo está en `VALIDACION_EJECUCION_APLICADAS_II.csv`.

## Estructura

- YAML MyST parseado correctamente.
- 24 rutas `file:` en la tabla de contenido; rutas inexistentes: 0.
- Distribución MyST por unidad: 3–4–4.
- 19/19 notebooks activos validados con nbformat v4.
- IDs de celda ausentes: 0; notebooks con IDs duplicados: 0.
- Applets GeoGebra externos en cuadernos activos: 0.
- Rutas locales de imágenes rotas en cuadernos activos: 0.

## Paquetes

- `Matematicas_Aplicadas_II_Repositorio_Estudiantes_redisenado_v3.zip`: CRC correcto, 103 archivos, 0 entradas con nombre de Jornada/JRP.
- `Matematicas_Aplicadas_II_Paquete_Docente_Restringido_v3.zip`: CRC correcto, 13 archivos, 12 entradas con nombre de Jornada/JRP.

El repositorio estudiantil no contiene instrumentos de Jornadas; el paquete docente separado contiene los instrumentos actuales e históricos disponibles. No se encontraron claves de solución separadas en los archivos fuente.

## Límites de la validación

No se dispone de certificación de compilación MyST/Jupyter Book en el entorno institucional ni de renderizado visual real de todos los widgets en Google Colab/Binder. Los fallbacks estáticos y la ejecución local de celdas sí se probaron. El calendario de 16 semanas es una propuesta y debe confirmarse con el docente.
