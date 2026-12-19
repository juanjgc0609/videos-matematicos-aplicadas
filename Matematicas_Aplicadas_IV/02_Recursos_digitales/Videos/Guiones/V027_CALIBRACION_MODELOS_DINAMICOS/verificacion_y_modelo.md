# Verificación reproducible — V027

Modelo del Cuaderno 16: `x1′=−k12 x1`, `x2′=k12 x1−k2 x2`, `X(0)=(1,0)`. Datos sintéticos generados con semilla 2026, 51 tiempos entre 0 y 10, parámetros verdaderos `(0.45,0.18)` y ruido normal `σ=0.008` en ambos estados. Validación: índices múltiplos de cinco (muestra intercalada; no es extrapolación futura).

Reejecución con SciPy `solve_ivp` y `least_squares` en este entorno:
- parámetros estimados `(0.49600697, 0.18401616)`;
- RMSE entrenamiento `0.02042768`;
- RMSE validación `0.01797227`;
- valores singulares del Jacobiano `(8.810414,3.450828)`; condición local aproximada `2.55313`.

Los valores cambian con versiones y tolerancias; los supuestos, semilla y partición deben mostrarse. Si solo se observa `x1`, el parámetro `k2` no aparece en su ecuación y es estructuralmente no identificable con esas observaciones.
