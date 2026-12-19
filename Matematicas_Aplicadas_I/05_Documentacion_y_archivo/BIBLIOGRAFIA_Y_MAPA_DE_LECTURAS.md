# Bibliografía y mapa de lecturas — Matemáticas Aplicadas I

La bibliografía se selecciona por el contenido matemático de cada capítulo. Las referencias distinguen entre textos de cálculo, análisis numérico y ecuaciones diferenciales. Las lecturas son dirigidas: cuando se indica un capítulo, se precisa la sección siempre que el índice editorial lo permite. La documentación de software se separa de las fuentes matemáticas.

## Textos principales

**Sloughter, Dan. (2020).** *Calculus From Approximation to Theory*. AMS/MAA Textbooks. American Mathematical Society. ISBN 978-1-4704-5588-0. Es una referencia especialmente pertinente para la articulación de aproximación, sucesiones, derivadas, integrales y series: el capítulo 1 introduce sucesiones y límites secuenciales; los capítulos 2–5 desarrollan funciones, derivadas, integrales y series de Taylor; los capítulos posteriores abordan funciones trascendentes, números complejos y ecuaciones diferenciales.

**Heath, Michael T. (2018).** *Scientific Computing: An Introductory Survey* (Revised 2nd ed.). Society for Industrial and Applied Mathematics (SIAM). ISBN 978-1-61197-557-4. Texto transversal de computación científica, con capítulos específicos de ecuaciones no lineales (5), optimización (6), interpolación (7), integración y diferenciación numéricas (8) y problemas de valor inicial para EDO (9). En el capítulo 1, §§1.2.1–1.2.7, desarrolla fuentes de aproximación, errores, condicionamiento, estabilidad y exactitud.

**Burden, Richard L., J. Douglas Faires y Annette M. Burden. (2016).** *Numerical Analysis* (10th ed.). Cengage Learning. ISBN 978-1-305-25366-7. Manual de métodos numéricos de nivel de pregrado: capítulos 2–5 para raíces, interpolación, diferenciación/integración numéricas y problemas de valor inicial. El capítulo 1 ofrece el marco de error y convergencia.

**Trefethen, Lloyd N. (2019/2020).** *Approximation Theory and Approximation Practice, Extended Edition*. Society for Industrial and Applied Mathematics (SIAM). ISBN 978-1-61197-593-2 (impreso); 978-1-61197-594-9 (electrónico). DOI: https://doi.org/10.1137/1.9781611975949. Referencia especializada para interpolación polinómica y aproximación: capítulo 2, nodos e interpolantes de Chebyshev; capítulo 3, polinomios y series de Chebyshev; capítulo 5, fórmula baricéntrica. Por su orientación y nivel, se utiliza como lectura de profundización, no como texto base obligatorio para todo el grupo.

**Boyce, William E., Richard C. DiPrima y Douglas B. Meade. (2017).** *Elementary Differential Equations and Boundary Value Problems* (11th ed.). John Wiley & Sons. Lectura: capítulo 2, §§2.2–2.3 para EDO separables y modelación de primer orden; §2.7 para el método de Euler; §2.8 para existencia y unicidad.

**Nocedal, Jorge y Stephen J. Wright. (2006).** *Numerical Optimization* (2nd ed.). Springer. DOI: https://doi.org/10.1007/978-0-387-40065-5. Referencia de profundización para formulación y solución de problemas de optimización; se asigna solo a los capítulos 18 y 20 donde se estudian optimización numérica y calibración.

## Mapa de lecturas por cuaderno

| Cuaderno | Tema principal | Lectura dirigida y propósito |
|---|---|---|
| 1 | Entorno Colab, estructura de un notebook y registro del trabajo | Documentación oficial de Google Colab, Jupyter y Python. Es un capítulo instrumental; no necesita bibliografía matemática. |
| 2 | Python, variables, operaciones y primeras representaciones | Tutorial oficial de Python, NumPy y Matplotlib. El objetivo es aprender a usar el entorno para experimentar; el software no se presenta como fuente teórica matemática. |
| 3 | Sucesiones, límites, convergencia y series | Sloughter, cap. 1 (sucesiones, límites secuenciales y series); MIT OCW 18.330, conferencias 1–2 (*Series and Sequences*). Heath, cap. 1 §§1.2.2–1.2.7 para distinguir error, condicionamiento y estabilidad en el uso numérico. |
| 4 | Funciones, dominio, transformaciones y familias elementales | Sloughter, cap. 2 (funciones). El texto se usa para conectar representación, transformación y aproximación. |
| 5 | Límites, continuidad y teorema del valor intermedio | Sloughter, cap. 2 (funciones y continuidad); Burden et al., cap. 2 §§2.1–2.4 para el uso del cambio de signo y el método de bisección; Heath, cap. 5 §§5.2 y 5.5.1 para existencia y encierro de raíces. |
| 6 | Propiedades y cálculo de límites | Sloughter, cap. 2. La lectura se utiliza para justificar las propiedades antes de aplicarlas a límites algebraicos y al comportamiento asintótico. |
| 7 | Definición e interpretación de la derivada | Sloughter, cap. 3 (derivadas y aproximaciones afines). |
| 8 | Derivación implícita y regla de la cadena | Sloughter, cap. 3 (derivación). La explicación del carácter local de una curva de nivel debe acompañar el cálculo algebraico. |
| 9 | Aproximación afín, Newton y diferenciación numérica introductoria | Sloughter, cap. 3; Burden et al., cap. 2 §§2.2–2.5 (iteración y raíces) y cap. 4 §4.1 (diferenciación numérica); Heath, cap. 5 §§5.4–5.5. |
| 10 | Extremos, optimización y modelación en una variable | Sloughter, cap. 3 para derivadas y optimización elemental; Heath, cap. 6 para métodos de optimización numérica; Nocedal y Wright, cap. 2 como profundización de condiciones y métodos de optimización (no lectura obligatoria completa). |
| 11 | Construcción de la integral definida, particiones y criterio de Darboux | Sloughter, cap. 4 (integrales). La secuencia visual de sumas inferiores y superiores se utiliza para construir la integral, no para definirla solo como área. |
| 12 | Sumas de Riemann y muestreo | Sloughter, cap. 4; MIT OCW 18.330, conferencias 3–4 (*Integrals as Sums and Derivatives as Differences*). |
| 13 | Punto medio, trapecio, Simpson y orden de error | Burden et al., cap. 4, secciones de integración numérica; Heath, cap. 8 §§8.3.1–8.3.6 para reglas Newton–Cotes, cuadratura gaussiana, reglas compuestas y adaptativas. |
| 14 | Teorema fundamental, sustitución, partes, EDO separables y Euler | Sloughter, cap. 4 (integrales) y capítulo de ecuaciones diferenciales; Burden et al., cap. 5 para problemas de valor inicial; Boyce et al., cap. 2 §§2.2–2.3 y §2.7; Heath, cap. 9 §§9.3.1–9.3.2 para Euler, exactitud y estabilidad. |
| 15 | Error, convergencia, estabilidad y precisión | Heath, cap. 1 §§1.2.1–1.2.7; Burden et al., cap. 1 §§1.2–1.3. La lectura diferencia error de truncamiento, redondeo, condicionamiento y estabilidad del algoritmo. |
| 16 | Métodos de raíces e interpolación | Burden et al., cap. 2 §§2.1–2.5 y cap. 3 §§3.1–3.5; Heath, cap. 5 y cap. 7; Trefethen, caps. 2, 3 y 5 para nodos Chebyshev, polinomios y fórmula baricéntrica. |
| 17 | Diferenciación numérica, Richardson y datos experimentales | Burden et al., cap. 4 §§4.1–4.2; Heath, cap. 8 §8.6.1 y §8.7. La lectura respalda la construcción de diferencias y la cancelación del término dominante del error. |
| 18 | Optimización numérica en una variable | Heath, cap. 6 §§6.1–6.4; Burden et al., capítulos de optimización del texto cuando se utilicen algoritmos de minimización. El foco de curso es comparar métodos, no reproducir derivaciones avanzadas. |
| 19 | Gauss–Legendre, Romberg, cuadratura adaptativa y Monte Carlo | Heath, cap. 8 §§8.3.1–8.3.6; Burden et al., cap. 4 (integración numérica); Trefethen, secciones de cuadratura de la edición extendida como profundización opcional. |
| 20 | Calibración de modelos, ajuste no lineal y EDO separables | Boyce et al., cap. 2 §§2.2–2.3 y §2.7; Heath, cap. 9 para problemas de valor inicial; Nocedal y Wright para la formulación de optimización no lineal, como lectura de profundización. |

## Mapa de lecturas por entrega y laboratorio

| Actividad | Unidad | Lectura dirigida |
|---|---|---|
| Entrega 1. Sucesiones, series y convergencia | 1 | Sloughter, cap. 1; MIT 18.330, conferencias 1–2; Heath, cap. 1 §§1.2–1.3. |
| Entrega 2. Raíces e interpolación | 1 | Burden et al., caps. 2–3; Heath, caps. 5 y 7; Trefethen, caps. 2–3 y 5. |
| Entrega 3. Aproximaciones, sucesiones y raíces | 1 | Sloughter, cap. 1; Burden et al., cap. 2; Heath, cap. 5; MIT 18.330, conferencias 1–2 y 9–10. |
| Entrega 4. Diferenciación numérica y optimización | 2 | Burden et al., cap. 4 §§4.1–4.2; Heath, caps. 6 y 8. |
| Entrega 5. Derivadas, aproximación y optimización | 2 | Sloughter, cap. 3; Burden et al., cap. 4 §§4.1–4.2; Heath, cap. 6 y cap. 8 §§8.6–8.7. |
| Entrega 6. Cuadratura, calibración y problemas de valor inicial | 3 | Burden et al., caps. 4–5; Heath, caps. 8–9; Boyce et al., cap. 2. |
| Entrega 7. Integración y modelos con condición inicial | 3 | Burden et al., caps. 4–5; Heath, cap. 8 §§8.3.1–8.3.6 y cap. 9 §§9.3.1–9.3.2; Boyce et al., cap. 2. |
| Laboratorio 1. Calibración y raíces | 1–2 | Burden et al., cap. 2; Heath, cap. 5; Boyce et al., cap. 2. |
| Laboratorio 2. Optimización unidimensional | 2 | Heath, cap. 6; Sloughter, cap. 3 para la relación con derivadas y extremos. |
| Laboratorio 3. Cuadratura y EDO | 3 | Burden et al., caps. 4–5; Heath, caps. 8–9; Boyce et al., cap. 2. |

## Referente curricular externo

**Massachusetts Institute of Technology. (2012).** *18.330: Introduction to Numerical Analysis, Spring 2012*. MIT OpenCourseWare. https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/. Se cita como referente curricular, no como libro. El temario organiza sucesiones y series, integrales como sumas, derivadas como diferencias, interpolación, ecuaciones no lineales y métodos numéricos para EDO; sus tareas combinan razonamiento y experimentos numéricos.

## Documentación técnica

Para reproducibilidad se consulta la documentación oficial de Python, Google Colab, Jupyter, NumPy, SciPy, Matplotlib, pandas e IPython/Jupyter Widgets. Estas fuentes documentan las interfaces de software y sus parámetros, no reemplazan la justificación matemática del algoritmo.

## Criterio editorial de citación

Cada notebook activo debe incluir al final: (1) referencia bibliográfica completa; (2) capítulo/sección concreta que respalda el tema; (3) aclaración de qué parte de la lectura se espera estudiar; y (4) documentación técnica separada cuando el código dependa de una biblioteca. Las lecturas especializadas (Trefethen, Nocedal y Wright) se marcan como profundización cuando su nivel excede lo necesario para el núcleo de un curso de ingeniería.
