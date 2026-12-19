# Matriz de trazabilidad editorial — Matemáticas Aplicadas III

**Versión de trabajo corregida:** diciembre de 2026  
**Referencia curricular:** rediseño de los cursos I–IV, propuesta v4.  
**Regla:** los materiales entregados en el ZIP ya corresponden al rediseño; esta intervención corrige, completa y ordena esos materiales, no reconstruye el curso desde los sílabos antiguos.

## Cuadernos troncales activos (11)

| Nuevo orden | Unidad v4 | Cuaderno activo | Fuente principal | Tratamiento editorial |
|---:|---|---|---|---|
| 1 | U1. Sistemas lineales, subespacios y ortogonalidad | `Cuaderno_01_sistemas_lineales_y_matrices.ipynb` | `Nb5_sistemas_lineales_y_matrices.ipynb` | Corregida convención LU de SciPy (`A=PLU`), pivoteo y distinción entre residuo y error hacia delante. |
| 2 | U1 | `Cuaderno_02_independencia_y_subespacios_fundamentales.ipynb` | `Nb3_independencia_lineal_y_subespacios_fundamentales.ipynb` | Definición de subespacio, bases y cuatro espacios; explicación del rango numérico; visualización local. |
| 3 | U1 | `Cuaderno_03_ortogonalidad_proyecciones_QR.ipynb` | `Nb4_vectores_y_conjuntos_ortogonales.ipynb` | Gram–Schmidt con control de tolerancia, Gram–Schmidt modificado con reortogonalización y Householder QR; respaldo local a applets externos. |
| 4 | U2. Mínimos cuadrados, valores propios y SVD | `Cuaderno_04_minimos_cuadrados_y_proyecciones.ipynb` | `Nb6_minimos_cuadrados_y_proyecciones.ipynb` | Validación de dimensiones/rango, resolución triangular estable y comparación con `lstsq`; datos reproducibles. |
| 5 | U2 | `Cuaderno_05_ajuste_de_datos_y_validacion.ipynb` | `Nb7_ajuste_de_datos_minimos_cuadrados.ipynb` | Corrección de MSE frente a MMSE y protocolo de separación ajuste/validación/prueba sin fuga de datos. |
| 6 | U2 | `Cuaderno_06_valores_vectores_propios_diagonalizacion.ipynb` | `Nb8_valores_y_vectores_propios_y_diagonalizacion.ipynb` | Revisión de conceptos espectrales, cociente de Rayleigh e interpretación de valores/vectores propios. |
| 7 | U2 | `Cuaderno_07_diagonalizacion_ortogonal_SVD.ipynb` | `Nb9_diagonalizacion_ortogonal_y_svd.ipynb` | Corrección de forma cuadrática 3D, Hessiana, extremos en autoespacios, dimensiones de SVD completa/económica/truncada y SVD de imagen con resolución acotada. |
| 8 | U2 | `Cuaderno_08_metodos_numericos_espectrales_Gershgorin.ipynb` | `Nb13_metodos_numericos_valores_propios_Gershgorin.ipynb` | Criterios de convergencia basados en residuo e iteración inversa desplazada mediante resolución de sistemas. |
| 9 | U3. Problemas inversos, regularización, optimización numérica y análisis de datos | `Cuaderno_09_problemas_inversos_regularizacion.ipynb` | `Nb10_regularizacion_problemas_inversos.ipynb` | Comprobación del estado de CG y residuo real; explicitación de hipótesis SPD y formulación Tikhonov coherente. |
| 10 | U3 | `Cuaderno_10_minimos_cuadrados_no_lineales_GN_LM.ipynb` | `Nb11_minimos_cuadrados_no_lineales_GN_LM.ipynb` | Manejo de Jacobianas mal condicionadas, valores singulares nulos, escalamiento y diferencia entre `lm` y `trf`. |
| 11 | U3 | `Cuaderno_11_PCA_covarianza_validacion.ipynb` | `Nb12_PCA_covarianza_validacion_datos.ipynb` | PCA sin fuga de información; escalador y PCA ajustados solo con entrenamiento; diagnóstico de Mahalanobis con supuestos explícitos. |

## Material complementario conservado

| Archivo activo complementario | Fuente | Tratamiento |
|---|---|---|
| `Material_complementario_calculo_vectorial_integrales_linea_superficie.ipynb` | `Nb14_calculo_vectorial_integrales_linea_superficie.ipynb` | Se conserva como ampliación opcional. No se cuenta como cuaderno troncal de la U3 del rediseño v4, cuyo eje es problemas inversos y análisis de datos. No se elimina el material. |

## Entregas: nueve fuentes consolidadas en siete actividades

| Entrega activa | Fuentes originales | Eje temático |
|---:|---|---|
| 1 | Entrega 01 | Sistemas lineales, rango y condicionamiento |
| 2 | Entrega 02 | Subespacios, independencia y bases |
| 3 | Entrega 03 | Ortogonalidad, proyecciones y QR |
| 4 | Entregas 04 + 05 | Mínimos cuadrados, ajuste de datos y validación |
| 5 | Entrega 06 | Valores propios, diagonalización y SVD |
| 6 | Entregas 07 + 08 | Problemas inversos, regularización y ajuste no lineal |
| 7 | Entrega 09 | PCA y análisis de datos; el cálculo vectorial queda como vínculo complementario |

Las nueve fuentes originales se conservan en `_archivo/Entregas_originales_9/`. Las fusiones no cambian por sí solas los porcentajes institucionales ni crean una ponderación adicional.

## Jornadas y proyecto

- Las tres Jornadas actuales se encuentran únicamente en el paquete docente restringido; no aparecen en el repositorio de estudiantes ni en `myst.yml`.
- Los instrumentos históricos se conservan en el paquete docente.
- No se localizaron claves oficiales independientes. No se fabricaron respuestas oficiales.
- El Proyecto Integrador permanece activo y desarrolla problemas inversos, regularización, análisis de datos y validación.

## Conservación

Se mantiene una copia original en el espacio de trabajo y se preservan los archivos de origen en `_archivo/`. El material de cálculo vectorial se conserva como suplemento y el resto de los cuadernos se renumeró en el orden de las unidades del rediseño v4.
