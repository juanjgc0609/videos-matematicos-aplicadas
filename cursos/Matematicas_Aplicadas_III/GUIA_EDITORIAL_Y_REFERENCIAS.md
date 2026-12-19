# Guía editorial y de referencias — Matemáticas Aplicadas III

## Propósito

Los cuadernos deben leerse como capítulos de un libro universitario de matemáticas aplicadas. La exposición se redacta en prosa matemática continua, con definiciones precisas, explicaciones de hipótesis, ejemplos desarrollados, interpretación geométrica o aplicada y una transición natural hacia la experimentación computacional. Se evitan listas de definiciones sin conexión, instrucciones telegráficas y párrafos que anuncien resultados sin justificarlos.

## Secuencia de enseñanza

Cada tema parte de una pregunta o modelo que justifique su estudio. A continuación se desarrolla la estructura matemática que permite responderla; después se presenta un ejemplo pequeño que hace transparentes las operaciones. El código extiende la exploración a dimensiones o conjuntos de datos que no conviene calcular manualmente. Finalmente, se interpreta la salida: residuo, error, rango, condición, convergencia, sensibilidad, estabilidad o varianza explicada, según el método.

## Código y visualización

El código debe ser reproducible, comentado y modular. Las visualizaciones interactivas deben incluir parámetros con interpretación matemática, ejes rotulados, unidades cuando proceda y una explicación de lo que cambia y lo que permanece fijo. Cuando ipywidgets no esté disponible, el cuaderno debe conservar una ruta de ejecución estática. Ninguna gráfica sustituye la explicación del fenómeno representado.

## Referencias

Cada notebook termina con “Referencias bibliográficas y lectura orientada”. Se registra autoría, año, título completo, edición, editorial, ISBN o DOI y el capítulo o sección exacta. La lectura principal debe respaldar la matemática del tema; la documentación de NumPy, SciPy o Matplotlib se cita por separado como apoyo de implementación. Los cursos MIT, Harvard, Oxford y Stanford se presentan como referentes curriculares, no se describen como libros si no existe un texto publicado identificable.

## Conservación

El material original se preserva en `_archivo/`. Las modificaciones editoriales se añaden a los notebooks activos sin eliminar los ejemplos originales. Si un tema se traslada de curso, queda registrado en la matriz de trazabilidad y en el índice de archivo.
