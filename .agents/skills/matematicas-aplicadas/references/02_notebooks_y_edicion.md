# Notebooks y edición matemática

Un notebook es material de enseñanza: articula pregunta, idea, construcción conceptual, ejemplo, representación, cálculo, código, interpretación y referencias según lo requiera el tema. No lo conviertas en una hoja de fórmulas ni en un tutorial de programación sin propósito matemático.

## Auditoría antes de cambiar

- Comprueba syllabus, unidad, RA, prerrequisitos, notebook anterior/siguiente, entrega y simulador propietario.
- Lee el cuaderno entero y contrasta el contenido con las fuentes originales si hay una corrección o migración.
- Separa contenido correcto que se conserva, errores comprobables, vacíos, repetición y decisión pendiente.
- Revisa si el cambio altera numeración, rutas, matriz RA, cronograma, video, evaluación o simulador.

## Revisión matemática y editorial

- Define el objeto y motiva qué problema aborda; da intuición y formulación precisa antes de usar resultados.
- Desarrolla notación y fórmulas con LaTeX/Markdown compatibles. Inspecciona visualmente fracciones, índices, vectores, derivadas, integrales, delimitadores y matrices; cadenas con barras o comandos escritos como prosa no son fórmula renderizada.
- Verifica ejemplos y cifras por cálculo reproducible; explicita dominio, unidades, hipótesis, estabilidad y limitaciones.
- El código debe ser pertinente, ejecutable en el entorno indicado y dejar evidencia interpretable. Diferencia celdas no ejecutadas de resultados ejecutados; no simules outputs.
- Conserva fuentes GeoGebra originales útiles y compleméntalas con cálculos/gráficas Python cuando aporten una comparación adicional.
- Evita emojis y señales editoriales de borrador en material final estudiantil. Referencias al final y con datos bibliográficos comprobables.
- Normaliza títulos/numeración con el orden real de enseñanza. Evita repetir H1, logotipo y cabecera institucional dentro del cuerpo y en el encabezado generado por MyST. Comprueba notebooks de todo el alcance del patrón.

## Validación

Valida JSON y metadatos, enlaces locales, sintaxis de código y build cuando proceda. Para cambios matemáticos, reproduce resultados con una ruta independiente o derivación; para presentación, inspecciona el HTML compilado. Anota los límites (por ejemplo, build estructural sin ejecutar todas las celdas).
