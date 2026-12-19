# Auditoría editorial y curricular de Matemáticas Aplicadas II

## Alcance

La versión activa sigue la propuesta curricular v4 y la transición documentada entre cursos. La estructura pública contiene 12 cuadernos de contenido en tres unidades (4–4–4), siete entregas intercaladas después de los conceptos requeridos, un proyecto aplicado y tres laboratorios formativos.

## Secuencia de cuadernos

| Unidad | Cuadernos | Contenido
|---|---|---|
| 1 | 1–4 | Vectores y operaciones; matrices, transformaciones y determinantes; covarianza, sistemas y Markov; funciones de varias variables. |
| 2 | 5–8 | Derivadas parciales y gradiente; Jacobiano, regla de la cadena y Hessiano; extremos y Lagrange; Newton y optimización numérica. |
| 3 | 9–12 | Integrales dobles sobre rectángulos; regiones generales y Fubini; integrales triples y cambios geométricos; Monte Carlo y cuasi-Monte Carlo. |

El cuaderno integrado de vectores y matrices se conserva en `05_Documentacion_y_archivo/_archivo/`; las versiones activas 1 y 2 construyen primero vectores y luego matrices, transformaciones, determinantes e inversas. El contenido de espacios fundamentales, rango como estructura teórica, bases y dimensión se reserva para Aplicadas III. El determinante y el criterio de invertibilidad sí se desarrollan en II.

## Evaluación y experimentación

Las siete entregas aparecen junto a los cuadernos en el orden de trabajo. Sus tareas solicitan formulación, código, visualización e interpretación contextual. El proyecto aplicado es un producto integrador elegido y delimitado por los estudiantes. Los tres laboratorios son de práctica y no tienen calificación sumativa.

Los simuladores se presentan después de la explicación correspondiente. En particular, funciones de varias variables dispone de superficies, curvas de nivel y secciones; el gradiente y el plano tangente tienen una visualización 3D; la optimización muestra trayectorias iterativas en 3D y en curvas de nivel; e integración múltiple separa rectángulos, regiones generales, cambios de coordenadas y Monte Carlo.

## Estado técnico

Los 12 cuadernos, siete entregas y tres laboratorios se ejecutaron en kernels limpios. La compilación local de MyST produjo el sitio de Aplicadas II. Los informes de validación por archivo están en `VALIDACION_EJECUCION_APLICADAS_II.csv` y `VALIDACION_ESTRUCTURAL_APLICADAS_II.csv`. La cobertura curricular entre II y III se describe en `MAPA_TRANSICION_CURRICULAR_II_III_REDISSENO_V4.md`.
