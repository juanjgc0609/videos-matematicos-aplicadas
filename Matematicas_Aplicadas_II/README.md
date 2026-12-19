# Matemáticas Aplicadas II

**Universidad Icesi**  
**Departamento de Ciencias Físicas, Exactas y Energía**  
**Facultad de Ingeniería, Diseño y Ciencias Aplicadas**  
**Código:** 11355-CFT

## Información general del curso

| Dato | Información |
|---|---:|
| Créditos académicos | **3** |
| Intensidad semanal | **4 horas** |
| Duración | **16 semanas** |
| Horas del semestre | **64 horas** |
| Cuadernos de contenido | 11 |
| Unidades | 3 |

## Evaluación del curso

Siete entregas calificables conforman conjuntamente el **30 %** de la nota. Las tres Jornadas presenciales representan el 60 % (20 % cada una) y el proyecto integrador representa el 10 %. Las Jornadas cierran cada unidad: semana 5 (Jornada 1), semana 10 (Jornada 2) y semana 16 (Jornada 3). U2 comienza en la primera clase de la semana 6 y U3 en la primera clase de la semana 11; los instrumentos permanecen en el paquete docente restringido.

## Presentación

El curso integra álgebra matricial, datos, cálculo diferencial multivariable, optimización e integración múltiple para formular, analizar y resolver problemas de las ciencias y la ingeniería. Se prioriza que el estudiante comprenda las hipótesis de los métodos, interprete sus resultados numéricos y reconozca límites de precisión, estabilidad y convergencia.

## Organización curricular vigente

La organización de contenidos sigue la propuesta de rediseño v4. La documentación de trazabilidad incluida resume el sílabo anterior como antecedente histórico de la transición; el PDF original no está incluido en el ZIP de este cierre y debe contrastarse con la versión institucional vigente.

### Unidad 1. Vectores, matrices, datos y funciones de varias variables

Vectores, normas L1/L2/L∞, producto punto y similitud coseno; matrices y transformaciones; datos centrados, covarianza y correlación descriptiva; sistemas lineales y condicionamiento introductorio; métodos iterativos y cadenas de Markov; funciones escalares y vectoriales, dominios, superficies, límites y curvas de nivel.

### Unidad 2. Operadores diferenciales y optimización multivariable

Derivadas parciales, diferenciabilidad, aproximación lineal, plano tangente, gradiente y derivada direccional; verificación numérica del gradiente; Jacobiano, regla de la cadena, propagación lineal de incertidumbre, Hessiano y Taylor; introducción a retropropagación; Newton para sistemas no lineales; extremos, restricciones, descenso del gradiente, Armijo y métodos de optimización (BFGS/SLSQP). Momentum y Nesterov se presentan como extensiones.

### Unidad 3. Integración en varias variables

Integrales dobles y triples; regiones rectangulares y generales; integración iterada y Fubini; cambio de orden; coordenadas polares, cilíndricas y esféricas; cambio de variables y Jacobiano; cuadratura adaptativa; densidades conjuntas y marginales, esperanzas como integrales; Monte Carlo y cuasi-Monte Carlo. La cuadratura de Gauss–Legendre unidimensional, las EDO separables y Euler escalar pertenecen a Matemáticas Aplicadas I y no se repiten aquí.

## Secuencia de cuadernos

El curso cuenta con **11 cuadernos de contenido**, numerados de forma continua y agrupados por unidad: tres en la Unidad 1, cuatro en la Unidad 2 y cuatro en la Unidad 3. El número de cuadernos refleja la segmentación pedagógica de los bloques; no implica que todas las unidades tengan la misma cantidad de archivos.

## Evaluación

Las **Entregas 1–7** son siete actividades calificables que conforman en conjunto el 30 % del curso, distribuidas por igual. Las Jornadas 1–3 representan 20 % cada una (60 % total) y el proyecto integrador representa el 10 %. El total es 100 %. Las fechas de asignación y entrega, así como las semanas de Jornada, se especifican en el cronograma de 16 semanas. Los instrumentos de Jornada se mantienen reservados al equipo docente.

## Material del repositorio

- `03_Experimentos_de_aprendizaje/Notebooks/`: once cuadernos de contenido en el orden curricular 1–11.
- `04_Evaluacion_de_resultados/Entregas/`: siete actividades integradoras, consolidadas sin eliminar consignas, datos ni código de partida.
- `04_Evaluacion_de_resultados/Proyecto/`: orientaciones del proyecto aplicado.
- `DISTRIBUCION_PROPUESTA_16_SEMANAS.md`: cronograma de referencia, con asignación y entrega en semanas distintas.
- `ANALISIS_CARGA_CUADERNOS_APLICADAS_II.md`: medición editorial de celdas y carga de lectura por cuaderno/unidad.
- `MATRIZ_TRAZABILIDAD_EDITORIAL_APLICADAS_II.md`: relación entre objetivos v4, unidad, cuaderno y entrega.
- `BIBLIOGRAFIA_Y_MAPA_DE_LECTURAS.md`: referencias y lecturas por tema.
- `_archivo/`: versiones originales e históricas para trazabilidad; no forman parte de la secuencia activa.

Los instrumentos de las Jornadas vigentes e históricas se distribuyen exclusivamente al equipo docente, en un paquete separado.

## Articulación con Matemáticas Aplicadas I y III

Aplicadas I desarrolla el cálculo integral unidimensional, cuadratura unidimensional, ecuaciones diferenciales separables y Euler escalar. Aplicadas II desarrolla vectores/matrices aplicados, cálculo diferencial multivariable, optimización e integración múltiple. Aplicadas III profundiza en sistemas lineales, subespacios, cuatro espacios fundamentales, ortogonalidad, mínimos cuadrados, valores propios, diagonalización, SVD, problemas inversos, regularización y análisis de datos. La matriz de covarianza se introduce aquí de forma descriptiva y se retoma en III para PCA y análisis espectral.

## Ejecución

Los notebooks se diseñaron para Google Colab o Jupyter. Las figuras principales se generan localmente y no dependen de applets GeoGebra remotos. Los controles `ipywidgets` disponen de un resultado estático alternativo cuando no están habilitados. Consulte `requirements.txt` para las dependencias.

## Estado editorial

Esta versión integra auditorías previas de los cuadernos actuales 4 y 5, renumera los once cuadernos activos y completa en el Cuaderno 2 la matriz de covarianza/correlación que el título del archivo fuente anunciaba pero no desarrollaba. Se han ejecutado los 11 cuadernos de contenido, las siete Entregas y el proyecto en kernels locales limpios. La compilación de producción MyST/Binder y el renderizado visual en Google Colab deben certificarse en el entorno institucional antes del despliegue.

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
