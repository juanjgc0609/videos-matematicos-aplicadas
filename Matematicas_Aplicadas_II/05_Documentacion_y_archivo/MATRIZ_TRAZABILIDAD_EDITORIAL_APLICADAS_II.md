> **Nota de alcance del cierre final:** el PDF antiguo citado como antecedente no está incluido en el ZIP recibido. Las observaciones de transición curricular son una trazabilidad histórica; la distribución de entregas que prevalece en esta versión está en `README.md` y el cronograma final: siete Entregas, 30 % global y peso relativo igual. Confirmar con la versión institucional vigente.

# Matriz de trazabilidad curricular y editorial — Matemáticas Aplicadas II

**Versión de trabajo:** rediseño v4 aplicado al repositorio nuevo. **Secuencia:** 11 cuadernos activos, distribuidos 3–4–4. El sílabo PDF antiguo se utiliza exclusivamente para reconstruir la transición histórica; el contenido vigente se rige por la propuesta de rediseño v4.

## 1. Transición entre cursos

| Contenido del currículo anterior | Nueva ubicación | Tratamiento |
|---|---|---|
| II antigua U1: integración unidimensional, técnicas de cuadratura y EDO escalares separables/Euler | Matemáticas Aplicadas I | Se trasladó a I. No se repite como bloque de II. |
| II antigua U2: vectores, matrices y funciones multivariables | II nueva U1 | Se conserva y se actualiza con datos, covarianza descriptiva, sistemas lineales introductorios y Markov, según v4. |
| II antigua U3: operadores diferenciales multivariables | II nueva U2 | Se conserva y amplía con Jacobiano, Hessiano, Newton multivariable y optimización. |
| III antigua U1: integración múltiple | II nueva U3 | Se traslada íntegramente a II, se conserva el núcleo y se amplía con integración adaptativa y Monte Carlo/cuasi-Monte Carlo. |
| III antigua U2: subespacios y ortogonalidad | III nueva U1 | Permanece en III y se profundiza: bases, dimensión, espacios fundamentales, ortogonalidad y QR/Gram–Schmidt. |
| III antigua U3: mínimos cuadrados | III nueva U2 | Se conserva y amplía con valores propios, diagonalización y SVD. |
| Contenidos nuevos del rediseño de III | III nueva U3 | Se incorporan problemas inversos, regularización, optimización numérica, Gauss–Newton/Levenberg–Marquardt y análisis de datos/PCA. |

## 2. Secuencia activa de los cuadernos de Aplicadas II

| N.º visible | Unidad | Fuente del repositorio nuevo | Contenido conservado/ampliado | Límite frente a Aplicadas III |
|---:|---|---|---|---|
| 1 | U1 | `MA_II-nb4.ipynb` | Vectores, componentes, suma, producto punto, normas L1/L2/L∞, similitud coseno, combinaciones lineales operativas, matrices, productos, transformaciones, determinante e invertibilidad. | No desarrolla formalmente subespacios, bases, dimensión ni cuatro espacios fundamentales. |
| 2 | U1 | `MA_II-nb12_covarianza_condicionamiento_sistemas.ipynb` | Matriz de datos, centrado, covarianza y correlación descriptivas; sistemas, rango/consistencia a nivel aplicado, LU, condicionamiento, Jacobi/Gauss–Seidel y cadenas de Markov. | No desarrolla teoría de espacios fundamentales ni mínimos cuadrados. PCA y análisis espectral se profundizan en III. |
| 3 | U1 | `MA_II-nb5.ipynb` | Funciones escalares/vectoriales, dominios, superficies, curvas de nivel, límites, continuidad y trayectorias. | Introduce geometría de funciones; no adelanta derivación completa. |
| 4 | U2 | `MA_II-nb6.ipynb` | Derivadas parciales, diferenciabilidad, aproximación lineal, plano tangente, gradiente, derivadas direccionales y verificación con diferencias centradas. | Se limita a cálculo diferencial multivariable aplicado. |
| 5 | U2 | `MA_II-nb7.ipynb` | Jacobiano, regla de la cadena, propagación lineal de incertidumbre, derivadas de orden superior, Hessiano, Taylor multivariable e introducción a retropropagación. | No desarrolla álgebra lineal avanzada como tema independiente. |
| 6 | U2 | `MA_II-nb8.ipynb` | Puntos críticos, clasificación, Hessiano, restricciones, Lagrange, descenso del gradiente y extensión de momentum/Nesterov. | Optimización multivariable introductoria/aplicada; los problemas inversos quedan en III. |
| 7 | U2 | `MA_II-nb13_newton_multivariable_optimizacion.ipynb` | Newton para sistemas no lineales, Newton de optimización, búsqueda lineal, BFGS y restricciones/KKT en el nivel previsto por el cuaderno. | No duplica la unidad nueva de problemas inversos de III. |
| 8 | U3 | `MA_II-nb9_integrales_dobles_rectangulos.ipynb` | Integrales dobles en rectángulos, sumas de Riemann bidimensionales, Cavalieri e integración iterada. | Integración múltiple trasladada de la antigua III a II. |
| 9 | U3 | `MA_II-nb10_integrales_dobles_regiones_generales.ipynb` | Regiones generales, Fubini, cambio de orden e integración numérica. | No repite cuadratura unidimensional de I. |
| 10 | U3 | `MA_II-nb11_integrales_triples_y_mapeos_geometricos.ipynb` | Integrales triples, regiones espaciales, coordenadas cilíndricas/esféricas y cambios de variable con Jacobiano. | Núcleo trasladado desde antigua III U1. |
| 11 | U3 | `MA_II-nb14_monte_carlo_integracion_multiple.ipynb` | Integral como esperanza, densidades conjuntas/marginales, transformación de dominios, Monte Carlo, cuasi-Monte Carlo y criterio de elección frente a cuadratura adaptativa. | La aplicación es integración múltiple; problemas inversos y PCA se conservan en III. |

## 3. Material de evaluación y proyecto

- **Siete Entregas integradoras calificables** activas, consolidadas a partir de once actividades fuente. Para esta versión operativa, conforman conjuntamente el 30 % del curso y tienen igual peso relativo. Las tres Jornadas suman 60 % (20 % cada una) y el proyecto 10 %. La versión vigente del sílabo y el gradebook deben confirmar formalmente esta organización; el PDF original no se incluyó en el ZIP de este cierre.
- **Tres Jornadas**: instrumentos presenciales reservados al docente. No aparecen en el repositorio estudiantil ni en el índice MyST público. El ZIP docente contiene los instrumentos actuales e históricos disponibles. No se hallaron claves separadas en el paquete fuente.
- **Proyecto aplicado**: se conserva como componente del curso y se desarrolla de forma incremental a lo largo del semestre.


## 3.1 Secuencia activa de las Entregas

La numeración sigue el orden de trabajo del semestre. Las fuentes originales se conservan identificadas sin imponer su numeración histórica a los archivos activos.

| Entrega activa | Tema | Fuentes originales | Cuaderno relacionado |
|---:|---|---:|---:|
| 1 | Vectores, matrices y transformaciones | 1 + 2 | 1 |
| 2 | Sistemas iterativos y cadenas de Markov | 4 | 2 |
| 3 | Funciones de varias variables y geometría de nivel | 3 | 3 |
| 4 | Derivadas parciales y operadores diferenciales | 5 + 6 | 4–5 |
| 5 | Optimización multivariable y Newton | 7 + 8 | 6–7 |
| 6 | Integrales dobles y cambio de variables | 9 + 10 | 8–9 |
| 7 | Integrales triples y Monte Carlo/cuasi-Monte Carlo | 11 | 10–11 |

## 4. Principios de conservación y edición

1. Los notebooks fuente del rediseño se consideran materiales nuevos ya desarrollados; no se reconstruyen desde los cuadernos históricos antiguos.
2. Las correcciones se limitan a errores matemáticos/computacionales/editoriales, lagunas detectadas frente a v4, recursos rotos, secuencia y carga pedagógica.
3. Los materiales históricos se conservan en `_archivo/`; la secuencia activa utiliza una numeración continua 1–11.
4. Las referencias a subespacios, Gram–Schmidt, QR/SVD, mínimos cuadrados y problemas inversos se ubican en Aplicadas III según v4, no se desarrollan anticipadamente en II.
5. EDO separables y Euler escalar pertenecen a Aplicadas I; no se reintroducen en II.

## 5. Estado de validación

Los 11 cuadernos de contenido, las siete Entregas y el notebook del proyecto se ejecutaron individualmente en kernels locales limpios después de la renumeración. Esto valida ejecución de celdas, no el renderizado visual en Google Colab ni una compilación de producción MyST/Binder, que deben verificarse en el entorno institucional.
