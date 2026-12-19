# Matemáticas Aplicadas IV

**Universidad Icesi**  
Departamento de Ciencias Físicas, Exactas y Energía  
Facultad de Ingeniería, Diseño y Ciencias Aplicadas  
Código de asignatura: 11357 - CFT

## Información general del curso

| Dato | Información |
|---|---:|
| Créditos académicos | **3** |
| Intensidad semanal | **4 horas** |
| Duración | **16 semanas** |
| Horas del semestre | **64 horas** |
| Cuadernos de contenido | 16 |
| Unidades | 3 |

## Presentación

El curso desarrolla herramientas matemáticas y computacionales para formular, analizar y resolver problemas de ciencias e ingeniería mediante ecuaciones diferenciales ordinarias. La enseñanza articula representaciones simbólicas, gráficas y numéricas; modelos, análisis cualitativo y métodos numéricos; y el uso crítico de herramientas de cómputo. Se privilegia la comprensión conceptual y la interpretación de resultados sobre la repetición mecánica de cálculos extensos.

## Organización curricular

1. **Unidad 1. EDO de primer orden y problemas de valor inicial:** modelos, solución analítica y cualitativa, campos de direcciones, Euler como referencia de Aplicadas I, métodos de orden superior, control del error y comparación de integradores. La calibración de modelos diferenciales de sistemas no se anticipa aquí; se desarrolla en la Unidad 3.
2. **Unidad 2. Sistemas lineales de EDO:** formulación vectorial y matricial, sistemas lineales, valores propios, retratos de fase, métodos numéricos para sistemas, estabilidad y rigidez.
3. **Unidad 3. Sistemas no lineales de EDO:** equilibrios, nulclinas, Jacobiana y linealización, modelos poblacionales, dinámica hamiltoniana y disipativa, Lyapunov, identificación y calibración multiparámetro de modelos diferenciales; SINDy como extensión.

## Evaluación y entregas del semestre

El curso se organiza en **ocho entregas académicas principales: siete entregas en Google Colab y un proyecto integrador**. Las siete Colabs conforman conjuntamente el 30 % de la nota; cada una se califica sobre 100 puntos y el promedio de las siete determina ese componente. El proyecto integrador representa el 10 %. Las tres Jornadas presenciales representan el 60 % restante (20 % cada una).

| Componente | Cantidad | Ponderación del curso |
|---|---:|---:|
| Entregas Colab 1–7 | 7 | 30 % en conjunto |
| Jornadas presenciales 1–3 | 3 | 60 % en conjunto (20 % cada una) |
| Proyecto integrador | 1 | 10 % |
| **Total** | **8 entregas + 3 Jornadas** | **100 %** |

Las siete Colabs están en `04_Evaluacion_de_resultados/Evaluaciones/`. Se formaron mediante la integración temática de las diez actividades complementarias originales y de los tres Colabs del repositorio previo. Los diez archivos fuente se preservan en el paquete histórico/docente y no se presentan como diez calificaciones adicionales. La ponderación del 30 % corresponde exclusivamente a las siete entregas Colab consolidadas.

Las Jornadas son evaluaciones individuales, escritas y presenciales de dos horas, sin computador, celular ni asistencia digital. **Los instrumentos de Jornada y sus claves no forman parte del repositorio público para estudiantes**; se conservan en el paquete docente restringido. Se entregan fragmentos de código y salidas ya calculadas para interpretación.

El proyecto final representa el 10 % y se desarrolla en nivel 5 de uso de IAG. El equipo debe documentar el uso de estas herramientas y reflexionar sobre utilidad, limitaciones, fiabilidad e impacto ético, técnico y académico.

## Estructura del repositorio

- `03_Experimentos_de_aprendizaje/Notebooks/`: capítulos de contenido del libro Colab.
- `04_Evaluacion_de_resultados/Evaluaciones/`: siete entregas Colab calificables.
- `04_Evaluacion_de_resultados/Entregas/`: guía de orientación; las diez fuentes originales fueron integradas en las siete Colabs y preservadas en el paquete docente/histórico.
- Las Jornadas presenciales se distribuyen exclusivamente mediante el paquete docente restringido.
- `04_Evaluacion_de_resultados/Proyecto/`: consigna, experimentos y criterios del proyecto final.
- Los archivos originales, las versiones históricas, las Jornadas y las claves se conservan únicamente en el paquete docente restringido; no se publican en este repositorio estudiantil.

Los cuadernos desarrollan los conceptos mediante prosa matemática, ecuaciones justificadas, ejemplos, gráficas interpretadas y experimentación computacional. Los controles interactivos usan `ipywidgets`; cuando la plataforma no los representa, se mantienen implementaciones y salidas reproducibles.

Cada cuaderno incluye lecturas dirigidas con título completo y capítulo o sección pertinente. La bibliografía general y el mapa de lecturas están en `BIBLIOGRAFIA_Y_MAPA_DE_LECTURAS.md`. La matriz de trazabilidad documenta los contenidos conservados, las correcciones y las ampliaciones.

## Articulación con Matemáticas Aplicadas I–III

La secuencia del programa se interpreta como una progresión y no como una repetición de algoritmos. De Matemáticas Aplicadas I se reciben como prerrequisitos la separación de variables, el método de Euler para EDO escalares, la interpretación de errores y los primeros modelos de calibración. En IV esos elementos solo se recuerdan cuando sirven de punto de comparación: el desarrollo nuevo se concentra en métodos de orden superior, control adaptativo, sistemas de EDO y análisis de estabilidad. El método de Euler se extiende a sistemas vectoriales en la Unidad 2.

Matemáticas Aplicadas II aporta las representaciones vectoriales y matriciales, el cálculo multivariable y la Jacobiana; Matemáticas Aplicadas III profundiza en sistemas lineales, valores propios, diagonalización y álgebra lineal numérica. IV utiliza estas herramientas para analizar la dinámica de sistemas, sin volver a desarrollar como contenido nuevo toda la teoría algebraica anterior. La calibración de modelos dinámicos de IV extiende la estimación escalar y el ajuste de datos previos hacia modelos diferenciales con parámetros y trayectorias temporales.


## Cronograma propuesto de 16 semanas

El curso tiene 3 créditos, 4 horas semanales y 64 horas en 16 semanas. El calendario completo, alineado con las tres unidades y las siete Entregas Colab, se encuentra en [Distribución de 16 semanas](05_Documentacion_y_archivo/DISTRIBUCION_PROPUESTA_16_SEMANAS.md). Las Jornadas cierran cada unidad: semana 5 (Jornada 1), semana 11 (Jornada 2) y semana 16 (Jornada 3); U2 inicia en la semana 6 y U3 en la semana 12.

### Ciclo de trabajo de cada Colab

En la sesión de asignación se explica el problema y se precisan datos, parámetros y criterios. En la siguiente sesión se desarrolla el contenido y se trabaja la actividad; la entrega se realiza en la fecha indicada de la semana de cierre. El docente puede ajustar fechas sin alterar la ponderación institucional.

## Arquitectura didáctica y recursos digitales

El curso articula cuatro piezas: **resultados de aprendizaje**, **recursos digitales**, **laboratorios** y **cuadernos/entregas**. La ruta sugerida para los conceptos centrales es video conceptual (una pieza puede reutilizarse en varios cuadernos), exploración del simulador y aplicación en una guía de laboratorio o Colab. El video introduce la idea; el simulador permite experimentar; el estudiante debe explicar y validar sus observaciones.

- [`01_Resultados_de_aprendizaje/`](01_Resultados_de_aprendizaje/README.md): resultados operativos y matriz de evidencias.
- [`02_Recursos_digitales/`](02_Recursos_digitales/README.md): catálogo de videos previstos y simuladores interactivos funcionales. La carpeta de videos queda reservada para la integración posterior del repositorio Manim; esta entrega no incorpora medios audiovisuales.
- [`03_Experimentos_de_aprendizaje/Laboratorios/`](03_Experimentos_de_aprendizaje/Laboratorios/README.md): guías con espacio de video, simulador asociado y actividades de aplicación.
- `03_Experimentos_de_aprendizaje/Notebooks/` y `04_Evaluacion_de_resultados/Entregas/`/`04_Evaluacion_de_resultados/Evaluaciones/`: contenidos y evidencias calificables vigentes.

Los nuevos laboratorios no modifican por sí mismos la ponderación del curso. La evaluación conserva la distribución descrita en el cronograma y el README.


## Arquitectura del repositorio

- [`01_Resultados_de_aprendizaje/`](01_Resultados_de_aprendizaje/)
- [`02_Recursos_digitales/`](02_Recursos_digitales/): Videos y Simuladores y herramientas.
- [`03_Experimentos_de_aprendizaje/`](03_Experimentos_de_aprendizaje/): laboratorios y notebooks por unidad.
- [`04_Evaluacion_de_resultados/`](04_Evaluacion_de_resultados/): entregas, evaluaciones cuando aplican y proyecto.
- [`05_Documentacion_y_archivo/`](05_Documentacion_y_archivo/)
- [`Paquete_Docente/`](Paquete_Docente/): paquete separado con instrumentos y materiales de circulación restringida.
