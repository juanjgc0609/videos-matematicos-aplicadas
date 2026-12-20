
> **Actualización de vigencia (19 de diciembre de 2026):** este informe describe una revisión anterior basada en paquetes ZIP. Sus reservas sobre ausencia de syllabus oficiales y siete calificaciones no son vigentes. Se cotejó posteriormente el PDF oficial `Silabos_Matematicas_Aplicadas_I_IV.pdf` proporcionado por el usuario. La versión vigente está registrada en `Documentacion_transversal/ESTADO_TRABAJO_IA.md` y `REGISTRO_DECISIONES_IA.csv`; evaluación se reorganizó en tres Cuadernos Colab, tres Jornadas y proyecto.

# Informe de cierre editorial y auditoría de coherencia — Matemáticas Aplicadas I–IV

**Fecha de cierre de esta revisión:** 17 de diciembre de 2026  
**Alcance:** revisión de los documentos y paquetes de estudiante/docente recibidos en `MatematicasAplicadasCompleto.zip`; corrección de actividades, secuencia de evaluación, hitos de proyecto y documentación transversal.

## 1. Dictamen

La secuencia de Matemáticas Aplicadas I–IV queda **armonizada en los materiales editados** y orientada a que los procedimientos matemáticos y computacionales apoyen la resolución de problemas. La intención ya no es que el estudiante reproduzca una colección de algoritmos, sino que pueda formular una situación, justificar la herramienta matemática, interpretar resultados, evaluar error/condicionamiento/estabilidad y tomar una decisión razonada.

La matemática no se elimina. Se mantienen cálculos manuales breves y explicaciones de los conceptos que permiten comprender los métodos. La implementación desde cero se reserva para pasos representativos o ejercicios donde sea necesaria para entender la idea; las simulaciones y ajustes completos pueden apoyarse en bibliotecas numéricas documentadas.

**Estado editorial:** las correcciones descritas abajo se incorporaron en los repositorios estudiantiles y en las copias docentes pertinentes, y los cronogramas se alinearon con los cortes acumulativos.  
**Estado institucional:** el paquete no contiene los cuatro syllabus oficiales en PDF ni una exportación del sistema institucional de notas. Por tanto, no se certifica aquí la aprobación de los porcentajes, la codificación de las siete entregas dentro del 30 % ni la correspondencia final con los syllabus oficialmente vigentes. Esa verificación requiere contrastar el documento oficial y el gradebook de la institución.

## 2. Correcciones incorporadas por curso

### Matemáticas Aplicadas I — cálculo y herramientas numéricas de una variable

Se reorganizaron las siete entregas activas para eliminar solapamientos y hacer que cada una corresponda al tema programado:

1. Sucesiones, aproximación y convergencia.
2. Búsqueda de raíces y tolerancias.
3. Interpolación y reconstrucción de datos.
4. Integración definida y cuadratura como acumulación.
5. Diferenciación numérica y sensibilidad.
6. Optimización unidimensional y restricciones.
7. Modelos escalares de EDO y método de Euler.

Las antiguas versiones activas se conservaron en el archivo histórico `_archivo/`; no se borró ese material de referencia. Los nuevos cuadernos enfatizan decisiones como seleccionar un interpolante, estimar un volumen acumulado, interpretar una tasa de cambio, optimizar una cantidad operativa y calibrar un parámetro de un modelo de enfriamiento.

Se ajustó el README de Entregas para que los títulos y objetivos coincidan con el cronograma. Se aclaró que la Entrega 6, asignada en semana 11 y entregada en semana 13, no se desarrolla durante el tiempo reservado a la Jornada 2.

### Matemáticas Aplicadas II — cálculo multivariable y optimización

Se reforzó el componente aplicado de las siete entregas mediante consignas de decisión: priorización de recursos, interpretación de estados de Markov, ubicación de sensores, sensibilidad multivariable, selección de configuraciones factibles e integración de densidades para obtener cantidades totales.

En las consignas de métodos iterativos se redujo el énfasis en programar algoritmos completos. Se pide explicar una iteración o el criterio de convergencia, usar rutinas documentadas para el cálculo completo e interpretar residuo, costo y sensibilidad.

El proyecto de clasificación conserva la fundamentación matemática de la regresión logística, la sigmoide, la pérdida y el gradiente. Sin embargo, se incorporó una tubería de referencia para el ajuste y la evaluación predictiva con separación entrenamiento/prueba y escalado dentro de la tubería, evitando fuga de información. Se añadieron métricas más informativas que la exactitud aislada, interpretación de falsos positivos/falsos negativos y elección razonada del umbral. La implementación de gradiente descendente queda como apoyo conceptual, no como objetivo de codificación repetitiva.

El conjunto de datos se obtiene de una fuente externa. El equipo docente debe conservar la referencia exacta, fecha/versión, condiciones de uso y procedimiento de descarga; el archivo de datos no estaba incluido en el ZIP.

### Matemáticas Aplicadas III — álgebra lineal numérica y problemas inversos

Se reorientaron las entregas hacia el diagnóstico del problema: estructura y rango, observabilidad, reconstrucción por proyección, calibración, modos dominantes, regularización de datos ruidosos y análisis de componentes principales.

Se redujo el requisito de implementar desde cero Gram–Schmidt, Householder y métodos de mínimos cuadrados: los estudiantes realizan cálculos pequeños para comprender la idea y emplean rutinas estables para los experimentos completos. La selección de parámetros de regularización debe hacerse con datos de validación, no con el conjunto de prueba.

La Entrega 7 se corrigió para que su actividad obligatoria sea PCA, análisis de datos y detección de observaciones atípicas. Las integrales de línea/superficie y el material de cálculo vectorial quedan explícitamente como **extensión opcional no calificable**; ya no son requisito obligatorio de esa entrega. El proyecto integrador ahora pide justificar una formulación o configuración útil, en lugar de comparar algoritmos por el solo hecho de compararlos.

### Matemáticas Aplicadas IV — sistemas dinámicos y EDO

Las siete Colabs se ajustaron para poner el énfasis en la modelación, la lectura de la respuesta dinámica y la selección de método según precisión, costo, estabilidad y rigidez. Se conservaron pasos manuales representativos de Euler/Heun/RK4, pero se eliminó la exigencia de reimplementar integradores completos o métodos implícitos desde cero. Cada Colab incluye una decisión aplicada: umbral operativo, selección de integrador, modos dominantes, región segura, identificabilidad de parámetros, conservación/disipación de energía o elección de método para un sistema rígido.

El proyecto ahora conserva sus tres problemas de sistemas lineales (métodos numéricos, sistemas no homogéneos y exponencial matricial) e incorpora un hito obligatorio de Unidad 3: formulación de un modelo no lineal, cálculo y clasificación de equilibrios, calibración de al menos un parámetro y validación con observaciones reservadas. Se ajustaron hitos y rúbrica para que U3 esté representada en el proyecto del 10 %, sin crear un porcentaje adicional.

## 3. Coherencia vertical entre cursos

| Eje | Progresión acordada |
|---|---|
| Error y convergencia | I introduce error y tolerancia; III profundiza condicionamiento/estabilidad numérica; IV los aplica a estabilidad y rigidez de integradores. |
| Raíces y Newton | I: raíces escalares; II: Newton multivariable; III: Gauss–Newton/Levenberg–Marquardt para ajuste; IV: calibración dinámica. |
| Vectores y matrices | II: operaciones, datos y sistemas básicos; III: subespacios, ortogonalidad, QR, espectro y SVD; IV: representación matricial de sistemas dinámicos. |
| Jacobiano y Hessiano | II: derivación y optimización multivariable; III: Jacobiano de residuos en problemas inversos; IV: Jacobiano del sistema para linealización y estabilidad local. |
| Integración | I: integral unidimensional y cuadratura; II: integrales dobles/triples; integrales de línea/superficie se mantienen como material opcional, no como requisito de III. |
| EDO | I: modelos escalares y Euler; IV: sistemas vectoriales, estabilidad, no linealidad, rigidez y calibración dinámica. |
| Ajuste y problemas inversos | I: calibración escalar introductoria; II: clasificación y optimización; III: regularización y reconstrucción; IV: calibración de trayectorias y parámetros dinámicos. |

La repetición de un concepto no se considera duplicación cuando cambia explícitamente el objeto, la dimensión o el propósito: por ejemplo, Euler escalar en I y Euler vectorial en IV; o Newton escalar en I y Newton multivariable en II.

## 4. Cronogramas, jornadas y carga de evaluación

Se mantuvo la duración de 16 semanas y las intensidades consignadas en la documentación de trabajo: I y III, 5 horas semanales; II y IV, 4 horas semanales. Las jornadas se mantienen en las semanas 8, 12 y 16.

Se corrigió la denominación de las semanas 8 y 12: ahora aparecen como **Corte acumulativo 1** y **Corte acumulativo 2**, no como cierre de una unidad que ya había terminado o cuyo contenido siguiente ya había comenzado. Las descripciones de ambos cortes identifican el contenido acumulado hasta la semana anterior.

Las siete entregas permanecen agrupadas dentro del componente Colab del 30 %; las tres Jornadas suman el 60 % y el proyecto/componente aplicado representa el 10 %, según el esquema operativo documentado en los repositorios. La semana 16 contempla Jornada 3 y la socialización/sustentación según la programación del curso. La distribución interna de calificaciones debe reflejarse en el sistema institucional antes de publicarse como estructura oficial.

## 5. Verificaciones técnicas realizadas y límites

- Se revisaron los documentos de distribución, README, matrices de cohesión, notebooks activos y paquetes docentes/estudiantiles contenidos en el ZIP.
- Se actualizaron cronogramas de estudiante y docente para que los cortes acumulativos coincidan.
- Se revisó la estructura de los notebooks activos y se comprobará su validez de formato antes de empaquetar.
- No se afirma que los aproximadamente 360 notebooks históricos y activos hayan sido ejecutados de principio a fin. La ejecución depende de datos externos, versiones de bibliotecas y, en algunos casos, Google Colab.
- No se ejecutó una compilación completa de MyST ni se verificó la publicación del sitio o los enlaces externos en producción.
- No se incorporaron los datasets externos porque no estaban incluidos en el paquete fuente; sus fuentes y condiciones de uso deben permanecer documentadas por el curso.
- La información curricular oficial suministrada y la matriz de trazabilidad incluida en el material fuente se utilizaron como referencia del rediseño. Este informe no añade un cotejo de syllabus como tarea pendiente de la arquitectura digital; la adopción formal del nuevo diseño corresponde a los procedimientos académicos habituales de la institución.

## 6. Dictamen de cierre

El paquete queda **cerrado en su edición curricular y documental interna**: las entregas tienen una secuencia más clara, el trabajo algorítmico deja de ser el fin en sí mismo, las actividades apuntan a decisiones aplicadas y los proyectos guardan mejor relación con las unidades evaluadas.

El rediseño editorial y documental se elaboró a partir de la información curricular oficial entregada como referencia. Su adopción institucional se tramita mediante los mecanismos académicos normales; no constituye una corrección adicional de los materiales de esta entrega.


## Addendum: arquitectura didáctica digital

La capa de resultados de aprendizaje, videos previstos, simuladores y laboratorios se documenta en `ARQUITECTURA_DIGITAL_I_IV.md` y `AUDITORIA_ARQUITECTURA_DIGITAL_I_IV.md`. Esta ampliación no altera contenidos, evaluaciones ni porcentajes.


## Addendum de actualización — arquitectura digital y auditoría de simuladores (17 de diciembre de 2026)

Esta actualización **sustituye las cifras y la distribución audiovisual descritas en el addendum anterior**. La versión corregida contiene 24 simuladores HTML (I: 7; II: 5; III: 5; IV: 7), 27 IDs de video conceptual y 12 laboratorios. Los videos se agrupan por bloques conceptuales y se referencian únicamente en laboratorios; no se asigna un video a cada una de las 28 Colabs/Entregas ni a cada cuaderno. Los simuladores sí se enlazan desde Colabs cuando ayudan a explorar el tema.

La revisión visual/funcional y sus límites se detallan en `AUDITORIA_VISUAL_FUNCIONAL_SIMULADORES_Y_VIDEOS.md`. Se comprobaron 24 simuladores en navegador, 137 controles de rango/selectores y 137 enlaces locales en 134 notebooks, sin errores de página/consola ni enlaces rotos. No se incluyen todavía archivos multimedia ni proyectos Manim; `Videos/` permanece reservada para integrar posteriormente el repositorio de producción real.
