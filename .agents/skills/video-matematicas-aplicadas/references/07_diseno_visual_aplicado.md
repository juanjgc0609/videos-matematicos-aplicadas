# Diseño visual para Matemáticas Aplicadas

Esta referencia guía la decisión que conecta un modelo matemático con una representación audiovisual. El objetivo es mostrar cómo la matemática ayuda a describir, calcular, interpretar o decidir en una aplicación del curso. No presupone que todo deba convertirse en una gráfica de función ni que todo concepto admita una metáfora geométrica.

## 1. Anclaje aplicado y fidelidad al curso

Antes de diseñar una escena, registra la cadena que el episodio necesita explicar:

**situación o pregunta aplicada → sistema/datos → modelo y supuestos → idea matemática → procedimiento analítico o numérico → interpretación con unidades → decisión o conclusión → límite relevante.**

No todos los videos necesitan recorrer todos los eslabones con igual detalle. Selecciona los que exige el objetivo del syllabus y la continuidad con el laboratorio/Colab. La aplicación no debe quedar como una anécdota de apertura o una lista final de usos: debe motivar la pregunta matemática y reaparecer cuando se interpretan los resultados.

Mantén una ficha de fidelidad del curso por episodio:

- curso/unidad, resultado de aprendizaje y alcance aprobado;
- fuentes vigentes y prioridad: syllabus, materiales oficiales, notebook/Colab, responsable del curso y fuentes externas verificables;
- orden y notación que usa la asignatura, prerrequisitos y conexión explícita al laboratorio;
- datos, código, versiones, unidades, supuestos y resultados reproducibles;
- extensiones que se presentan como contexto y no como contenido evaluable;
- discrepancias entre fuentes y decisión tomada.

El syllabus fija el alcance; los materiales oficiales determinan el lenguaje y el enfoque; el notebook permite contrastar procedimientos y resultados. Si estos elementos no coinciden, no ocultes la discrepancia en una animación: aclárala antes del guion.

## 2. Taller de concepto visual

Completa una ficha breve por concepto importante antes del storyboard:

1. **Afirmación central:** una oración que pueda verificarse. Si contiene dos afirmaciones independientes, sepáralas.
2. **Trabajo aplicado:** qué pregunta, estimación, predicción o decisión ayuda a resolver este concepto en el curso.
3. **Objetos y espacios:** nombra cada objeto, su espacio/dimensión, unidades y papel (dato, incógnita, parámetro, estado, aproximación, error o resultado). Distingue coordenadas y objeto cuando importe.
4. **Estado de conocimiento:** separa lo medido, lo supuesto, lo modelado, lo calculado y lo aproximado.
5. **Cambio e invariantes:** define qué varía en la escena, qué queda fijo y qué relación o propiedad debe poder reconocerse.
6. **Pregunta visual:** qué debería poder contestar el espectador al mirar el cambio, incluso antes de leer una fórmula.
7. **Casos:** escoge un ejemplo principal que revele el mecanismo, luego comprueba un caso límite, un caso que falla o una condición que cambie la interpretación. No dejes que un caso excepcional parezca general.
8. **Límite de la imagen:** anota qué no representa el dibujo o la simulación y cómo evitar que el público lo infiera incorrectamente.

Propón representaciones de familias distintas antes de elegir: geometría/transformación; objeto físico o proceso; espacio de datos; diagrama relacional/algorítmico; evolución temporal; simulación; comparación de escenarios; álgebra visual; o una combinación de vistas coordinadas. Elige la que explique la afirmación y la aplicación con menos carga extra, no la que permita más efectos.

Valora cada opción por fidelidad matemática, conexión con la aplicación, legibilidad, capacidad de mostrar cambio, costo cognitivo, factibilidad y novedad respecto de escenas recientes. Novedad significa una representación pertinente que ayude a comprender; no un efecto sorprendente añadido por sí mismo.

## 3. Vocabulario de representaciones, no catálogo de recetas

Usa esta tabla como preguntas generativas, no como obligación temática:

| Estructura que se quiere explicar | Representaciones que pueden servir | Pregunta de rigor |
|---|---|---|
| Relación entre cantidades | Gráfica, instrumento/medidor, proceso físico o vistas enlazadas | ¿La escala, dominio, unidades y causalidad son correctos? |
| Acumulación o balance | Flujo de entradas/salidas, contador, cajas/particiones, inventario antes/después | ¿Se conserva el balance y se distingue tasa de cantidad acumulada? |
| Transformación lineal | Cuadrícula y objetos de prueba; imágenes de vectores base; composición paso a paso | ¿Se fija el origen y se preservan combinaciones lineales? ¿La interpolación representa realmente el camino mostrado? |
| Mínimos cuadrados y ajuste | Datos y predicción en el espacio observado; residuales; subespacio/proyección solo cuando la dimensión se declara; paisaje del error | ¿Qué norma se minimiza? ¿Son correctas las dimensiones, la ortogonalidad y la escala? ¿Qué cambia con ruido o mal condicionamiento? |
| Métodos iterativos | Tabla y estado de cada iteración, trayectoria, residuo/error vs. iteración o tamaño de paso | ¿Se muestra el método exacto, el criterio de paro y cuándo converge o falla? |
| Varias variables | Superficie con cortes, curvas de nivel, campo vectorial y vistas 2D coordinadas | ¿Se distinguen valor escalar, gradiente, dirección y derivada direccional? |
| Ecuación diferencial | Campo de pendientes, trayectoria temporal, retrato de fase y condiciones iniciales | ¿La representación distingue campo, solución particular, estabilidad y plano de fases? |
| Datos/IA | Datos observados, modelo, error, validación y comportamiento fuera de muestra | ¿Se distingue ajuste de entrenamiento de generalización? ¿Se declaran datos sintéticos y límites? |
| Estructura de dependencias | Diagrama, grafo o flujo de cálculo con estados intermedios | ¿Las flechas describen una dependencia/operación real y su orden? |

No fuerces todos los modos de visualización en un mismo video. Una sola vista bien explicada puede ser superior a tres paneles. Varias vistas solo se justifican cuando muestran el mismo estado o cálculo desde espacios complementarios y sus valores permanecen sincronizados.

## 4. Puente entre álgebra, geometría y aplicación

- Da a datos, modelo, parámetro, salida y error señales visuales estables dentro de un episodio. Si una identidad entre símbolos y objetos reduce esfuerzo en la serie, conserva esa convención, pero no codifiques únicamente con color: añade forma, posición, grosor o etiqueta.
- Introduce cada símbolo cuando se necesite y enlázalo visualmente con el objeto que representa. La voz explica la relación; no se limita a leer la fórmula o nombrar el color.
- Distingue una representación exacta de una proyección, una analogía, una simulación y una ilustración esquemática. Rotula o di cuándo una figura 3D proyecta un espacio de dimensión mayor, cuándo una escala no es física o cuándo una metáfora tiene límites.
- No infieras distancias, ángulos, perpendicularidad, áreas ni magnitudes de una imagen si los ejes o la proyección no los preservan. En transformaciones, un movimiento de interpolación debe corresponder a la transformación estudiada o identificarse claramente como transición gráfica.
- Calcula desde el mismo modelo reproducible los puntos, vectores, proyecciones, datos y curvas que aparecen en el render. Para cálculos sensibles, compara con métodos numéricos adecuados y reporta precisión/condicionamiento; no uses una fórmula numéricamente inestable solo porque sea fácil de animar.
- Haz que los casos especiales se reconozcan como tales. Comprueba si simetría, ortogonalidad, separabilidad, convexidad, ausencia de ruido u otras condiciones están ocultando el fenómeno que se quiere enseñar.

## 5. Manim y animación hecha a la medida

Manim es una herramienta y una biblioteca de primitivas, no un estilo acabado. Si la representación estándar no hace visible el significado, construye un `Mobject`, un `VMobject`, un `ValueTracker`, un updater o una clase reutilizable que lo haga. Ejemplos de componentes posibles: mapa lineal que transforma simultáneamente cuadrícula y vectores; puntos de datos enlazados a un residuo; una iteración numérica que conserva estados; campo de pendientes acoplado a soluciones; diagrama de algoritmo que revela operaciones; o un paisaje de error con su trayectoria.

Antes de animar, define entradas, estado, correspondencia matemática, unidades, controlador, invariantes y estado final del componente. Calcula geometría y muestras desde funciones verificables; fija semillas para simulaciones aleatorias; controla dominios, precisión y casos singulares. Los updaters deben mantener el significado durante cualquier frame, no solo en el cuadro final. Evita interpolaciones que introduzcan compresión, expansión, cruces o colapsos que la transformación matemática no produce. Si la interpolación es solo una transición visual, no la presentes como evidencia del fenómeno.

La biblioteca común puede compartir tipografía, paleta, grosores, grillas y componentes de composición; las representaciones pedagógicas se personalizan según el concepto. No reutilices la misma escena con otra etiqueta si la relación matemática cambió.

## 6. Historia aplicada, originalidad y diálogo

Encuentra la historia en una pregunta real del modelo: qué decisión falta, qué predicción sorprende, qué información se mide, por qué un método aproximado sería necesario o qué supuesto falla. Entre arcos válidos están: anticipar y comprobar; método simple y limitación; comparar dos representaciones; seguir una cantidad entre espacios; reconstruir una causa a partir de datos; o elegir un método bajo restricciones. Son opciones, no moldes.

Cada escena debe cambiar la comprensión o el estado del problema. Las transiciones conectan causas: la respuesta parcial deja una pregunta que hace necesario el siguiente objeto. No inventes una paradoja, un riesgo o una urgencia, ni prometas una aplicación que los datos no respaldan. La narración interpreta el porqué y los límites; la imagen muestra el cómo. Deja pausas donde hace falta observar o predecir y recupera el caso aplicado al interpretar el resultado.

Revisa variedad en tres planos: variedad de representaciones dentro del episodio; progresión de preguntas y revelaciones; y variedad entre episodios. Repite una forma solo si la comparación, la analogía o la continuidad curricular gana algo con esa repetición.

## 7. Compuertas de rigor y legibilidad antes del render

Antes de escribir la animación completa:

1. Revisa la ficha de fidelidad y el modelo con un experto/Claude cuando esté disponible; resuelve objeciones con fuentes y cálculo independiente.
2. Renderiza fotogramas clave estáticos (inicio, configuración, cambio crítico, resultado, máxima densidad). Revisa espacio para título, figura, fórmula y valores; no se permite superposición ni información fuera de cuadro.
3. Verifica ecuaciones, unidades, dimensiones, dominio, escalas, orientación, condiciones del método, cifras mostradas y relación entre color/objeto.
4. Ejecuta las funciones que generan la geometría o los valores numéricos y compara los resultados animados con el modelo/notebook.
5. Haz una revisión sin audio: ¿qué relación parece mostrar la animación y qué conclusión errónea podría sugerir? Luego revisa audio solo: ¿se entiende el razonamiento sin depender de elementos que la voz no explica?
6. Comprueba el ritmo en movimiento con audio final. La acción inicia cuando se nombra, se desarrolla durante el razonamiento y permanece el tiempo necesario para leer y entender.

Guarda por escena una nota de fidelidad: `exacta`, `cálculo numérico`, `esquemática/proyección`, `analogía` o `transición visual`, con sus límites. La revisión de Claude, capturas o pruebas estáticas informa el control de calidad, pero no sustituye ver el video completo.

## Fuentes para inspirar principios, no copiar estilos

- [3Blue1Brown — About](https://www.3blue1brown.com/about/): correspondencia entre movimiento y explicación; advertencia sobre mover fórmulas sin significado.
- [3Blue1Brown — Abstract vector spaces](https://www.3blue1brown.com/lessons/abstract-vector-spaces/): ejemplo de cómo alternar intuición concreta y abstracción.
- [Veritasium — About](https://www.veritasium.com/about): referencia para construir narración de investigación y curiosidad.
- [Codist — canal](https://www.youtube.com/@CodistCS): referencia visual para explicar sistemas y procesos técnicos con motion graphics; estudiar legibilidad y secuenciación, sin copiar su formato o ritmo como plantilla.
- [Mathologer — canal](https://www.youtube.com/@Mathologer): referencia para revelaciones basadas en demostraciones visuales.
- [The Coding Train — desafíos de programación creativa](https://thecodingtrain.com/challenges): fuente de ideas sobre simulación programable y exploración, adaptadas con rigor y ritmo académico.
- [Mayer y Fiorella, principios para reducir procesamiento ajeno a la tarea](https://www.cambridge.org/core/books/abs/cambridge-handbook-of-multimedia-learning/principles-for-reducing-extraneous-processing-in-multimedia-learning-coherence-signaling-redundancy-spatial-contiguity-and-temporal-contiguity-principles/C98AB3A6CE760DD63C048936EA0B3B44): coherencia, señalización y contigüidad espacial/temporal como controles de claridad.

Estos ejemplos son referencias de prácticas observables. La serie desarrolla voz, ritmo, diseño, narrativa y códigos visuales propios.
