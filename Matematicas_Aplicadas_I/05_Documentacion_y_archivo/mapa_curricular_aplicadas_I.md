# Mapa curricular de Matemáticas Aplicadas I

## Fuente de alcance

El syllabus oficial de Matemáticas Aplicadas I, periodo 202610, organiza el curso en **tres unidades**. Es la referencia normativa para elegir los contenidos de videos, Cuadernos Colab, laboratorios y documentos de apoyo de este curso.

Los materiales de presentaciones heredados de otro profesor son referencias complementarias. Sus ejemplos pueden inspirar una narración, pero sus divisiones, cifras y listas de aplicaciones no definen el currículo oficial. Antes de convertir un ejemplo de esos materiales en contenido académico del curso, cotejarlo con el Cuaderno Colab oficial o con el profesor.

## Unidades y estado audiovisual

| Unidad oficial | Contenidos del syllabus | Estado de los videos |
|---|---|---|
| 1. Aproximaciones, desigualdades y comportamiento de funciones | Comportamiento de funciones reales mediante métodos numéricos, gráficos y algoritmos; errores de estimación; continuidad como base de métodos numéricos; sucesiones y series. | Pendiente definir videos y actividades a partir del Cuaderno Colab oficial. |
| 2. Operadores diferenciales, tasas de cambio, aproximaciones de primer orden y optimización en una variable | Derivación aplicada; optimización; interpretación de la derivada como aproximación lineal; solución numérica de EDO; ceros y ecuaciones no lineales. | V000 trata derivadas, tasas y aplicaciones, así que cubre solo una parte de la unidad. Sus archivos y el render aprobado aún dicen **Unidad 1**; corregir ese rótulo antes de una nueva exportación. |
| 3. Operadores integrales, tasas de cambio y condiciones iniciales | Integración y aplicaciones en varios registros de representación; simulación de situaciones concretas mediante métodos numéricos clásicos. | V001 trata integral definida y sumas de Riemann. Su rótulo **Unidad 3** coincide con el syllabus; cotejar la secuencia con los Cuadernos Colab 11–14. |

## Material oficial de la Unidad 3

El libro oficial del curso publica el Cuaderno 09 (integral definida), el 12 (sumas de Riemann), el 13 (aproximaciones por trapecio, punto medio y Simpson) y el 14 (teorema fundamental del cálculo). El Colab 12 verifica el ejemplo de `x²+1` en `[-1,2]`, con `n=6`, suma izquierda `5.375` y derecha `6.875`. Esto valida ese ejemplo y esos métodos, pero no valida las cifras heredadas de demanda eléctrica, tanque, población, infusión o vehículo que aparecen como contexto en el borrador V001.

Referencias oficiales: [Cuaderno 09](https://icesi-ma.github.io/Matematicas-Aplicadas-I/notebooks/aplicadas1-cuad11/), [Cuaderno 10](https://icesi-ma.github.io/Matematicas-Aplicadas-I/notebooks/aplicadas1-cuad12/), [Cuaderno 11](https://icesi-ma.github.io/Matematicas-Aplicadas-I/notebooks/aplicadas1-cuad13/) y [Cuaderno 19](https://icesi-ma.github.io/Matematicas-Aplicadas-I/notebooks/aplicadas1-cuad14/).

## Criterios para los entregables de cada unidad

- **Video:** explicar una idea del syllabus con representaciones simbólicas, gráficas, numéricas y contextos pertinentes. Los ejemplos heredados son opcionales y deben verificarse. La narración no debe mencionar archivos fuente ni presentar una lista de aplicaciones heredada como temario oficial.
- **Cuaderno Colab:** ejecutar y explorar los mismos modelos, datos y métodos numéricos que aparecen en el video y el laboratorio; incluir comprobaciones reproducibles de valores y unidades.
- **Laboratorio:** proponer una situación de modelamiento y análisis con objetivos vinculados a los resultados de aprendizaje de la asignatura. Alinear el uso de IAG con el nivel que especifique el syllabus o la guía del laboratorio.
- **PDF de apoyo:** acompañar el aprendizaje con conceptos, instrucciones, preguntas y fuentes verificables. Mantenerlo coherente con el video y el Colab; no trasladar referencias bibliográficas a la pantalla del video.

## Orden de verificación

1. Syllabus oficial vigente.
2. Cuaderno Colab oficial y materiales de la unidad.
3. Confirmación del profesor para decisiones de alcance o interpretaciones ambiguas.
4. Material heredado de terceros, solo como referencia y nunca como definición del temario.

## Relación con la arquitectura I–IV recibida

La entrega de arquitectura digital del 17 de diciembre de 2026 amplía el repositorio a Matemáticas Aplicadas I, II, III y IV. Los cursos completos están en la raíz del repositorio, y la documentación fuente, auditorías y cronogramas están en [`../../Documentacion_transversal/arquitectura_digital_i_iv/`](../../Documentacion_transversal/arquitectura_digital_i_iv/).

Este mapa conserva el alcance curricular oficial ya documentado para Aplicadas I. Los cronogramas y mapeos de los cuatro cursos incluidos en la entrega son material de trabajo; sus propios documentos advierten que los syllabus oficiales vigentes no estaban incluidos y que datos institucionales deben cotejarse antes de su adopción administrativa.
