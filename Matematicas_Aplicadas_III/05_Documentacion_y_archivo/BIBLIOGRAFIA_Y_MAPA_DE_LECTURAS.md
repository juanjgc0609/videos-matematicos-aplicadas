# Nota de actualización de secuencia (rediseño v4)

Esta bibliografía se conserva como mapa de fuentes y lecturas de los materiales nuevos. La secuencia activa quedó renumerada como Cuadernos 1–11. El antiguo cuaderno Nb14 de cálculo vectorial se conserva como material complementario; las Jornadas están en el paquete docente restringido y no forman parte de la navegación estudiantil.

Las referencias corregidas y ampliadas se encuentran junto al contenido de cada notebook. En particular, la convención de regularización de Tikhonov del Cuaderno 9 y la Jornada 3 es $\|Ax-b\|_2^2+\lambda^2\|x\|_2^2$.

---

# Bibliografía matemática y mapa de lecturas — Matemáticas Aplicadas III

Las referencias de cada notebook se asignan a la edición indicada. Las lecturas orientadas identifican el capítulo y, cuando la tabla de contenido permite precisarlo, las secciones pertinentes. La documentación de NumPy/SciPy complementa la implementación, pero no sustituye los textos matemáticos.

## Obras principales

**Lax, Peter D., & Maria Shea Terrell (2017).** *Multivariable Calculus with Applications*. Springer, Undergraduate Texts in Mathematics. Print ISBN 978-3-319-74072-0; eBook ISBN 978-3-319-74073-7. DOI https://doi.org/10.1007/978-3-319-74073-7. Capítulo 7, “Integration”, pp. 205–278: integración múltiple y cambios de variable; capítulo 8, “Line and Surface Integrals”, pp. 279–332; capítulo 9, “Divergence and Stokes’ Theorems and Conservation Laws”, pp. 333–385.

**Boyd, Stephen, & Lieven Vandenberghe (2018).** *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. ISBN 978-1-316-51896-0; DOI https://doi.org/10.1017/9781108583664. Capítulos 1–5: vectores, funciones lineales, normas, clustering e independencia; capítulos 6–11: matrices, sistemas, multiplicación e inversas; capítulos 12–19: mínimos cuadrados, ajuste de datos y mínimos cuadrados no lineales.

**Deisenroth, Marc Peter, A. Aldo Faisal, & Cheng Soon Ong (2020).** *Mathematics for Machine Learning*. Cambridge University Press. ISBN 978-1-108-47004-9. Capítulo 2: álgebra lineal, sistemas, espacios vectoriales, independencia, bases, rango y transformaciones; capítulo 3, §§3.1–3.8: normas, productos internos, ortogonalidad, bases ortonormales y proyecciones.

**Hansen, Per Christian (2010).** *Discrete Inverse Problems: Insight and Algorithms*. Society for Industrial and Applied Mathematics. ISBN 978-0-89871-696-2; DOI https://doi.org/10.1137/1.9780898718836. Capítulos 1–3: motivación y discretización de problemas inversos; capítulo 4: métodos de regularización; capítulo 5: elección del parámetro; capítulo 6: regularización iterativa; capítulo 7: aplicaciones.

**Marsden, Jerrold E., & Anthony J. Tromba (2012).** *Vector Calculus* (6th ed.). W. H. Freeman. Capítulo 4: funciones vectoriales y campos; capítulo 7: integrales sobre caminos y superficies; capítulo 8: teoremas integrales del cálculo vectorial.

**Nocedal, Jorge, & Stephen J. Wright (2006).** *Numerical Optimization* (2nd ed.). Springer. ISBN 978-0-387-30303-1; DOI https://doi.org/10.1007/978-0-387-40065-5. Capítulo 8: cálculo de derivadas; capítulo 10, §§10.1–10.3: mínimos cuadrados no lineales, Gauss–Newton y Levenberg–Marquardt.

**Salgado, Abner J., & Steven M. Wise (2022).** *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. ISBN 978-1-108-83770-5; DOI https://doi.org/10.1017/9781108942607. Capítulo 1: operadores y matrices; capítulo 2: SVD y aproximación de bajo rango; capítulo 3: sistemas lineales y LU; capítulo 4: normas y condicionamiento; capítulo 5: mínimos cuadrados, QR, Gram–Schmidt y pseudoinversa; capítulo 6: métodos iterativos; capítulo 7: descenso del gradiente y métodos de Krylov; capítulo 8: Gershgorin, iteración de potencias y QR para valores propios.

**Trefethen, Lloyd N., & David Bau III (2022).** *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. Society for Industrial and Applied Mathematics. ISBN 978-1-61197-715-8; eISBN 978-1-61197-716-5; DOI https://doi.org/10.1137/1.9781611977165. Capítulos 2, 4–5: ortogonalidad y SVD; capítulos 6–11: proyectores, QR, Gram–Schmidt, Householder y mínimos cuadrados; capítulos 12 y 18–19: condicionamiento y estabilidad; capítulos 20–23: eliminación gaussiana, pivoteo y Cholesky; capítulos 24–31: algoritmos de valores propios y SVD.

**Jolliffe, Ian T., & Jorge Cadima (2016).** “Principal component analysis: A review and recent developments.” *Philosophical Transactions of the Royal Society A*, 374(2065), 20150202. DOI https://doi.org/10.1098/rsta.2015.0202. Revisión para fundamentos, interpretación y desarrollos de PCA.

## Asignación por notebook

### `03_Experimentos_de_aprendizaje/Notebooks/Nb3_independencia_lineal_y_subespacios_fundamentales.ipynb` — Nb3_independencia_lineal_y_subespacios_fundamentales.ipynb

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. ISBN 978-1-316-51896-0. Capítulo 5, “Linear Independence”; capítulos 6 y 8, matrices y sistemas lineales.

Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. ISBN 978-1-108-83770-5. Capítulo 3, “Systems of Linear Equations”; capítulo 4, “Norms and Matrix Conditioning”. DOI: https://doi.org/10.1017/9781108942607.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb4_vectores_y_conjuntos_ortogonales.ipynb` — Nb4_vectores_y_conjuntos_ortogonales.ipynb

Deisenroth, M. P., Faisal, A. A., & Ong, C. S. (2020). *Mathematics for Machine Learning*. Cambridge University Press. ISBN 978-1-108-47004-9. Capítulo 3, §§3.4–3.8: ángulos, ortogonalidad, bases ortonormales y proyecciones.

Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. Society for Industrial and Applied Mathematics. ISBN 978-1-61197-715-8. Capítulos 2, 6–8 y 10: ortogonalidad, proyectores, QR, Gram–Schmidt y reflectores de Householder.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb5_sistemas_lineales_y_matrices.ipynb` — Nb5_sistemas_lineales_y_matrices.ipynb

Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. ISBN 978-1-108-83770-5. Capítulos 3 y 4: eliminación con pivoteo, factorización LU, normas, perturbaciones y condicionamiento. DOI: https://doi.org/10.1017/9781108942607.

Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. SIAM. ISBN 978-1-61197-715-8. Capítulos 12, 18–23: condicionamiento, estabilidad, sistemas lineales, pivoteo y Cholesky.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb6_minimos_cuadrados_y_proyecciones.ipynb` — Nb6_minimos_cuadrados_y_proyecciones.ipynb

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. ISBN 978-1-316-51896-0. Capítulo 12, §§12.1–12.4: problema, solución y algoritmos de mínimos cuadrados.

Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. ISBN 978-1-108-83770-5. Capítulo 5, §§5.1–5.7: proyecciones, ecuaciones normales, QR, Gram–Schmidt modificado y pseudoinversa. DOI: https://doi.org/10.1017/9781108942607.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb7_ajuste_de_datos_minimos_cuadrados.ipynb` — Nb7_ajuste_de_datos_minimos_cuadrados.ipynb

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. ISBN 978-1-316-51896-0. Capítulo 13, “Least Squares Data Fitting”: modelos lineales en parámetros, matrices de diseño, regresión y validación.

Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. SIAM. ISBN 978-1-61197-715-8. Capítulos 11, 18 y 19: mínimos cuadrados, condicionamiento y estabilidad de algoritmos.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb8_valores_y_vectores_propios_y_diagonalizacion.ipynb` — Nb8_valores_y_vectores_propios_y_diagonalizacion.ipynb

Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. ISBN 978-1-108-83770-5. Capítulo 8, §§8.1–8.7: discos de Gershgorin, cociente de Rayleigh, iteración de potencias, reducción de Hessenberg y algoritmo QR. DOI: https://doi.org/10.1017/9781108942607.

Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. SIAM. ISBN 978-1-61197-715-8. Capítulos 24–30: problemas y algoritmos de valores propios.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb9_diagonalizacion_ortogonal_y_svd.ipynb` — Nb9_diagonalizacion_ortogonal_y_svd.ipynb

Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. ISBN 978-1-108-83770-5. Capítulo 2, §§2.1–2.4: existencia, propiedades y aproximaciones de bajo rango mediante SVD.

Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. SIAM. ISBN 978-1-61197-715-8. Capítulos 4–5 y 31: SVD, aproximación de bajo rango y cómputo de la SVD.

Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. *Philosophical Transactions of the Royal Society A, 374*(2065), 20150202. https://doi.org/10.1098/rsta.2015.0202.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb10_regularizacion_problemas_inversos.ipynb` — Nb10_regularizacion_problemas_inversos.ipynb

Hansen, P. C. (2010). *Discrete Inverse Problems: Insight and Algorithms*. Society for Industrial and Applied Mathematics. ISBN 978-0-89871-696-2. Capítulos 1–3: motivación, ecuaciones integrales y discretización de problemas inversos; capítulo 4: métodos de regularización; capítulo 5: elección del parámetro; capítulo 6: regularización iterativa. DOI de capítulos 4 y 5: https://doi.org/10.1137/1.9780898718836.ch4 y https://doi.org/10.1137/1.9780898718836.ch5.

Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. ISBN 978-1-108-83770-5. Capítulos 2, 4 y 5: SVD, condicionamiento y mínimos cuadrados.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb11_minimos_cuadrados_no_lineales_GN_LM.ipynb` — Nb11_minimos_cuadrados_no_lineales_GN_LM.ipynb

Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2nd ed.). Springer. ISBN 978-0-387-30303-1; DOI https://doi.org/10.1007/978-0-387-40065-5. Capítulo 10, §§10.1–10.3: problemas de mínimos cuadrados no lineales, métodos de Gauss–Newton y Levenberg–Marquardt.

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. ISBN 978-1-316-51896-0. Capítulo 18: mínimos cuadrados no lineales.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb12_PCA_covarianza_validacion_datos.ipynb` — Nb12_PCA_covarianza_validacion_datos.ipynb

Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. *Philosophical Transactions of the Royal Society A, 374*(2065), 20150202. https://doi.org/10.1098/rsta.2015.0202.

Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. SIAM. ISBN 978-1-61197-715-8. Capítulos 4–5: SVD y aproximación de bajo rango.

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. ISBN 978-1-316-51896-0. Capítulo 4: clustering y exploración de datos.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb13_metodos_numericos_valores_propios_Gershgorin.ipynb` — Nb13_metodos_numericos_valores_propios_Gershgorin.ipynb

Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. ISBN 978-1-108-83770-5. Capítulo 8, §§8.1–8.7: discos de Gershgorin, estabilidad, cociente de Rayleigh, iteración de potencias, forma de Hessenberg y QR. DOI: https://doi.org/10.1017/9781108942607.

Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. SIAM. ISBN 978-1-61197-715-8. Capítulos 24–30: algoritmos para problemas de valores propios.

### `03_Experimentos_de_aprendizaje/Notebooks/Nb14_calculo_vectorial_integrales_linea_superficie.ipynb` — Nb14_calculo_vectorial_integrales_linea_superficie.ipynb

Marsden, J. E., & Tromba, A. J. (2012). *Vector Calculus* (6th ed.). W. H. Freeman. Capítulo 4, “Vector-Valued Functions”: campos vectoriales, divergencia y rotacional; capítulo 7, “Integrals Over Paths and Surfaces”: integrales de línea, parametrización e integrales de superficie; capítulo 8, “The Integral Theorems of Vector Calculus”: teoremas de Green, Stokes y divergencia.

La correspondencia de capítulos se contrastó con el índice de la sexta edición. https://www.americanriver.com/mathematics/marsden_vector_calculus.html.

Lax, P. D., & Terrell, M. S. (2017). *Multivariable Calculus with Applications*. Springer. eBook ISBN 978-3-319-74073-7; DOI https://doi.org/10.1007/978-3-319-74073-7. Capítulo 8, “Line and Surface Integrals”, pp. 279–332; capítulo 9, “Divergence and Stokes’ Theorems and Conservation Laws”, pp. 333–385.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_01_sistemas_rango_condicionamiento.ipynb`

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. Capítulos 5, 8 y 11.
Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. Capítulos 3–4.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_02_subespacios_bases.ipynb`

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. Capítulo 5.
Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. Capítulos 1–2.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_03_ortogonalidad_QR.ipynb`

Deisenroth, M. P., Faisal, A. A., & Ong, C. S. (2020). *Mathematics for Machine Learning*. Cambridge University Press. Capítulo 3, §§3.4–3.8.
Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. SIAM. Capítulos 6–11.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_04_minimos_cuadrados.ipynb`

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. Capítulo 12.
Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. Capítulo 5.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_05_ajuste_validacion.ipynb`

Boyd, S., & Vandenberghe, L. (2018). *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares*. Cambridge University Press. Capítulo 13.
Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. Capítulo 5.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_06_espectro_svd.ipynb`

Salgado, A. J., & Wise, S. M. (2022). *Classical Numerical Analysis: A Comprehensive Course*. Cambridge University Press. Capítulos 2 y 8.
Trefethen, L. N., & Bau, D. (2022). *Numerical Linear Algebra: Twenty-Fifth Anniversary Edition*. SIAM. Capítulos 4–5 y 24–31.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_07_regularizacion.ipynb`

Hansen, P. C. (2010). *Discrete Inverse Problems: Insight and Algorithms*. SIAM. Capítulos 3–6, especialmente 4 y 5. DOI: https://doi.org/10.1137/1.9780898718836.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_08_gauss_newton_LM.ipynb`

Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2nd ed.). Springer. Capítulo 10, especialmente §§10.1–10.3. DOI: https://doi.org/10.1007/978-0-387-40065-5.

### `04_Evaluacion_de_resultados/Entregas/MA_III-Entrega_09_PCA_vector_calculus.ipynb`

Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. *Philosophical Transactions of the Royal Society A, 374*(2065), 20150202. https://doi.org/10.1098/rsta.2015.0202.
Marsden, J. E., & Tromba, A. J. (2012). *Vector Calculus* (6th ed.). W. H. Freeman. Capítulos 7–8.

## Referentes curriculares y de implementación

El rediseño mantiene como referentes los cursos MIT 18.330, Stanford Math 51 y el itinerario de álgebra lineal/cálculo multivariable de Harvard Mathematics 22A–22B. Se citan como referentes de organización curricular, no como libros ni como sustitutos de las referencias bibliográficas anteriores.

Para ejecutar los cuadernos se utilizan NumPy, SciPy, Matplotlib, SymPy e ipywidgets. Sus manuales oficiales documentan las interfaces de software; las hipótesis y resultados matemáticos se fundamentan en las obras listadas arriba.
