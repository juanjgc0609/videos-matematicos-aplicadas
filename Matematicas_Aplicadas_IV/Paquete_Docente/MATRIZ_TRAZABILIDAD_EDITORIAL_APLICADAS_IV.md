# Matriz de trazabilidad editorial — Matemáticas Aplicadas IV

> **Actualización del cierre final (17 de diciembre de 2026):** esta matriz conserva el detalle de una revisión anterior. Para la versión entregada prevalece el esquema activo de siete Colabs calificables en `Evaluaciones/`, que en conjunto representan el 30 % (igual peso relativo); tres Jornadas de 20 % cada una (60 %); y proyecto integrador del 10 %. Las diez Entregas fuente y los tres Colabs anteriores se consolidaron en las siete evaluaciones actuales y no son notas adicionales. El PDF del sílabo institucional no está incluido en el ZIP recibido; contraste esta organización con el sílabo vigente y el gradebook antes del registro oficial. Los resultados técnicos históricos que figuran abajo no certifican ejecución de la versión final.

La regla de esta intervención fue conservar los desarrollos originales y sus ejemplos, corregir errores matemáticos o de ejecución, y añadir explicación, experimentación y referencias. Las versiones anteriores de cuadernos, entregas, jornadas y proyecto se preservan bajo `_archivo/Antes_de_reescritura_editorial_2/`. Los archivos históricos anteriores ya existentes se mantienen además en `_archivo/`.

## Cuadernos

| Archivo activo | Contenido preservado y mejora aplicada | Comprobación |
|---|---|---|
| Cuaderno1 | Familias de soluciones separables; se incorpora la solución de equilibrio omitida para $y'=y^2$ y se explica el tiempo de explosión. | Ejecutado |
| Cuaderno2 | Problemas de valor inicial y solución lineal; se añade comparación exacta-numérica y lectura de existencia/unicidad. | Ejecutado |
| Cuaderno3 | Campos de direcciones y ejemplos originales; se reconstruyen figuras que dependían de imágenes externas y se añade control de parámetro. | Ejecutado |
| Cuaderno4 | Factor integrante y ejercicios; se corrige el factor y la derivada del producto en el ejemplo correspondiente. | Ejecutado |
| Cuaderno5 | Euler, Heun y RK4; se añade orden, error global y comparación al refinar el paso. | Ejecutado |
| Cuaderno6 | Depredador–presa y modelos de población; se corrigen fórmulas de coeficientes, se generan retratos de fase locales y se añade exploración de parámetros. | Ejecutado |
| Cuaderno7 | Sistemas lineales, valores propios y formas de solución; se corrigen índices y la solución de Jordan. | Ejecutado |
| Cuaderno8 | Euler para sistemas y ejemplos originales; se corrige la actualización simultánea, la variable de trayectoria y las gráficas repetidas; se compara energía con RK4. | Ejecutado |
| Cuaderno9 | Retratos de fase; se corrigen relaciones para casos diagonales y de Jordan y se explicitan condiciones de linealización. | Ejecutado |
| Cuaderno10 | Masa–resorte y amortiguamiento; se sustituyen figuras ausentes por esquemas y simulación con parámetros modificables. | Ejecutado |
| Cuaderno11 | Sistemas no lineales; se corrigen coeficientes matriciales y se añade ejemplo de péndulo con amortiguamiento. | Ejecutado |
| Cuaderno12 | Jacobiana y linealización; se corrige el desarrollo de Taylor para incluir todas las componentes del desplazamiento. | Ejecutado |
| Cuaderno13 | Competencia de especies; se clasifican los cuatro equilibrios y se incorpora interpretación de Jacobiana y retratos de fase. | Ejecutado |
| Cuaderno14 | Rigidez, BDF y Radau; se añade error respecto a solución exacta, métricas de costo y sistema de difusión semidiscreto. | Ejecutado |
| Cuaderno15 | Hamiltonianos, Lyapunov y SINDy; se precisan hipótesis de estabilidad y se compara preservación de energía a largo plazo. | Ejecutado |
| Cuaderno16 | Calibración y validación; se incorporan partición entrenamiento-validación, residuales y sensibilidad de parámetros. | Ejecutado |

## Entregas

Las diez entregas conservan sus tres problemas y propósitos originales. Se añadió un laboratorio Colab por entrega con datos o modelos reproducibles, código inicial funcional, gráficas y preguntas de interpretación. Se corrigieron los textos de respuesta genéricos para pedir evidencia matemática y computacional específica.

| Entrega | Bloque computacional incorporado |
|---|---|
| 1 | EDO lineal de primer orden, factor integrante y equilibrio |
| 2 | Heun/RK4, refinamiento de malla y orden observado |
| 3 | Calibración, validación, Jacobiano y valores singulares |
| 4 | Matriz de sistema lineal, espectro y evolución temporal |
| 5 | Campo vectorial y retrato de fase de Van der Pol |
| 6 | Euler y RK4 vectoriales para depredador–presa |
| 7 | Equilibrios, Jacobiana y clasificación local de competencia |
| 8 | RK4 frente a Störmer–Verlet y energía |
| 9 | Bifurcación transcrítica y función de Lyapunov |
| 10 | RK45, Radau y BDF en un problema rígido |

## Jornadas

Las tres Jornadas conservan el formato de examen escrito individual de dos horas, sin computador, con salidas de Python ya calculadas para interpretar. Se actualizaron las lecturas bibliográficas. En la primera Jornada se corrigió la interpretación de Euler con $z=-1$ (estable, aunque inexacto) y se documentó que el error máximo de RK45/Radau/BDF se mide sobre una malla común de salida, mientras que los pasos aceptados se cuentan en la malla interna. En la tercera Jornada se utiliza un modelo bidimensional de competencia para evaluar equilibrios y Jacobiana. Cada Jornada conserva la distribución de 50 puntos: tareas de 15, 15 y 20 puntos.

## Proyecto final

Se conservaron los tres temas originales: (1) RK de segundo orden para sistemas y comparación con Euler; (2) coeficientes indeterminados en sistemas no homogéneos, incluidos los tres problemas originales y el oscilador forzado; y (3) exponencial de matrices $2\times2$. Se añadieron ejemplos ejecutables, comparación con `solve_ivp`, comprobaciones con la exponencial matricial y criterios de valoración.

## Material preservado

- Copia previa a la intervención editorial en `_archivo/Antes_de_reescritura_editorial_2/` para Notebooks, Entregas, Jornadas y Proyecto.
- Los recursos históricos anteriores en `_archivo/` se mantienen y no se borran.


## Anexo de cierre — 15 de diciembre de 2026

- Cuaderno 1: corregida la condición $P(t_0)=0$ en el modelo $P'=kP$, explicitada la solución de equilibrio $P\equiv0$, diferenciada solución particular de solución general y aclarada la familia de soluciones de $y'=y^2$ y su intervalo máximo.
- Cuaderno 6: corregida la definición de equilibrio, calculados los equilibrios de los dos modelos depredador–presa y añadida interpretación de coexistencia y nulclinas.
- Cuaderno 13: corregido el salto de línea matricial en la expresión del vector de perturbación y homogeneizada la terminología de punto de equilibrio.
- Cuaderno 11: precisadas las definiciones de estabilidad absoluta, A-estabilidad y L-estabilidad; diferenciado el comportamiento de Radau IIA de la familia BDF de orden variable.
- Cuaderno 15: explicitadas hipótesis locales y globales del teorema directo de Lyapunov y el papel de LaSalle.
- Referencias: reemplazada la lista genérica repetida por lecturas dirigidas según el tema real de cada cuaderno, entrega, Jornada y evaluación. Se añadieron como textos recomendados por el sílabo Blanchard–Devaney–Hall, Strang y Edwards–Penney–Calvis.
- **Registro histórico de evaluación (15 de diciembre):** en esa versión se describían tres Colabs de 10 % y diez Entregas formativas. **Este desglose quedó reemplazado**: para la versión final se consolidaron siete Colabs calificables en `Evaluaciones/`, que comparten el 30 % del curso por partes iguales.
- Jornadas: explicitado Nivel 1 —No IAG—. Proyecto: explicitado Nivel 5 —Exploración con IAG— y añadido apartado de reflexión sobre utilidad, limitaciones y fiabilidad.
- Índice MyST: añadidos los tres Colab oficiales y movida la entrega de rigidez a la Unidad 2.

- Entrega 9: corregida la clasificación del parámetro crítico `r = 0` en el modelo logístico. Se aclara que el campo vectorial queda idénticamente nulo y que la linealización no permite llamar estable o inestable a las ramas con el criterio hiperbólico; la visualización distingue el punto crítico.
- Referencia especializada de Lyapunov: incorporado Khalil, *Nonlinear Systems* (3rd ed.), cap. 4, §§4.1–4.3, en el cuaderno 15, Entrega 9, Entrega 3, Jornada 3 y el mapa de lecturas.
- Validación de la versión anterior (15 de diciembre): las cifras de ejecución y rutas MyST consignadas en el informe son antecedentes. En el cierre del 17 de diciembre se realizó validación estructural de 154 notebooks activos y análisis sintáctico de 574 celdas Python en los ocho paquetes; no se volvió a ejecutar todo ni se compiló MyST/Jupyter Book.
