> **Nota de alcance del cierre final:** las referencias al PDF de syllabus corresponden a la revisión histórica documentada; el archivo PDF original no está incluido en el ZIP recibido. La estructura operativa final del curso se describe en el cronograma y la guía docente de este paquete. Verificar cualquier diferencia con el syllabus institucional vigente antes del registro oficial.

# Informe final de auditoría y correcciones — Matemáticas Aplicadas I · v6

**Fecha:** 16 de diciembre de 2026.  
**Base:** ZIP canónico de la segunda pasada editorial del 16-12-2026, archivos históricos y auditorías compartidas por el responsable del curso.  
**Alcance:** solo Matemáticas Aplicadas I. No se modificaron II, III ni IV.

## Dictamen

La versión v6 incorpora las correcciones académicas pendientes identificadas en la auditoría consolidada de C4–C15, las revisiones de C16–C17 realizadas durante la conversación y la nueva comprobación de C1–C3 y C18–C20. Se ejecutaron y validaron localmente los notebooks con código; los controles de estructura, rutas MyST y segregación de Jornadas también pasaron. El curso queda **cerrado como entrega técnica-editorial para revisión docente**, no como publicación web institucional certificada.

## Historial de auditoría y alcance real

- **No existió un informe autónomo denominado Parte 1.** La primera inspección del proyecto se hizo antes de dividir las respuestas por entregas; no se generó entonces un artefacto independiente de auditoría para C1–C3. Estos tres cuadernos sí fueron revisados ahora y sus resultados se incorporan en v6.
- **C4–C15:** auditoría consolidada proporcionada por el usuario (Partes 2–8). Sus hallazgos se cotejaron con el repositorio v6 y se corrigieron o actualizaron los estados.
- **C16–C17:** auditorías realizadas anteriormente en esta conversación; se mantuvieron las mejoras y se verificó su presencia y ejecución.
- **C18–C20:** sí habían sido revisados y modificados en versiones previas. La nueva inspección confirma que esos cambios están en los notebooks actuales; se agregaron dos ajustes residuales a C18 y C20.

## Resultados por cuaderno

### C1–C3: revisión añadida en v6

| Cuaderno | Dictamen | Cambios / observaciones |
|---|---|---|
| C1 — Inducción a notebooks | Correcto como material sin código | Se explicita que esta guía es de Markdown e inducción; las instrucciones de ejecutar Python aplican a los cuadernos posteriores. No tener celdas de Python es intencional. |
| C2 — Introducción a Python | Correcto | Se verificaron variables, operaciones, arreglos, mallas y gráficas; se conserva validación de parámetros del explorador de malla. |
| C3 — Sucesiones, series y convergencia | Correcto, con mejora editorial | Se corrigió la distinción entre índice de arreglo Python (base cero) e índice matemático (base uno) y se añadió la justificación analítica de la cota de convergencia. Queda como mejora menor reducir repetición entre algunas secciones de sucesiones y sumas parciales. |

### C4–C15: hallazgos heredados y resolución

| Cuaderno | Hallazgo de auditoría | Estado en v6 |
|---|---|---|
| C4 | Applet GeoGebra sin respaldo, explorador con cuatro funciones frente a seis en la actividad | Gráficas locales reproducibles y explorador con seis familias, incluida tangente con discontinuidades. |
| C5 | Error en subintervalo de bisección; validación incompleta; criterio de parada medía residuo y no cota en x | Intervalo corregido; extremos y cambio de signo validados; parada por semiancho del intervalo y cota de error. |
| C6 | Leyes de límites sin fórmulas e hipótesis explícitas; bibliografía poco precisa | Cuadro de leyes e hipótesis añadido; formas 0/0 identificadas como indeterminación; límites laterales de 1/(x−1) explicitados. Sloughter actualizado a cap. 2, §2.3; Burden a cap. 1, §1.1. |
| C7 | Hipótesis de derivada y regla de cadena; secante por ambos lados; referencia Lax–Terrell cuestionada | Se explicita punto de acumulación del dominio y derivada lateral en extremos; secantes a ambos lados. La referencia Lax–Terrell del libro de 2017 corresponde al cap. 4, no al 3 (ver nota bibliográfica). |
| C8 | Condiciones de validez en derivación implícita y referencia Lax–Terrell | Condiciones para despejar derivadas y denominadores no nulos explicitadas; Lax–Terrell, cap. 4. |
| C9 | Newton sin protección para derivada nula ni máximo de iteraciones; actividades poco reproducibles | Validaciones, máximo de iteraciones y controles de valores finitos; se distingue el paso entre iteraciones del residuo; actividad de raíces múltiples y rutinas de apoyo. |
| C10 | Monotonía mal generalizada, documento externo ausente, errores tipográficos | Criterio de monotonía exige signo de la derivada en todo el intervalo; la proposición redundante fue sustituida por el criterio de la primera derivada (cambios de signo de $f' $ alrededor del punto crítico); ejercicio sustituto autocontenido; comparación de candidatos y extremos; corrección editorial adicional. |
| C11 | Supremos/ínfimos no nombrados; integral con signo confundida con área; actividad externa ausente | Sup/inf explicitados; nueva sección distingue integral con signo y área geométrica; actividad autónoma y límites de la visualización declarados; se eliminó el “3” suelto que seguía a una fórmula de cota de área. |
| C12 | Fórmula del punto medio y validación de n; hoja externa ausente | Fórmula $c_i=(x_{i-1}+x_i)/2$ y expresión $M_n$ añadidas; validación de $n$ y actividad completa. |
| C13 | Reglas de trapecio/Simpson poco justificadas y métodos avanzados faltantes | Exactitud y cotas de error reforzadas; Gauss–Legendre, Richardson/Romberg y Monte Carlo se desarrollan de forma efectiva en C19 y C13 remite a esa ampliación. |
| C14 | Notación de Euler defectuosa, explicación incorrecta sobre EDO, lecturas externas ausentes | Notación corregida; se explica que muchas EDO no tienen solución cerrada elemental/práctica y por qué se aproxima numéricamente; material de lectura autocontenido y validación de parámetros. |
| C15 | Falta estabilidad de Euler; Kahan no mostraba pérdida real de precisión; residuo/error confundidos | Estabilidad de $y'=-ky$ con región $0<h<2/k$, caso frontera $h=2/k$, tabla de comportamiento y actividad; ejemplo de Kahan ahora muestra suma ingenua 0 frente a 1000 de Kahan/`math.fsum`; orden y residuo/error precisados. |

### C16–C20: conciliación de auditorías

| Cuaderno | Estado confirmado en v6 | Ajuste residual aplicado en esta revisión |
|---|---|---|
| C16 — Raíces e interpolación | Newton exige paso y residuo; compara interpolación equiespaciada, Chebyshev y spline; incluye datos de calibración; seis celdas de código ejecutadas en pruebas anteriores. | Se mantiene; no requiere rehacer. |
| C17 — Diferenciación numérica | Diferencias hacia delante/atrás/centradas, Richardson, Savitzky–Golay con RMSE y paso complejo; ejecución registrada. | Se mantiene; no requiere rehacer. |
| C18 — Optimización numérica | Sección áurea/Brent, extremos y análisis de descenso de gradiente; distingue convergencia lenta y divergencia. | Se reemplaza “cota inferior” de malla por la cota analítica demostrada $f''(x)\geq1.744$ y se conserva aparte el mínimo muestreado. |
| C19 — Cuadratura avanzada | Incluye Gauss–Legendre, Romberg, cuadratura adaptativa, trapecio periódico y Monte Carlo; celdas ejecutadas; verificaciones numéricas de Gauss y Romberg. | Sin pendiente matemática crítica identificada; revisar visualización real en el navegador durante QA de publicación. |
| C20 — Calibración y modelos separables | Separa ajuste y validación, y advierte que la muestra es didáctica. | Se exige un mínimo de tres observaciones de validación; el control interactivo no permite particiones con dos. |

## Validación técnica del repositorio estudiantil

| Control | Resultado |
|---|---:|
| Notebooks activos públicos | 30 (20 contenido + 7 entregas + 3 laboratorios) |
| Notebooks con código | 29 |
| Cuaderno documental sin código | C1, deliberado |
| Notebooks válidos en nbformat | 30/30 |
| IDs de celdas ausentes o duplicados | 0 / 0 |
| Errores de sintaxis Python | 0 |
| Celdas de código activas | 202 |
| Rutas MyST declaradas | 38 |
| Rutas MyST inexistentes | 0 |
| Jornadas en navegación o archivos estudiantiles activos | 0 |
| Entregas públicas | 7 |
| Guías de laboratorio públicas | 3 |
| Jornadas actuales e históricas en paquete estudiantil | 0 |

Los 19 cuadernos de contenido con código, las siete entregas y los tres laboratorios pasan ejecución local en kernels limpios conforme a los registros consolidados. Los bloqueos observados en corridas largas ocurrieron al cerrar/reiniciar kernels de la infraestructura; los notebooks afectados (incluido C17 y Laboratorio 3) se repitieron de forma individual y pasaron. C1 se revisó documentalmente porque no tiene código. Ver `VALIDACION_CUADERNOS_FINAL_V6.csv`, `VALIDACION_ENTREGAS_LABS_V6.csv` y `VALIDACION_ESTRUCTURAL_V6.csv`.

## Corrección bibliográfica importante

La auditoría recibida afirmaba que en Lax y Terrell, *Multivariable Calculus with Applications* (2017; DOI 10.1007/978-3-319-74073-7), “Differentiation” era el capítulo 3 y no el 4. El catálogo oficial de Springer muestra que el capítulo 3 es “Functions” y el capítulo 4 es “Differentiation”; por tanto, para la obra exacta citada, **el capítulo 4 es correcto**. Se corrigió C7 y C8 para mantener el capítulo 4. <https://link.springer.com/book/10.1007/978-3-319-74073-7>

En Sloughter, *Calculus from Approximation to Theory*, el capítulo 1 cubre principalmente sucesiones; los límites y continuidad de funciones se estudian en el capítulo 2, sección 2.3. Se actualizó C6 con esa sección. El índice consultado confirma la secuencia de capítulos. <https://www.gbv.de/dms/tib-ub-hannover/1736821490.pdf>

## Pendientes antes de publicación institucional

1. **Google Colab y widgets:** la ejecución local verificó el código y sus fallbacks; no se certificó el renderizado/interacción de todos los widgets en una sesión real de Google Colab.
2. **Compilación MyST/Jupyter Book:** se comprobó el YAML y la existencia de todas las rutas, pero no se hizo build de producción porque `mystmd`/`jupyter-book` no están disponibles en el entorno.
3. **Videos:** existe una estructura y planificación por semanas, pero aún no hay videos reales ni URLs seleccionadas.
4. **Syllabus y gradebook:** la versión de trabajo refleja siete entregas calificables que comparten 30 %. El PDF del syllabus proporcionado conserva una clasificación previa diferente; debe armonizarse institucionalmente antes de publicación definitiva.
5. **Aprobación docente:** confirmar consignas, rúbricas, duración y modalidad aplicada del 10 % del grupo.

## Conclusión

Matemáticas Aplicadas I queda **cerrada como versión técnica-editorial v6 para revisión docente**. No se declara certificada la compilación web de producción ni la publicación institucional hasta resolver los pendientes anteriores. El siguiente paso del proyecto solo debe ser continuar con Matemáticas Aplicadas II después de la conformidad del usuario con esta entrega.
