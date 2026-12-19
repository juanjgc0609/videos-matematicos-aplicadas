> **Nota de alcance del cierre final (17 de diciembre de 2026):** este informe resume hallazgos de la revisión editorial anterior. El PDF de sílabo que menciona no está incluido en el ZIP recibido; sus referencias al esquema de evaluación histórico no reemplazan el esquema operativo actualizado en `README.md`, `DISTRIBUCION_PROPUESTA_16_SEMANAS.md` y `04_Evaluacion_de_resultados/Entregas/README.md`, donde siete Entregas calificables conforman el 30 % con igual peso relativo. La coordinación debe cotejarlo con el sílabo vigente y el gradebook.

# Auditoría integral de Matemáticas Aplicadas II — versión de reorganización

**Base:** repositorio editorial nuevo `Matematicas_Aplicadas_II_cierre_editorial_2026-12-15.zip`, con integración de las auditorías previas de los antiguos nb4 y nb5 y la consolidación previa de once Entregas en siete.

## Decisiones curriculares

La propuesta v4 es la fuente rectora. El sílabo PDF antiguo se utiliza para reconstruir la transición histórica, no para limitar los contenidos actuales. Aplicadas II queda en tres unidades: (1) vectores, matrices, datos y funciones multivariables; (2) operadores diferenciales y optimización multivariable; (3) integración múltiple trasladada desde la antigua U1 de Aplicadas III. El curso tiene 11 cuadernos activos: 3–4–4.

## Registro de los 11 cuadernos

| Cuaderno nuevo | Fuente | Tema | Auditoría y cambios de esta versión | Ejecución local |
|---:|---|---|---|---|
| 1 | nb4 | Vectores, matrices y transformaciones | Integra auditoría profunda anterior; conserva ejemplos de operaciones, combinación lineal operativa, composición, determinante y aplicaciones; añade normas L1/L2/L∞ y similitud coseno, y delimita subespacios/bases/independencia para III. Logo local y título renumerado. | PASS, 5 celdas |
| 2 | nb12 | Covarianza, sistemas y Markov | Se incorpora por primera vez el desarrollo real de datos centrados, matriz de covarianza muestral, correlación y unidades; se verifica con `np.cov` y `np.corrcoef`. | PASS, 6 celdas |
| 3 | nb5 | Funciones de varias variables | Integra auditoría profunda anterior: límite epsilon-delta, trayectorias, límites de lo que prueban los caminos, hemisferio, curvas de nivel y campo vectorial. Se corrigen backslashes sueltos y logo local. | PASS, 4 celdas |
| 4 | nb6 | Derivadas parciales y gradiente | Se conserva desarrollo de derivadas parciales, diferenciabilidad, plano tangente y gradiente; añade verificación por diferencias centradas. | PASS, 3 celdas |
| 5 | nb7 | Jacobiano, cadena y Hessiano | Se conserva el desarrollo de la derivada matricial, regla de la cadena, derivadas direccionales, Hessiano y Taylor; añade propagación lineal de incertidumbre e introducción a retropropagación. | PASS, 4 celdas |
| 6 | nb8 | Optimización multivariable | Se conserva la clasificación con Hessiano, restricciones, descenso del gradiente e interpretación de salidas; momentum/Nesterov queda como extensión. | PASS, 3 celdas |
| 7 | nb13 | Newton multivariable y optimización | Se mantiene separado Newton para sistemas no lineales de Newton para minimizar; se conserva búsqueda lineal, cuasi-Newton y restricciones. | PASS, 4 celdas |
| 8 | nb9 | Integrales dobles rectangulares | Se sustituyen dos applets GeoGebra por figuras locales de Cavalieri y sumas de Riemann. Se elimina el uso obsoleto de `np.math` y se calcula la referencia exacta con `math.erf`; la integral de [0,1]² mantiene la referencia correcta `π/4 erf(1)^2`. | PASS, 6 celdas |
| 9 | nb10 | Regiones generales y cambio de orden | Se reemplaza el applet externo de GeoGebra por una figura local del tetraedro; se mantiene la imagen opcional con fallback local. | PASS, 7 celdas |
| 10 | nb11 | Integrales triples y mapeos | Se reemplazan imágenes ausentes por figuras Matplotlib locales de caja, cilindro, malla polar y malla esférica. | PASS, 8 celdas |
| 11 | nb14 | Monte Carlo y cuasi-Monte Carlo | Añade densidades conjuntas/marginales y esperanza como integral; rerun aislado sin excepciones. | PASS, 5 celdas |

## Otros materiales activos

- **7 Entregas integradoras:** 7/7 ejecutadas en kernel limpio; 44 celdas de código, cero excepciones. Se mantiene la nota institucional oficial sin atribuir porcentaje independiente a estas actividades consolidadas.
- **Proyecto aplicado:** notebook estudiantil ejecutado; 21 celdas de código, cero excepciones.
- **Jornadas:** los tres instrumentos actuales y sus versiones históricas permanecen en paquete docente separado. No hay jornadas en el índice MyST público ni en el ZIP estudiantil. No se encontraron claves de solución en el repositorio fuente.

## Hallazgos que se corrigieron

1. Se hizo efectiva la secuencia de cuadernos 1–11 según las tres unidades del rediseño v4.
2. El Cuaderno 1 incorpora normas L1/L2/L∞ y similitud coseno; las combinaciones lineales se trabajan de forma operativa y la teoría formal de subespacios, bases, independencia y dimensión se reserva para Aplicadas III.
3. El Cuaderno 2 incorpora covarianza/correlación muestral con validación frente a NumPy y numeración continua de secciones.
4. La Unidad 2 se completa con verificación del gradiente por diferencias centradas, propagación lineal de incertidumbre, introducción matemática a retropropagación y una extensión opcional de momentum/Nesterov.
5. El Cuaderno 11 incorpora densidades conjuntas y marginales, cálculo de esperanzas como integrales y contraste Monte Carlo.
6. Se reemplazaron applets GeoGebra de los cuadernos 8 y 9 por visualizaciones locales reproducibles.
7. Se sustituyeron las cuatro referencias de imágenes ausentes del antiguo nb11 por figuras Matplotlib locales.
8. Se eliminó la llamada obsoleta a `np.math.erf` en el experimento del antiguo nb9 y se utiliza `math.erf`; para el dominio [0,1]×[0,1], la fórmula `π/4 erf(1)^2` se conserva porque es correcta.
9. Se integraron las auditorías profundas previas de los antiguos nb4 y nb5 en la secuencia visible como cuadernos 1 y 3.
10. Se preservaron en `_archivo/` los originales, versiones previas y fuentes de Entregas.

## Pendientes de certificación externa

- Compilación integral del sitio MyST/Binder en el entorno institucional.
- Renderizado visual real en Google Colab, en particular controles `ipywidgets`.
- Confirmación docente de las semanas propuestas para las tres Jornadas y la presentación del proyecto.
- Revisión institucional de resultados de aprendizaje y del sílabo actualizado; se preserva el esquema 30 % Cuadernos Colab, 60 % Jornadas y 10 % proyecto.

## Dictamen

La copia de trabajo queda reorganizada y corregida en los puntos auditados. Las pruebas de ejecución locales cubren los 11 cuadernos de contenido, las siete Entregas y el notebook del proyecto. Esto es una validación técnica local, no una certificación de despliegue institucional ni un aval curricular formal.


## Secuencia de Entregas activa

La Entrega 2 corresponde a sistemas iterativos y Markov (fuente original 4); la Entrega 3 corresponde a funciones multivariables (fuente original 3). La numeración activa sigue el orden cronológico del semestre.


## Análisis de carga y cronograma

El conteo de palabras Markdown y celdas de código muestra una mayor carga en la Unidad 3: aproximadamente 8.162 palabras y 26 celdas de código, frente a 5.078/15 en U1 y 4.942/14 en U2. Por eso el cronograma se ajustó a cuatro semanas de trabajo para U1, cuatro para U2 y cinco para U3, con Jornadas propuestas en semanas 5, 10 y 16. El detalle está en `ANALISIS_CARGA_CUADERNOS_APLICADAS_II.md`; la fecha de las Jornadas requiere confirmación docente.
