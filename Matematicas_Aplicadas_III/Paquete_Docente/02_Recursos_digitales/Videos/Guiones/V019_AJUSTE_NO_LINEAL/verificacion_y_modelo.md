# Verificación y modelo — V019

## Experimentos reproducibles (dos conjuntos independientes)

**Experimento A — cinco observaciones:** ajuste e identificabilidad, no se usa para los costos del paso GN/LM.

**Experimento B — 35 observaciones:** comparación de un paso completo GN y pasos LM; no se usa para las cifras de identificabilidad del Experimento A.

## Ejemplos reproducibles
1. Cinco puntos: `t=[0,1,2,3,4]`, `y=[5,3.1,2,1.3,.9]`; modelo `a exp(-kt)+c`; ajuste `[a,k,c]≈[4.702738,.512038,.294305]`, norma residual≈.0221368; valores singulares de J≈[6.247545,1.373571,.299021], κ₂(J)≈20.89 para esta parametrización/escala. Esto no demuestra no identificabilidad severa; muestra sensibilidades desiguales.
2. Experimento de un paso del Cuaderno 10: semilla 13; `t=linspace(0,4,35)`, `y=2.4 exp(-.75t)+.35 + .04·N(0,1)`, punto inicial `[1.2,.25,.1]`. Costo inicial≈4.58812; paso GN completo≈52.9201; paso amortiguado μ=.1≈2.74403; μ=1≈.54453. Son pasos locales en esta realización, no una regla de que mayor μ siempre sea mejor. Ajuste final LM ≈[2.403887,.738314,.349615], costo≈.0335814.
- En `scipy.optimize.least_squares`, `method='lm'` no admite cotas y solo acepta `loss='linear'`; `trf` y `dogbox` permiten pérdidas robustas como Huber, además de restricciones compatibles. La elección debe corresponder al problema y a las hipótesis.

**Alcance:** los ejemplos y aserciones se reproducen en `verificacion_numerica/verificar_calculos.py`. Esto no equivale a ejecutar cada notebook completo ni a validar experimentalmente datos reales.
