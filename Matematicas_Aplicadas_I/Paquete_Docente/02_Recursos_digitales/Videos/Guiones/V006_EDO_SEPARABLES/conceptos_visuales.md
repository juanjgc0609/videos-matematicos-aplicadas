# Dirección visual y conceptos de animación — V006

## Arco visual

La primera escena hace una predicción absurda al prolongar linealmente la pendiente inicial. El espectador anticipa por qué la tasa debe depender del estado. La temperatura excedente `T−T_a` permanece como objeto visual desde el campo de pendientes hasta la solución exacta, Euler, estabilidad y ajuste sintético.

## Secuencia visual

1. Termómetro a 80 °C, ambiente a 22 °C; tangente inicial proyectada a t=12 da −163.6 °C. Rotular explícitamente «extrapolación lineal inválida».
2. La flecha de enfriamiento se acorta al acercarse al ambiente; introducir `T'=-k(T−T_a)`.
3. Campo de pendientes; distintas trayectorias; condición inicial (0,80); rama horizontal de equilibrio.
4. Mostrar la rama `T=T_a` antes de dividir por `T−T_a`; después integrar la rama no equilibrada.
5. Solución exacta `T(t)=22+58e^(−0.35t)` y punto en t=12: 22.869743 °C.
6. Euler como pasos sobre el mismo campo; barra del error absoluto frente al exceso final. El caso h=2 equivale a ≈95 % del exceso; h=.25 ≈18 %.
7. Gráfico log-log y pendiente uno para el orden global de Euler; mostrar cocientes de errores al partir h por la mitad.
8. Factor `1−hk` sobre el exceso: contracción monótona, alternancia amortiguada, amplificación. Separar los casos de laboratorio y diagnósticos.
9. Datos sintéticos: cinco de ajuste y tres tiempos posteriores de validación; revelar T_a estimada frente a la generadora y residuos +.05, −.95, −2.10 °C.

## Controles de fidelidad

- No asignar unidad física al tiempo si el laboratorio no la define.
- La extrapolación −163.6 °C es una contradicción hipotética bajo tasa constante, no una predicción del modelo.
- La separación requiere T≠T_a; conservar la solución de equilibrio.
- El Euler explícito es de orden global uno.
- La conexión con V001 solo aplica directamente al caso `y'=v(t)`; en enfriamiento la pendiente depende de T.
- El modelo es concentrado (un solo valor de temperatura); no mostrar gradientes espaciales.
- Cuaderno 20: datos sintéticos; no presentarlo como validación experimental.

## Tecnología

Manim basta para el campo, trayectorias, pasos, factores de estabilidad y ajuste. Una escena 3D térmica no aporta porque podría sugerir gradientes espaciales ausentes del modelo.
