# Validación técnica y editorial — Matemáticas Aplicadas III


> **Nota de alcance del cierre editorial (17 de diciembre de 2026):** los resultados de ejecución que figuran en este informe corresponden a las verificaciones realizadas en la versión previa registrada aquí. En este cierre se ajustaron cronogramas y consignas, pero no se volvieron a ejecutar todas las celdas. La comprobación global actual cubre estructura `nbformat` de 154 notebooks activos y sintaxis de 574 celdas Python (sin errores; una celda con magia IPython se omitió). No se certificó runtime posterior a las últimas ediciones ni compilación de MyST/Jupyter Book.

**Versión:** corregida y reorganizada según rediseño v4.  
**Fecha de ejecución:** 17 de diciembre de 2026 (hora local de Colombia).

## Inventario de la entrega

| Material | Cantidad | Ubicación |
|---|---:|---|
| Cuadernos troncales activos | 11 | `03_Experimentos_de_aprendizaje/Notebooks/Cuaderno_01` a `Cuaderno_11` |
| Material complementario | 1 | `03_Experimentos_de_aprendizaje/Notebooks/Material_complementario_...` |
| Entregas activas | 7 | `04_Evaluacion_de_resultados/Entregas/Entrega_01` a `Entrega_07` |
| Proyecto integrador | 1 | `04_Evaluacion_de_resultados/Proyecto/` |
| Jornadas actuales | 3 | Paquete docente restringido, no en repositorio público |
| Entregas fuente archivadas | 9 | `_archivo/Entregas_originales_9/` |

El paquete estudiantil contiene 20 notebooks (11 troncales + 1 complementario + 7 Entregas + 1 proyecto). De ellos, 19 tienen celdas de código y uno (proyecto) es documental.

## Validación estructural

- Los 20 notebooks estudiantiles pasan `nbformat.validate`.
- No hay identificadores de celda vacíos o duplicados en esos 20 archivos.
- Los tres instrumentos actuales del paquete docente pasan `nbformat.validate`.
- `myst.yml` es YAML válido.
- Sus 22 referencias `file:` son únicas y todas apuntan a archivos existentes.
- No hay referencias a Jornadas/JRP/JSP en el índice de estudiantes.
- Las referencias de logo apuntan al recurso local `ICESI_logo.png`.
- Las visualizaciones de los notebooks activos no dependen de applets GeoGebra remotos.
- `requirements.txt` incluye `scikit-learn`, utilizado por varios cuadernos y Entregas, además de NumPy, SciPy, SymPy, pandas y Matplotlib.

## Ejecución de notebooks

Se ejecutó cada notebook individualmente con `nbclient`, kernel `python3`, `allow_errors=False` y límites de tiempo por notebook. La verificación se hizo en procesos aislados para evitar que errores de cierre del administrador Jupyter en corridas largas se confundieran con errores de celdas.

| Grupo | Resultado | Celdas de código |
|---|---:|---:|
| 11 cuadernos troncales | 11/11 PASS | 61 |
| Material complementario | 1/1 PASS | 3 |
| 7 Entregas | 7/7 PASS | 9 |
| Proyecto integrador | 1/1 validación documental (sin código) | 0 |
| **Total estudiantil** | **20/20** | **73** |

Los tres instrumentos actuales de Jornada son documentos de evaluación escrita: se validó su estructura, texto y coherencia; no se ejecutan como laboratorios.

## Correcciones destacadas

- Se corrigió la convención de SciPy para LU en el Cuaderno 1: `A = P L U` y el uso coherente de la permutación.
- Se añadieron ejemplos explícitos de bases de los cuatro subespacios, rango–nulidad y ortogonalidad complementaria en el Cuaderno 2.
- Se incorporaron Gram–Schmidt modificado con reortogonalización y QR de Householder en el Cuaderno 3.
- Se sustituyeron applets remotos por gráficas locales donde eran parte necesaria del aprendizaje.
- Se ajustó el protocolo de datos para evitar fuga entre entrenamiento, validación y prueba.
- Se corrigió el ejemplo de Hilbert para distinguir residuo y error hacia delante.
- Se completó la explicación de SVD completa/económica/truncada y se acotó la resolución del ejemplo de compresión de imágenes para evitar consumo excesivo de memoria.
- Se añadieron gradiente residual y método de potencias inversas desplazadas en el cuaderno de algoritmos espectrales.
- Se reforzaron hipótesis de CG, diagnóstico de Jacobiana y validación PCA/Mahalanobis.
- Se corrigió la Jornada 3 para usar exactamente `||Ax-b||_2^2 + lambda^2 ||x||_2^2`; el resultado para el caso diagonal es aproximadamente `(0.9901, 0.9901)^T`, no el valor equivocado de la fuente.
- Se precisaron en Jornadas 1 y 2 las relaciones de ortogonalidad y rango algebraico frente a numérico.

## Límites de certificación

- No se compiló el sitio MyST/Jupyter Book: `myst`/`jupyter-book` no están instalados en este entorno.
- La renderización visual de widgets en Google Colab/Binder no puede certificarse mediante ejecución local `nbclient`.
- La distribución de 16 semanas es una propuesta editorial para aprobación del equipo docente.
- El paquete docente contiene instrumentos, pero no claves oficiales independientes, porque no se encontraron en el material fuente.
