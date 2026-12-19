# Verificación y modelo — V018

## Ejemplo reproducible
- `A=diag(1,.01)`, `x_true=[1,1]`, `η=[0,.005]`, `b=[1,.015]`. Inversión directa: `[1,1.5]`.
- Tikhonov con `L=I`: λ=.005 da `[.999975,1.2]`; λ=.02 da `[.999600,.3]`. La segunda elección ilustra sobre-regularización respecto del x conocido sintético.
- `L` y λ expresan supuestos; la mejor elección no puede decidirse con el residuo solamente. CG estándar requiere matriz SPD.

**Alcance:** los ejemplos y aserciones se reproducen en `verificacion_numerica/verificar_calculos.py`. Esto no equivale a ejecutar cada notebook completo ni a validar experimentalmente datos reales.


## Curva L reproducible para la escena 6

Esta curva es una visualización editorial calculada para el guion; el Cuaderno 9 explica el criterio, pero no genera estos pares como salida existente. Se usa `A=diag(1,0.01)`, `L=I`, `x_true=[1,1]`, `η=[0,0.005]`, `b=[1,0.015]` y nueve valores `λ=logspace(-4,0,9)`. La solución se calcula mediante `(AᵀA+λ²LᵀL)xλ=Aᵀb`. Los valores completos se almacenan en `verificacion_numerica/curva_l.csv` y se regeneran con `generar_curva_l.py`. La curva se dibuja en ejes log-log como `||Axλ−b||₂` frente a `||Lxλ||₂`. El codo es visual y orientativo; la escena no declara que determine λ de forma universal.
