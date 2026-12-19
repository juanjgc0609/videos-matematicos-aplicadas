# Verificación matemática global — Matemáticas Aplicadas III

## Alcance
Los cálculos de los ejemplos que se presentan como reproducibles se vuelven a calcular en `verificacion_numerica/verificar_calculos.py`. Esto verifica consistencia aritmética de los modelos y parámetros declarados; no equivale a ejecutar las 11 celdas de los notebooks de principio a fin ni a validar un dataset experimental real.

## Comprobaciones principales
- V014: PLU 3×3, Hilbert 12, condición, residuo y error hacia delante.
- V015: rango y bases de los cuatro subespacios para la matriz 2×3.
- V016: ejemplo canónico corregido del Cuaderno 4: `A=[[1,1],[1,0],[1,-1]]`, `b=[2,-1,2]`; `x̂=[1,0]`, `p=[1,1,1]`, `r=b−p=[1,-2,1]`, `Aᵀr≈0`, `||r||²=RSS=6`. Se verifica el plano `C(A)⊂R³`, la perpendicularidad y la propiedad de mínima distancia frente a alternativas de parámetros. El ejemplo de validación del Cuaderno 5 se conserva por separado y reproduce los 80 datos sintéticos, semilla 77 y partición `random_state=12`.
- V017: valores propios de ejemplos simétricos y matriz tridiagonal del Cuaderno 8.
- V018: inversión y regularización Tikhonov para el ejemplo diagonal; curva L editorial reproducible con L=I, nueve valores λ y normas de residuo/solución.
- V019: experimento A de cinco puntos para ajuste/identificabilidad moderada y experimento B de 35 puntos para paso GN/LM, rotulados y verificados por separado. `κ₂(J)≈20.9` se trata como diagnóstico local dependiente de escala/parametrización, no como prueba de no-identificabilidad severa.
- V020: covarianza, correlación, eigenvalores, varianza explicada, PCA/SVD y partición de validación del Cuaderno 11; conjuntos 180×2 y 240×4 identificados como experimentos distintos.

La ejecución del script deja un registro reproducible en `verificacion_numerica/RESULTADOS_VERIFICACION.txt`.


## Verificaciones incorporadas en V2.2
- Proyección V016 compartida con el Cuaderno 4: `A=[[1,1],[1,0],[1,-1]]`, `b=[2,-1,2]`, `x̂=[1,0]`, `p=[1,1,1]`, `r=[1,-2,1]`, `Aᵀr≈0`, `||r||₂=√6`, `RSS=6`; el vector normal del plano es paralelo al residuo. Se comprueba la propiedad de mínimo contra varias alternativas de parámetros.
- Las tres representaciones se mantienen separadas: (1) el ajuste y los residuos verticales en el plano de datos `x-y`; (2) la proyección de `b` sobre `C(A)` en el espacio de observaciones `R³`; (3) las curvas de nivel del costo en el espacio de parámetros.
- Validación del Cuaderno 5: 80 datos sintéticos de `sin(1.4x)+ruido`, semilla 77, `random_state=12`, grados 1, 3 y 8; se escoge el grado 3 por el MSE de validación en esa realización y se evalúa test una sola vez.
- Curva L V018: nueve valores λ de 1e-4 a 1 con `A=diag(1,0.01)`, `L=I`, `b=[1,0.015]`; datos reproducibles en `verificacion_numerica/curva_l.csv`.
- V019: experimentos A y B separados; sensibilidad local moderada, sin afirmar no-identificabilidad severa.
