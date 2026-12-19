# Verificación y modelo — V020

## Experimentos reproducibles
- Datos de Cuaderno 11: semilla 14, `X~MVN([1,-1], [[2.5,1.6],[1.6,1.4]])`, 180 filas. Covarianza muestral≈`[[2.232091,1.468689],[1.468689,1.335673]]`; correlación≈.850597; eigenvalores≈[3.319441,.248324]; proporciones≈[.930398,.069602]; PC1≈[−.803706,−.595027] (signo arbitrario); error relativo Frobenius de rango 1≈.263822.
- Tras estandarizar, matriz de correlación: proporciones≈[.925299,.074701]. La estandarización cambia la geometría y no es automática.
- Validación sin fuga del Cuaderno 11: semilla 120, 240×4; split 144/48/48; escalador y PCA ajustados solo en entrenamiento; varianza explicada train en dos componentes≈[.389261,.272358].
- Mahalanobis y umbrales χ² requieren supuestos aproximadamente normales y estimación de covarianza fiable; no son reglas universales de descarte.

**Alcance:** los ejemplos y aserciones se reproducen en `verificacion_numerica/verificar_calculos.py`. Esto no equivale a ejecutar cada notebook completo ni a validar experimentalmente datos reales.


## Separación de experimentos
- Experimento A: 180×2, `rng=14`, usado para covarianza, correlación, componentes, reconstrucción y comparación centrado/estandarización.
- Experimento B: 240×4, `rng=120`, partición 144/48/48 con `random_state=12`; el pipeline se ajusta solo en entrenamiento. Sus cifras no se mezclan con las de A.
- Mahalanobis: el umbral χ² es aproximado bajo normalidad multivariada y covarianza bien estimada; no es universal ni automático.
