# Guía editorial y bibliográfica para los cuadernos de Matemáticas Aplicadas I–IV

## Propósito

Los repositorios deben funcionar como libros universitarios de matemáticas aplicadas acompañados de experimentación computacional. El notebook no es una presentación de diapositivas ni una hoja de instrucciones para ejecutar código. Su texto debe enseñar: plantea una pregunta, construye los conceptos necesarios, desarrolla el argumento matemático, muestra un ejemplo y conduce al estudiante a experimentar e interpretar.

## Escritura matemática

La exposición se redacta en párrafos completos, con tono académico claro y natural. Las listas se reservan para clasificaciones, algoritmos, hipótesis o instrucciones cuya estructura realmente se beneficie de ellas. No se sustituyen las explicaciones por definiciones aisladas, colecciones de fórmulas o fragmentos de código sin contexto.

Cada concepto se introduce desde el problema que permite comprender. Se distinguen con precisión hipótesis, definiciones, resultados, interpretaciones y limitaciones. Cuando un método se presenta, se explica de dónde procede, qué problema resuelve, por qué puede funcionar y bajo qué condiciones deja de ser confiable. Los argumentos formales se desarrollan al nivel que corresponde al curso; no se afirma una garantía de convergencia, estabilidad o precisión si las hipótesis no han sido expuestas.

La notación se mantiene consistente dentro del cuaderno. Se definen las variables, parámetros, unidades y dominios antes de utilizarlos. Los términos técnicos se introducen en español y, cuando resulte útil para consultar bibliografía internacional, se indica una vez el término inglés correspondiente.

## Secuencia de enseñanza

La organización de un cuaderno se adapta al tema, pero debe construir una progresión comprensible. Puede comenzar con una situación de ingeniería o ciencias; continuar con la pregunta matemática que plantea; introducir las definiciones y resultados requeridos; desarrollar un procedimiento o ejemplo a mano; y luego trasladar la experimentación al código. La salida computacional se interpreta en prosa, incluyendo unidades, escalas, precisión, comportamiento y posibles fallos. El cuaderno termina con actividades que exigen modificar hipótesis o parámetros, comparar resultados y justificar conclusiones.

Los ejemplos resueltos deben mostrar los pasos relevantes y explicar las decisiones. No deben convertirse en largas colecciones de ejercicios mecánicos. El cálculo manual se limita a los pasos que ayudan a comprender la estructura del método; las operaciones extensas se delegan al computador y se evalúan mediante interpretación crítica.

## Gráficas y experimentación

Toda gráfica tiene título informativo, ejes rotulados, unidades cuando correspondan y leyenda si compara objetos. El texto explica qué representa y qué conclusión permite extraer. Una visualización no se incluye como decoración: debe ayudar a observar convergencia, error, estabilidad, geometría, sensibilidad, comportamiento dinámico o comparación entre métodos.

La interactividad se implementa cuando el estudiante puede aprender al cambiar parámetros: pasos, tolerancias, datos, condiciones iniciales, coeficientes, tamaños de muestra, regularización o parámetros del modelo. Los controles deben actualizar la gráfica y las cantidades interpretadas. Cuando el entorno no dispone de `ipywidgets`, el notebook conserva una ejecución de referencia reproducible y una salida estática. Las semillas aleatorias se fijan cuando se requiere reproducibilidad y se explica por qué.

El código se presenta por bloques con una finalidad identificable. Las funciones tienen nombres descriptivos y comentarios que aclaran decisiones no obvias. Después de cada experimento se interpreta el resultado; el estudiante no debe inferir el significado de una salida de Python sin guía conceptual.

## Referencias bibliográficas

Cada notebook termina con una sección titulada **Referencias bibliográficas y lectura orientada**. Para cada obra se escribe la referencia completa: autores, año, título íntegro, edición, editorial y ISBN o DOI cuando estén disponibles. A continuación se indica el capítulo, la sección, la conferencia o el intervalo de páginas realmente relacionado con el contenido del cuaderno. No se atribuyen capítulos a una edición distinta de la citada.

Las referencias matemáticas son la fuente principal de las definiciones, demostraciones y métodos. La documentación de Python, NumPy, SciPy, Matplotlib, Jupyter o ipywidgets se incluye por separado como apoyo técnico y no sustituye la referencia matemática.

Las páginas oficiales de MIT, Harvard, Oxford y Stanford se identifican como **referentes curriculares** cuando permiten documentar la procedencia o la organización de un tema. No se inventa un libro obligatorio cuando la página del curso no lo especifica. Si el texto de una universidad es electrónico y de acceso institucional, se describe como tal, sin atribuirle ISBN, editorial o una ficha comercial inexistente.

## Conservación del material

El contenido original se conserva salvo redundancia curricular comprobada. Cuando un tema se traslada, se registra su nueva ubicación y se mantiene una copia histórica en el archivo del repositorio. No se eliminan contenidos por reducir extensión. Los métodos avanzados pueden clasificarse como núcleo, aplicación computacional o extensión, sin confundir una menor profundidad de tratamiento con su supresión.

## Criterios para entregas y jornadas

Las entregas Colab deben contener datos o un problema delimitado, explicación, celdas de código iniciales o parcialmente completables, experimentación, visualización, interpretación y criterios de evaluación específicos. No deben ser plantillas vacías que solo pidan escribir una respuesta.

Las Jornadas de Solución de Problemas evalúan razonamiento individual. Son apropiados los fragmentos de código y salidas previamente calculadas que el estudiante debe leer, interpretar, corregir o contrastar sin ejecutar el programa. Se evalúan la comprensión del método, las hipótesis, la interpretación de errores y la calidad de la justificación, además de cálculos manuales breves cuando cumplen una función conceptual.

## Estado de esta entrega

### Matemáticas Aplicadas I

Los cuadernos nuevos 15–20 se desarrollaron y probaron. Los cuadernos originales 1–14 permanecen preservados y su reescritura editorial integral continúa pendiente; la incorporación de referencias bibliográficas no se presenta como una revisión completa de su prosa.

### Matemáticas Aplicadas II

El repositorio activo sigue la propuesta de rediseño v4 y la transición histórica entre cursos: (1) vectores, matrices, datos y funciones multivariables; (2) operadores diferenciales y optimización multivariable; (3) integración doble y triple trasladada desde la antigua primera unidad de Aplicadas III. El material de integración unidimensional, cuadratura unidimensional y EDO escalares se aborda en Aplicadas I y no se repite como unidad en II. La secuencia pública contiene doce cuadernos numerados consecutivamente y distribuidos 4–4–4.

Los doce cuadernos de contenido y las siete Entregas integradoras se ejecutaron individualmente en kernels locales limpios. Se incorporó el desarrollo efectivo de covarianza/correlación descriptiva al Cuaderno 3; se integraron auditorías previas de los cuadernos fuente de vectores y funciones multivariables; se sustituyeron applets remotos y referencias de imágenes ausentes por visualizaciones locales. La teoría formal de subespacios, independencia, bases y dimensión se reserva para Aplicadas III; en II, las combinaciones lineales se usan operativamente.

Las tres Jornadas vigentes y sus versiones históricas están en un paquete docente restringido. No se encontraron claves de solución independientes en el paquete fuente. Los notebooks y Entregas originales se conservan en `_archivo/` para trazabilidad.

### Matemáticas Aplicadas III y IV

Sus contenidos y repositorios no forman parte de esta entrega editorial de II. Se mantienen en la versión curricular acordada y serán intervenidos en lotes posteriores, siguiendo los mismos criterios de conservación, referencias bibliográficas y escritura matemática.

La comprobación de ejecución se refiere a los notebooks activos de contenido y entregas de II ejecutados en el entorno de validación. No constituye todavía una certificación de publicación completa mediante MyST o Binder; esa publicación debe probarse en el entorno institucional antes de desplegar el repositorio.
