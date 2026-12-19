# Matemáticas Aplicadas IV

**Universidad Icesi**  
Departamento de Ciencias Físicas, Exactas y Energía  
Facultad de Ingeniería, Diseño y Ciencias Aplicadas  
Código de asignatura: 11357 - CFT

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

Las siete Colabs están en `Evaluaciones/`. Se formaron mediante la integración temática de las diez actividades complementarias originales y de los tres Colabs del repositorio previo. Los diez archivos fuente se preservan en el paquete histórico/docente y no se presentan como diez calificaciones adicionales. La ponderación del 30 % corresponde exclusivamente a las siete entregas Colab consolidadas.

Las Jornadas son evaluaciones individuales, escritas y presenciales de dos horas, sin computador, celular ni asistencia digital. **Los instrumentos de Jornada y sus claves no forman parte del repositorio público para estudiantes**; se conservan en el paquete docente restringido. Se entregan fragmentos de código y salidas ya calculadas para interpretación.

El proyecto final representa el 10 % y se desarrolla en nivel 5 de uso de IAG. El equipo debe documentar el uso de estas herramientas y reflexionar sobre utilidad, limitaciones, fiabilidad e impacto ético, técnico y académico.

## Estructura del repositorio

- `Notebooks/`: capítulos de contenido del libro Colab.
- `Evaluaciones/`: siete entregas Colab calificables.
- `Entregas/`: guía de orientación; las diez fuentes originales fueron integradas en las siete Colabs y preservadas en el paquete docente/histórico.
- Las Jornadas presenciales se distribuyen exclusivamente mediante el paquete docente restringido.
- `Proyecto/`: consigna, experimentos y criterios del proyecto final.
- Los archivos originales y las versiones históricas se conservan únicamente en el paquete docente restringido; no se publican en el repositorio estudiantil.

Los cuadernos desarrollan los conceptos mediante prosa matemática, ecuaciones justificadas, ejemplos, gráficas interpretadas y experimentación computacional. Los controles interactivos usan `ipywidgets`; cuando la plataforma no los representa, se mantienen implementaciones y salidas reproducibles.

Cada cuaderno incluye lecturas dirigidas con título completo y capítulo o sección pertinente. La bibliografía general y el mapa de lecturas están en `BIBLIOGRAFIA_Y_MAPA_DE_LECTURAS.md`. La matriz de trazabilidad documenta los contenidos conservados, las correcciones y las ampliaciones.

## Articulación con Matemáticas Aplicadas I–III

La secuencia del programa se interpreta como una progresión y no como una repetición de algoritmos. De Matemáticas Aplicadas I se reciben como prerrequisitos la separación de variables, el método de Euler para EDO escalares, la interpretación de errores y los primeros modelos de calibración. En IV esos elementos solo se recuerdan cuando sirven de punto de comparación: el desarrollo nuevo se concentra en métodos de orden superior, control adaptativo, sistemas de EDO y análisis de estabilidad. El método de Euler se extiende a sistemas vectoriales en la Unidad 2.

Matemáticas Aplicadas II aporta las representaciones vectoriales y matriciales, el cálculo multivariable y la Jacobiana; Matemáticas Aplicadas III profundiza en sistemas lineales, valores propios, diagonalización y álgebra lineal numérica. IV utiliza estas herramientas para analizar la dinámica de sistemas, sin volver a desarrollar como contenido nuevo toda la teoría algebraica anterior. La calibración de modelos dinámicos de IV extiende la estimación escalar y el ajuste de datos previos hacia modelos diferenciales con parámetros y trayectorias temporales.


## Cronograma propuesto de 16 semanas

El cronograma detallado se mantiene en `DISTRIBUCION_PROPUESTA_16_SEMANAS.md` y es la referencia operativa para fechas, entregas y fronteras de unidad. La secuencia es: U1 semanas 1–4, Jornada 1 semana 5; U2 semanas 6–10, Jornada 2 semana 11; U3 semanas 12–15, Jornada 3 semana 16. La primera clase posterior a cada Jornada inicia la unidad siguiente. El proyecto se entrega en semana 15; la Jornada 3 es un parcial independiente.

Hitos orientadores del proyecto: semana 4 (modelo y datos), semana 8 (simulación de referencia), semana 14 (equilibrio, Jacobiana y calibración) y semana 15 (validación y entrega). Los hitos de avance se usan para retroalimentación; el proyecto conserva su 10 % global.

### Ciclo de trabajo de cada Colab

En la sesión de asignación se explica el problema y se precisan datos, parámetros y criterios. En la siguiente sesión se desarrolla el contenido y se trabaja la actividad; la entrega se realiza en la fecha indicada de la semana de cierre. El docente puede ajustar fechas sin alterar la ponderación institucional.


## Cronograma

Consulte `DISTRIBUCION_PROPUESTA_16_SEMANAS.md` para la distribución de las 16 semanas, horas semanales, créditos, entregas, Jornadas y proyecto.
