# Bibliografía y mapa de lecturas — Matemáticas Aplicadas IV

Este documento reúne las referencias utilizadas en los cuadernos, las entregas, las Jornadas y el proyecto final. La columna de lectura dirigida indica los capítulos o secciones asociados a los temas realmente trabajados. Los referentes universitarios se distinguen de los libros de texto: MIT, Oxford y otros cursos sirven como calibración curricular, mientras que las obras siguientes respaldan la exposición matemática.

## Obras principales

### Ecuaciones diferenciales, sistemas y estabilidad

**Boyce, W. E., DiPrima, R. C., & Meade, D. B. (2017). _Elementary Differential Equations and Boundary Value Problems_ (11th ed.). Wiley.**

- Capítulo 1, §1.1: modelos básicos y campos de direcciones.
- Capítulo 2, §§2.1–2.9: ecuaciones de primer orden, factor integrante, separación de variables, Euler, existencia y unicidad.
- Capítulo 3, §§3.1–3.8: ecuaciones lineales de segundo orden y vibraciones mecánicas y eléctricas.
- Capítulo 7, §§7.1–7.9: sistemas lineales de primer orden, matrices, valores propios, soluciones homogéneas y sistemas no homogéneos.
- Capítulo 8, §§8.1–8.6: Euler, mejoras de Euler, Runge–Kutta, métodos multipaso, sistemas, error y estabilidad.
- Capítulo 9, §§9.1–9.8: plano de fase, estabilidad autónoma, linealización local, competencia, depredador–presa, Lyapunov, ciclos y caos.

**Strang, G. (2014). _Differential Equations and Linear Algebra_. Wellesley-Cambridge Press. ISBN 978-0-9802327-9-0.** Lectura dirigida: capítulo 2, §2.5, redes eléctricas y sistemas mecánicos; capítulo 6, valores propios, diagonalización, sistemas lineales y exponencial matricial. Esta obra conecta explícitamente el álgebra lineal con las ecuaciones diferenciales.

**Strogatz, S. H. (2024). _Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering_ (3rd ed.). CRC Press. ISBN 978-0-367-02650-9.** Lectura dirigida: capítulo 2, flujos unidimensionales y estabilidad; capítulo 3, bifurcaciones; capítulo 5, sistemas lineales; capítulo 6, plano de fase, linealización, sistemas conservativos y péndulo; capítulo 8, bifurcaciones en sistemas bidimensionales.

### Métodos numéricos para EDO y rigidez

**Hairer, E., Wanner, G., & Nørsett, S. P. (1993). _Solving Ordinary Differential Equations I: Nonstiff Problems_ (2nd ed.). Springer.** https://doi.org/10.1007/978-3-540-78862-1. Lectura dirigida: capítulo II, Runge–Kutta y extrapolación; capítulo III, métodos multipaso y métodos lineales generales.

**Hairer, E., & Wanner, G. (1996). _Solving Ordinary Differential Equations II: Stiff and Differential-Algebraic Problems_ (2nd ed.). Springer.** https://doi.org/10.1007/978-3-642-05221-7. Lectura dirigida: capítulo IV, métodos de un paso para problemas rígidos, análisis de estabilidad de métodos RK explícitos e implícitos; capítulo V, métodos multipaso para problemas rígidos.

**Heath, M. T. (2018). _Scientific Computing: An Introductory Survey_ (Revised 2nd ed.). Society for Industrial and Applied Mathematics. ISBN 978-1-61197-557-4.** Lectura dirigida: capítulo 9, métodos numéricos para problemas de valor inicial, control del error, estabilidad y rigidez.

### Integración geométrica y sistemas hamiltonianos

**Hairer, E., Wanner, G., & Lubich, C. (2006). _Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations_ (2nd ed.). Springer.** https://doi.org/10.1007/3-540-30666-8. Lectura dirigida: capítulo 5, conservación de primeras integrales; capítulo 7, integración simpléctica de sistemas hamiltonianos; capítulo 10, análisis de error hacia atrás y preservación de estructura; capítulo 13, perturbaciones disipativas de sistemas hamiltonianos.

### Calibración, identificación y modelación basada en datos

**Nocedal, J., & Wright, S. J. (2006). _Numerical Optimization_ (2nd ed.). Springer.** https://doi.org/10.1007/978-0-387-40065-5. Lectura dirigida: capítulo 10, mínimos cuadrados no lineales, Gauss–Newton y Levenberg–Marquardt.

**Brunton, S. L., & Kutz, J. N. (2022). _Data-Driven Science and Engineering: Machine Learning, Dynamical Systems, and Control_ (2nd ed.). Cambridge University Press.** https://doi.org/10.1017/9781009089517. ISBN 978-1-009-09848-9. Lectura dirigida: capítulo 4, regresión y selección de modelos; capítulo 7, sistemas dinámicos basados en datos.

**Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016).** Discovering governing equations from data by sparse identification of nonlinear dynamical systems. _Proceedings of the National Academy of Sciences, 113_(15), 3932–3937. https://doi.org/10.1073/pnas.1517384113. Referencia primaria para SINDy.

## Correspondencia por cuaderno

| Cuaderno | Lectura principal | Complemento |
|---|---|---|
| 1. Soluciones de EDO separables | Boyce, cap. 2, §2.2 | Boyce, §2.8 |
| 2. Problemas de valor inicial | Boyce, cap. 2, §§2.1–2.8 | Süli y Mayers, cap. 12 (análisis numérico de IVP) |
| 3. Campos de direcciones | Boyce, cap. 1, §1.1 | Strogatz, cap. 2 |
| 4. Factor integrante | Boyce, cap. 2, §2.1 | — |
| 5. Heun y Runge–Kutta | Boyce, cap. 8, §§8.1–8.6 | Hairer et al., vol. I, cap. II |
| 6. Depredador–presa | Boyce, cap. 9, §9.5 | Strogatz, cap. 6 |
| 7. Sistemas lineales y valores propios | Boyce, cap. 7, §§7.2–7.8 | Strang, cap. 6 |
| 8. Euler para sistemas | Boyce, cap. 8, §§8.1, 8.5–8.6 | Hairer et al., vol. I, cap. II |
| 9. Retratos de fase | Boyce, cap. 9, §9.1 | Strogatz, caps. 5–6 |
| 10. Sistemas masa–resorte | Boyce, cap. 3, §§3.7–3.8 | Strang, cap. 2, §2.5 |
| 11. Sistemas no lineales | Boyce, cap. 9, §§9.2–9.3 | Strogatz, cap. 6 |
| 12. Linealización | Boyce, cap. 9, §9.3 | Strogatz, cap. 6, §6.3 |
| 13. Modelos poblacionales | Boyce, cap. 9, §§9.4–9.5 | Strogatz, cap. 6 |
| 14. Rigidez y métodos implícitos | Boyce, cap. 8, §8.6 | Hairer y Wanner, vol. II, caps. IV–V; Heath, cap. 9 |
| 15. Hamiltonianos, Lyapunov y SINDy | Boyce, cap. 9, §9.6 | Hairer–Wanner–Lubich, caps. 5, 7, 10, 13; Brunton–Kutz, cap. 7; Brunton et al. (2016) |
| 16. Calibración de modelos dinámicos | Brunton–Kutz, caps. 4 y 7 | Nocedal–Wright, cap. 10 |

## Correspondencia por entregas

| Entrega | Lectura dirigida |
|---|---|
| 1. EDO lineales de primer orden | Boyce, cap. 2, §§2.1, 2.3–2.4 |
| 2. Heun y RK4 | Boyce, cap. 8, §§8.1–8.4; Hairer et al., vol. I, cap. II |
| 3. Calibración de parámetros | Brunton–Kutz, cap. 4; Nocedal–Wright, cap. 10 |
| 4. Sistemas lineales y matrices | Boyce, cap. 7; Strang, cap. 6 |
| 5. Retratos de fase y estabilidad | Boyce, cap. 9, §§9.1–9.3; Strogatz, caps. 5–6 |
| 6. Euler para sistemas y RK | Boyce, cap. 8, §§8.1, 8.5–8.6 |
| 7. Sistemas no lineales | Boyce, cap. 9, §§9.2–9.3; Strogatz, cap. 6 |
| 8. Hamiltonianos y disipativos | Hairer–Wanner–Lubich, caps. 5, 7, 10 y 13 |
| 9. Lyapunov y bifurcaciones | Boyce, cap. 9, §9.6; Strogatz, caps. 3 y 6 |
| 10. Rigidez y métodos implícitos | Hairer–Wanner, vol. II, caps. IV–V; Boyce, cap. 8, §8.6 |

## Documentación técnica

La documentación de software complementa, pero no reemplaza, los textos matemáticos:

- NumPy Developers. (s. f.). _NumPy User Guide_. https://numpy.org/doc/stable/user/
- SciPy Developers. (s. f.). _SciPy User Guide_. https://docs.scipy.org/doc/scipy/tutorial/
- SciPy Developers. (s. f.). `scipy.integrate.solve_ivp`. https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html
- Matplotlib Development Team. (s. f.). _Matplotlib User Guide_. https://matplotlib.org/stable/users/index.html
- IPython Development Team. (s. f.). _ipywidgets Documentation_. https://ipywidgets.readthedocs.io/

## Referentes curriculares

- MIT, 18.330, _Introduction to Numerical Analysis_: referencia de integración entre teoría de métodos numéricos y experimentación computacional.
- Oxford, A7, _Numerical Analysis_: referencia para análisis de estabilidad, error y métodos numéricos para EDO.
- Los referentes curriculares sirven para calibrar el alcance y la secuencia; las afirmaciones matemáticas de cada cuaderno se apoyan en los libros y artículos citados arriba.
