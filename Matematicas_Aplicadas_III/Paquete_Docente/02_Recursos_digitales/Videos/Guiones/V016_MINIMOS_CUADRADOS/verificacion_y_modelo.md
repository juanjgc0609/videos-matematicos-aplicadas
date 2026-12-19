# Verificación matemática — V016

## Ejemplo geométrico compartido con el Cuaderno 4

\[A=\begin{bmatrix}1&1\\1&0\\1&-1\end{bmatrix},\quad b=\begin{bmatrix}2\\-1\\2\end{bmatrix}.\]

- `A.T@A = diag(3,2)` y `A.T@b=(3,0)`.
- `x_hat=(1,0)`.
- `p=A@x_hat=(1,1,1)`.
- Con `r=b-p`, `r=(1,-2,1)`.
- `A.T@r=(0,0)`, así que el residuo es perpendicular al espacio columna.
- `||r||_2=sqrt(6)` y `RSS=||r||_2^2=6`. El vector normal del plano `C(A)` es paralelo a `r`; se verifica además la desigualdad de distancia para varias alternativas de parámetros. El vector normal del plano `C(A)` es paralelo a `r`; se verifica además la desigualdad de distancia para varias alternativas de parámetros. El vector normal del plano `C(A)` es paralelo a `r`; se verifica además la desigualdad de distancia para varias alternativas de parámetros. El vector normal del plano `C(A)` es paralelo a `r`; se verifica además la desigualdad de distancia para varias alternativas de parámetros.
- En la vista de datos, `x=(1,0,-1)`, `y=(2,-1,2)`, `y_hat=1`, residuos `(1,-2,1)`.

Comprobación adicional de optimalidad: para cualquier `q` de `C(A)`, la identidad de Pitágoras da `||b-q||²=||b-p||²+||p-q||²≥6`.

## Ejemplo sintético de validación (Cuaderno 5)

Se conservan los resultados de la realización con semilla 77 y `random_state=12`:
- Grado 1: MSE train/val/test `0.156876 / 0.151239 / 0.174894`.
- Grado 3: `0.014533 / 0.011702 / 0.020681`.
- Grado 8: `0.012434 / 0.013335 / 0.021765`.

La validación favorece el grado 3 en esa realización; no es una regla general. El script de verificación reproduce el conjunto de 80 observaciones de la celda final del Cuaderno 5, con semilla 77, partición `random_state=12` y separación entrenamiento/validación/prueba. El script de verificación reproduce el conjunto de 80 observaciones de la celda final del Cuaderno 5, con semilla 77, partición `random_state=12` y separación entrenamiento/validación/prueba. El script de verificación reproduce el conjunto de 80 observaciones de la celda final del Cuaderno 5, con semilla 77, partición `random_state=12` y separación entrenamiento/validación/prueba. El script de verificación reproduce el conjunto de 80 observaciones de la celda final del Cuaderno 5, con semilla 77, partición `random_state=12` y separación entrenamiento/validación/prueba.
