# Guía editorial y bibliográfica para la colección Matemáticas Aplicadas I–IV

## Propósito editorial

Los cuatro repositorios deben funcionar como una colección coherente de libros universitarios de matemáticas aplicadas para estudiantes de ingeniería. Cada cuaderno tiene que enseñar una idea y su uso razonado; no debe ser una diapositiva extensa, un glosario de definiciones ni una secuencia de celdas de código sin interpretación.

## Construcción matemática

La exposición comienza por una pregunta de ciencia o ingeniería, un fenómeno o una limitación de un procedimiento conocido. A partir de esa motivación, el texto construye los objetos matemáticos necesarios y explica qué representan. Las definiciones se presentan cuando ya existe una necesidad conceptual; después se aclaran sus hipótesis, consecuencias y límites.

Cuando se introduce una fórmula o un algoritmo, debe explicarse de dónde procede. Según el tema, esto puede tomar la forma de una demostración breve, una derivación desde una ley física, un argumento geométrico, la expansión de Taylor que justifica un método, una interpretación variacional o el análisis de un error. No se exige formalismo de un curso de análisis matemático, pero sí que el estudiante pueda reconstruir el razonamiento esencial y explicar por qué la fórmula es adecuada.

Los resultados que dependen de hipótesis deben enunciar esas hipótesis. No se afirma convergencia, estabilidad, unicidad, optimalidad o precisión sin indicar las condiciones relevantes. Se distinguen claramente: el modelo matemático, la solución exacta si se conoce, la aproximación numérica, el residuo, el error verdadero y los estimadores de error.

## Ejemplos y ejercicios

Cada cuaderno desarrolla al menos un ejemplo completo y representativo. El ejemplo debe indicar datos, incógnitas, supuestos, unidades cuando tengan sentido, pasos relevantes y una interpretación final. No basta con mostrar una salida de Python ni con presentar un resultado final sin explicar las decisiones.

Las actividades deben avanzar desde comprensión hasta transferencia. Se incluyen preguntas para interpretar una representación, justificar una afirmación, comparar métodos, detectar un error, modificar supuestos y formular conclusiones en un contexto nuevo. Los cálculos manuales extensos se evitan cuando no aportan comprensión; se conserva el cálculo breve que revela la estructura del método y se delega al computador el trabajo repetitivo.

## Gráficas y representaciones

Una figura debe tener propósito matemático: mostrar geometría, tendencia, convergencia, error, sensibilidad, estabilidad, región de integración, trayectoria, espacio de soluciones o comparación de modelos. Los ejes, unidades, leyendas y escalas deben ser correctos. El texto que acompaña la figura explica qué se observa, qué se puede inferir y qué no puede concluirse solo a partir de una gráfica finita.

La representación puede ser una figura estática, una animación, una tabla, un diagrama, un applet o un control interactivo. No se exige un widget en cada capítulo: la interacción se incorpora cuando cambiar un parámetro ayuda a comprender el concepto. Cuando `ipywidgets` no está disponible, debe existir una ejecución de referencia sin controles. Los recursos externos (por ejemplo, GeoGebra) se acompañan de una explicación alternativa suficiente para que el cuaderno no dependa exclusivamente de un servicio remoto.

## Código y reproducibilidad

El código se divide en bloques con una función didáctica identificable. Las variables y funciones tienen nombres claros; los comentarios explican decisiones no obvias; las semillas aleatorias se fijan cuando se requiere reproducibilidad; y las dependencias se declaran en `requirements.txt`. Los experimentos reportan parámetros, tolerancias, número de evaluaciones, unidades y criterios de parada cuando son relevantes. Una ejecución sin excepción no demuestra que el algoritmo sea matemáticamente correcto: los resultados se contrastan con casos exactos, propiedades conocidas, invariantes o soluciones de referencia.

Las salidas deben ser interpretables y no depender de variables ocultas o de ejecutar celdas en un orden accidental. Un cuaderno debe poder ejecutarse desde un kernel limpio. Las descargas y fuentes externas deben tener alternativa local o sintética cuando sea razonable.

## Referencias y lecturas dirigidas

Cada notebook activo termina con una sección titulada **Referencias bibliográficas y lectura orientada**. Para cada obra se presenta la referencia completa: autores, año, título íntegro, edición, editorial y ISBN o DOI cuando estén disponibles. La lectura asignada debe especificar el capítulo, sección, conferencia o páginas que realmente respaldan el tema. No se atribuyen capítulos a otra edición ni se inventa una referencia institucional.

La bibliografía matemática sustenta definiciones, derivaciones y métodos. La documentación de Python, NumPy, SciPy, Matplotlib, Jupyter o `ipywidgets` se separa como apoyo técnico. Las páginas de MIT, Harvard, Oxford y Stanford se describen como referentes curriculares si documentan el alcance de un curso; no se presentan como libros de texto salvo que exista una obra concreta identificada.

## Consistencia de la colección

La notación, las convenciones, los nombres de métodos y la distinción entre contenido núcleo, aplicación computacional y profundización deben ser consistentes entre cursos. Un tema trasladado conserva su trazabilidad. Los contenidos originales se mantienen en el repositorio activo o en el archivo histórico, y toda supresión debe justificarse por redundancia curricular real y registrarse.

## Entregas y evaluaciones

En la versión 6 de Matemáticas Aplicadas I hay siete entregas calificables, numeradas de Entrega 1 a Entrega 7, reunidas en una única carpeta y con igual ponderación relativa dentro del 30 % total. Cada entrega debe tener un problema delimitado, datos, explicación, código ejecutable o completables, experimentación, visualización cuando aporte, preguntas de interpretación y criterios de evaluación explícitos. Las tres Jornadas presenciales conservan 20 % cada una y sus instrumentos permanecen reservados. El componente aplicado representa 10 % y se organiza como proyecto o actividades de laboratorio conforme al esquema vigente del grupo. La diferencia entre esta organización v5 y la tabla del PDF de syllabus está registrada para formalización.

## Control editorial

Antes de publicar se verifica: correspondencia con los RAA y las unidades del syllabus; exactitud matemática; redacción y notación; calidad de ejemplos y ejercicios; pertinencia de figuras; referencias y páginas/capítulos; ejecución desde kernel limpio; integridad de archivos y enlaces; y compilación MyST en CI. La ejecución de Python no sustituye la revisión visual del renderizado ni la aprobación docente.
