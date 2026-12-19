# Validación técnica final — Matemáticas Aplicadas I · v6


> **Nota de alcance del cierre editorial (17 de diciembre de 2026):** los resultados de ejecución que figuran en este informe corresponden a las verificaciones realizadas en la versión previa registrada aquí. En este cierre se ajustaron cronogramas y consignas, pero no se volvieron a ejecutar todas las celdas. La comprobación global actual cubre estructura `nbformat` de 154 notebooks activos y sintaxis de 574 celdas Python (sin errores; una celda con magia IPython se omitió). No se certificó runtime posterior a las últimas ediciones ni compilación de MyST/Jupyter Book.

**Fecha:** 16 de diciembre de 2026.

## Resumen

- 30 notebooks públicos: 20 cuadernos de contenido, 7 entregas y 3 laboratorios.
- 29 tienen celdas de código; C1 es un notebook documental de inducción.
- 30/30 pasan `nbformat`; IDs de celda sin duplicados; Python sintácticamente válido.
- 38/38 rutas MyST existen; ninguna ruta de Jornada aparece en el TOC público.
- Las siete entregas y los tres laboratorios pasan ejecución local.
- Las tres Jornadas y las tres históricas están en el paquete docente restringido, no en el repo estudiantil.

| Categoría | Archivos | Celdas de código | Resultado |
|---|---:|---:|---|
| Cuadernos de contenido | 20 | 172 | C1 documental; C2–C20 ejecutados y PASS |
| Entregas | 7 | 22 | 7/7 PASS |
| Laboratorios | 3 | 8 | 3/3 PASS (Lab 3 repetido aisladamente) |
| **Total público** | **30** | **202** | **29 notebooks con código PASS; 1 documental** |

## Alcance y límites

Las ejecuciones se realizaron localmente mediante `nbclient` y kernels Python limpios. En una corrida extensa se produjeron errores de comunicación/cierre de kernels; al repetir los casos afectados de forma individual pasaron. Estos eventos no generaron traceback de una celda del notebook y no se registran como fallos de contenido.

No se certificó la experiencia de widgets en Google Colab ni la compilación MyST/Jupyter Book en producción. Los fallbacks estáticos están presentes; las rutas se verificaron, pero no se ejecutó el constructor del sitio.

El paquete de estudiante se verificó por separado de los materiales restringidos. No contiene notebooks de Jornadas ni claves. El paquete docente incluye instrumentos vigentes, claves y materiales históricos restringidos.
