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
- En métodos numéricos, representa el proceso de aproximación siempre que sea pertinente: error/residuo por iteración o tamaño de paso, trayectoria frente a solución de referencia, estabilidad o sensibilidad. No concluyas solo con el valor final; explica qué muestra cada eje y qué evidencia aporta la gráfica.
- Si una exploración usa `ipywidgets`, conserva una salida estática equivalente para lectores sin esa biblioteca. En el fallback, ejecuta la función con parámetros predeterminados y deja figura/valores reproducibles; no publiques como resultado el error de importación.
- Conserva fuentes GeoGebra originales útiles y compleméntalas con cálculos/gráficas Python cuando aporten una comparación adicional.
- Evita emojis y señales editoriales de borrador en material final estudiantil. Referencias al final y con datos bibliográficos comprobables.
- Comprueba los encabezados Markdown de forma sintáctica: una línea `---` sola puede convertir el párrafo anterior en un encabezado Setext y hacerlo aparecer como título gigante. Usa separadores horizontales solo cuando realmente se necesiten y valida el HTML compilado.
- Busca rótulos duplicados dentro del cuerpo, incluidos restos con la primera letra perdida como `uaderno` o `ntrega`; elimina la repetición completa y conserva el H1 canónico. Verifica que archivo, H1 y navegación usen `Cuaderno` y `Entrega` con inicial mayúscula.
- Una celda de código completa que produce una figura, tabla o cálculo demostrativo debe conservar una salida reproducible. Deja sin ejecutar las celdas deliberadamente destinadas a que el estudiante programe; no fabriques salidas ni confundas esas plantillas con una falla.
- Un encabezado de actividad no puede aparecer como si fuera una portada gigante. Usa H1 solo para `Cuaderno N. Título`, H2 para secciones principales y H3 para subsecciones; cada encabezado debe describir el contenido que sigue. Quita H1 duplicados, restos de títulos anteriores y créditos institucionales repetidos sin borrar la explicación matemática asociada.
- Compara el título del archivo, el H1, los rótulos de navegación, la entrega, el calendario y el simulador. Una renumeración o cambio de nombre exige sincronizar todos esos lugares y revisar referencias internas al número anterior.
- Valida las rutas con sensibilidad a mayúsculas y minúsculas, como en Linux/GitHub Pages. Un enlace que funciona en Windows puede fallar en despliegue si difiere del nombre rastreado por Git, por ejemplo `QR` frente a `qr`.
- La bibliografía estudiantil no contiene encabezados de actualización, referencias a versiones de rediseño, notas del proceso editorial ni títulos de notebooks archivados. Presenta las referencias verificables y el mapa de lecturas para los títulos activos.
- Los cuadernos y las entregas aparecen juntos en secuencia pedagógica: cada entrega va después de los cuadernos que aportan sus prerrequisitos. Repite el enlace solo si es necesario para explicar una actividad progresiva, y no adelantes una entrega antes del contenido que evalúa.
- Normaliza títulos/numeración con el orden real de enseñanza. Evita repetir H1, logotipo y cabecera institucional dentro del cuerpo y en el encabezado generado por MyST. Comprueba notebooks de todo el alcance del patrón.

## Validación

Valida JSON y metadatos, enlaces locales, sintaxis de código y build cuando proceda. Para cambios matemáticos, reproduce resultados con una ruta independiente o derivación; para presentación, inspecciona el HTML compilado. Anota los límites (por ejemplo, build estructural sin ejecutar todas las celdas).
