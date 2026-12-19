# Verificación numérica — V022

Problema de referencia del Cuaderno 5: `y′=−10y`, `y(0)=1`, `0≤t≤0.5`; solución exacta `e^(−5)=0.006737946999`.

| n | Heun | Error Heun | RK4 | Error RK4 |
|---:|---:|---:|---:|---:|
| 5 | 0.031250000 | 0.024512053 | 0.007415771 | 6.77824e−4 |
| 10 | 0.009094947 | 0.002357000 | 0.006764675 | 2.67285e−5 |
| 20 | 0.007174648 | 0.000436701 | 0.006739299 | 1.35164e−6 |
| 40 | 0.006835007 | 0.000097060 | 0.006738023 | 7.60790e−8 |
| 80 | 0.006760973 | 0.000023026 | 0.006737952 | 4.51308e−9 |

Los órdenes globales esperados son 2 y 4, bajo suficiente suavidad y en el régimen asintótico. La secuencia numérica respalda esa tendencia.
