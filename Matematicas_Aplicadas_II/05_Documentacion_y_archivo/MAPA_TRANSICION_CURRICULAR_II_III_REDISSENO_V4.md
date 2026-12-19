> **Nota de alcance del paquete recibido:** los PDFs de los sílabos antiguos citados como antecedentes en este mapa no están incluidos en el ZIP de cierre. El documento conserva una reconstrucción histórica registrada durante la revisión previa; antes de tomarla como evidencia institucional vigente, debe cotejarse con los sílabos oficiales actuales.

# Mapa curricular corregido: transición de Matemáticas Aplicadas II y III

**Fuente rectora de contenidos:** `Rediseno_Matematicas_Aplicadas_I_IV_propuesta_v4.md`  
**Fuentes de contraste histórico:** sílabos antiguos de Matemáticas Aplicadas II y III (PDF), repositorios editoriales actuales de II y III (cierre 2026-12-15).  
**Propósito:** dejar inequívoca la redistribución curricular y la secuencia de los notebooks activos. Este documento sustituye la propuesta previa de 4–4–5 / 13 cuadernos, que no corresponde al repositorio nuevo ni al rediseño v4.

## 1. Qué representan las fuentes

Los ZIP actuales de Matemáticas Aplicadas II y III ya contienen los **cuadernos nuevos**, preparados en el proceso de rediseño anterior. No son los cuadernos antiguos que haya que reconstruir desde cero. El trabajo pendiente es auditar esos materiales nuevos, corregir errores matemáticos, técnicos y editoriales, verificar que los contenidos del rediseño estén completos y ajustar la navegación, secuencia, carga y cronograma.

El sílabo PDF antiguo sirve para reconstruir la organización previa y comprender los traslados. No es la fuente que limita los contenidos nuevos. La distribución de contenidos se rige por la propuesta corregida v4.

## 2. Transición desde los sílabos antiguos

### Matemáticas Aplicadas II: sílabo antiguo

En la página 5 del sílabo antiguo de II aparecen estas unidades:

1. **U1. Técnicas de integración y ecuaciones diferenciales separables.** Incluía teorema fundamental del cálculo, técnicas de integración y EDO separables.
2. **U2. Vectores, matrices y funciones de varias variables.**
3. **U3. Operadores diferenciales en varias variables.**

### Matemáticas Aplicadas III: sílabo antiguo

En la página 5 del sílabo antiguo de III aparecen:

1. **U1. Integración en varias variables.**
2. **U2. Subespacios en espacios de dimensión finita.**
3. **U3. Mínimos cuadrados.**

### Decisiones explícitas del rediseño v4

- La antigua U1 de II (integración unidimensional, técnicas de integración, EDO separables y Euler escalar) deja de ocupar una unidad de II porque esos temas se desarrollan en Matemáticas Aplicadas I. Los aportes no redundantes de enriquecimiento unidimensional también se integran en I. No se deben reenseñar en II.
- La antigua U2 de II pasa a ser la **nueva U1 de II**, ampliada con vectores como datos, covarianza/correlación, transformaciones y sistemas lineales introductorios.
- La antigua U3 de II pasa a ser la **nueva U2 de II**, ampliada con Jacobiano, Hessiano, Newton multivariable, descenso de gradiente, optimización restringida y métodos numéricos relacionados.
- La antigua U1 de III (integración múltiple) se traslada a la **nueva U3 de II**. Por eso integración doble, triple y cambio de variable sí pertenecen ahora a II.
- La antigua U2 de III pasa a la **nueva U1 de III**, reordenada como sistemas lineales, subespacios y ortogonalidad.
- La antigua U3 de III pasa a la **nueva U2 de III**, ampliada como mínimos cuadrados, valores propios, diagonalización y SVD.
- La **nueva U3 de III** se crea con problemas inversos, regularización, optimización numérica y análisis de datos (incluido PCA/covarianza avanzada, mínimos cuadrados no lineales y validación).

## 3. Secuencia activa de Matemáticas Aplicadas II

El repositorio nuevo de II contiene **11 notebooks activos de contenido**, organizados en la navegación MyST como **3–4–4**. Esa distribución es real y está sustentada por `README.md`, `myst.yml` y los archivos del ZIP canónico. No corresponde sustituirla por la propuesta anterior de 13 cuadernos.

Para la secuencia visible y la numeración continua de curso, el orden editorial recomendado es:

### Unidad 1. Vectores, matrices y funciones de varias variables — 3 cuadernos

| Nuevo número visible | Notebook actual de origen | Contenido y tratamiento |
|---:|---|---|
| 1 | `MA_II-nb4.ipynb` | Vectores, operaciones, combinaciones lineales introductorias, matrices, productos, transformaciones, determinante e interpretación geométrica. Mantener el nivel introductorio; no adelantar teoría profunda de subespacios, bases o dimensión de Aplicadas III. |
| 2 | `MA_II-nb12_covarianza_condicionamiento_sistemas.ipynb` | Sistemas lineales, rango/consistencia a nivel introductorio, LU/PLU, condicionamiento, Jacobi/Gauss-Seidel y cadenas de Markov. **Pendiente importante:** el nombre anuncia covarianza, pero el contenido activo inspeccionado desarrolla sistemas y Markov; hay que incorporar realmente media, centrado, matriz de covarianza y correlación descriptiva, con datos y ejemplo reproducible. |
| 3 | `MA_II-nb5.ipynb` | Funciones de varias variables, dominio, geometría, continuidad, curvas parametrizadas y funciones vectoriales. Cierra la unidad y prepara los operadores diferenciales de U2. |

### Unidad 2. Operadores diferenciales y optimización de funciones de varias variables — 4 cuadernos

| Nuevo número visible | Notebook actual de origen | Contenido |
|---:|---|---|
| 4 | `MA_II-nb6.ipynb` | Derivadas parciales, diferenciabilidad, aproximación lineal, plano tangente, gradiente y derivadas direccionales. |
| 5 | `MA_II-nb7.ipynb` | Jacobiano, regla de la cadena, derivadas direccionales, derivadas de orden superior, Hessiano y Taylor. |
| 6 | `MA_II-nb8.ipynb` | Puntos críticos, clasificación con Hessiano, restricciones, multiplicadores de Lagrange, descenso del gradiente y lectura de optimizadores. |
| 7 | `MA_II-nb13_newton_multivariable_optimizacion.ipynb` | Newton para sistemas no lineales, búsqueda lineal, Newton para optimización, cuasi-Newton y restricciones/KKT/SLSQP. |

### Unidad 3. Integración en varias variables — 4 cuadernos

| Nuevo número visible | Notebook actual de origen | Contenido |
|---:|---|---|
| 8 | `MA_II-nb9_integrales_dobles_rectangulos.ipynb` | Integrales dobles sobre rectángulos, interpretación geométrica y sumas bidimensionales. |
| 9 | `MA_II-nb10_integrales_dobles_regiones_generales.ipynb` | Regiones generales, integrales iteradas, Fubini y cambio del orden de integración. |
| 10 | `MA_II-nb11_integrales_triples_y_mapeos_geometricos.ipynb` | Integrales triples, regiones espaciales, coordenadas cilíndricas/esféricas y cambio de variable con Jacobiano. |
| 11 | `MA_II-nb14_monte_carlo_integracion_multiple.ipynb` | Monte Carlo, cuasi-Monte Carlo, secuencias de baja discrepancia, integración adaptativa y criterios de elección. |

**Balance:** 3 + 4 + 4 = 11 cuadernos de contenido. La diferencia en número refleja la naturaleza y extensión de los bloques, no una obligación de repartir exactamente el mismo número por unidad. La carga real deberá comprobarse por páginas/celdas, conceptos nuevos, ejercicios y semanas; no basta con contar notebooks.

## 4. Progresión entre Aplicadas II y III: qué se introduce y qué se profundiza

| Tema | Aplicadas II | Aplicadas III |
|---|---|---|
| Vectores y matrices | Definiciones, operaciones, productos, transformaciones y modelación | Uso estructural y numérico en sistemas y espacios fundamentales |
| Combinación lineal | Concepto y cálculo con ejemplos pequeños | Independencia, generación, bases y dimensión con desarrollo formal |
| Sistemas lineales | Modelación, LU/PLU introductorio, residuo y condición | Rango, compatibilidad, cuatro subespacios, estabilidad, QR y métodos avanzados |
| Ortogonalidad | Producto punto y perpendicularidad geométrica básica | Complementos ortogonales, proyecciones, Gram–Schmidt, Householder y QR |
| Covarianza | Matriz de covarianza/correlación descriptiva y lectura de datos | PCA, relación espectral, direcciones principales, validación y Mahalanobis |
| Cálculo multivariable | Funciones, límites, derivadas parciales, Jacobiano, gradiente y optimización | Se reutiliza Jacobiano/Hessiano en ajuste no lineal, problemas inversos y métodos aplicados |
| Integración múltiple | Integrales dobles/triples, Fubini, cambios de variable, Monte Carlo/QMC | No se vuelve a impartir como bloque de unidad; se conserva su archivo histórico en III para trazabilidad |
| Mínimos cuadrados | No es el bloque estructural de II | Núcleo de la nueva U2 de III |
| Valores propios y SVD | Solo referencias intuitivas necesarias para aplicaciones (p. ej., Markov) | Desarrollo explícito en la nueva U2 de III |
| Problemas inversos y regularización | No son el núcleo de II | Nueva U3 de III: Tikhonov/Ridge, Gauss–Newton/LM, validación, PCA y análisis de datos |

## 5. Nota sobre covarianza: no confundir niveles

El rediseño v4 incluye covarianza/correlación descriptiva en la U1 de II, como aplicación de vectores y datos: centrado, cálculo e interpretación de la matriz de covarianza, escalas y correlación sin inferir causalidad.

La nueva U3 de III retoma la matriz de covarianza desde una perspectiva más avanzada: valores propios y direcciones principales, PCA por diagonalización/SVD, varianza explicada, estandarización, Mahalanobis y validación. Es una progresión, no una repetición del mismo desarrollo.

## 6. Reglas para la auditoría que sigue

1. Auditar los 11 notebooks activos nuevos de II; no reconstruirlos desde los materiales antiguos.
2. Conservar como antecedentes los informes ya realizados para los archivos actuales `MA_II-nb4.ipynb` y `MA_II-nb5.ipynb`, pero reubicar sus hallazgos en la numeración visible nueva (Cuadernos 1 y 3, respectivamente, según la secuencia propuesta).
3. Auditar `MA_II-nb12_covarianza_condicionamiento_sistemas.ipynb` con prioridad, porque hay un vacío comprobable: falta el desarrollo explícito de covarianza/correlación que el rediseño exige.
4. No retirar contenido del repositorio nuevo por no aparecer en el sílabo antiguo; el mapa rector es la propuesta v4.
5. No reintroducir en II TFC, cuadratura unidimensional básica, EDO separables ni Euler escalar; son contenidos de I.
6. Mantener la integración múltiple en II-U3 aunque antes apareciera en III-U1.
7. No volver a ubicar la integración múltiple en la nueva U3 de III. Esa unidad corresponde a problemas inversos, regularización, optimización numérica y análisis de datos.
8. Comparar cada notebook con su fuente y con el examen modelo; comprobar corrección matemática, nivel pedagógico, ejemplos, ejercicios, código, visualizaciones, bibliografía y carga de trabajo.
9. La renumeración física de archivos y actualización de enlaces se hace después de cerrar la auditoría y confirmar el orden; durante la auditoría se conserva el nombre de origen en la matriz de trazabilidad.
