# Matriz de trazabilidad editorial — Matemáticas Aplicadas IV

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
