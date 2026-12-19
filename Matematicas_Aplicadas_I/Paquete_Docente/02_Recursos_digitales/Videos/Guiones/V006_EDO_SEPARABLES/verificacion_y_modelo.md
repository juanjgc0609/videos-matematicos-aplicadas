# Modelo y verificación matemática — V006

## Ecuación y solución

Laboratorio 3: `T'=-0.35(T−22)`, `T(0)=80 °C`, `t_f=12` (unidad temporal no especificada). `T(t)=22+58e^(−0.35t)` y `T(12)=22.8697434556 °C`.

La solución de equilibrio `T(t)=T_a` debe mantenerse antes de dividir por `T−T_a`. La fórmula exponencial no estacionaria se obtiene bajo `T_0≠T_a`. El lado derecho es lineal/Lipschitz, por lo que el problema inicial tiene solución única.

## Euler explícito

| h | Error absoluto final (°C) | Error / exceso exacto final |
|---:|---:|---:|
| 2 | 0.827461 | 95.14 % |
| 1 | 0.539839 | 62.07 % |
| 0.5 | 0.296522 | 34.09 % |
| 0.25 | 0.154250 | 17.74 % |

El exceso exacto final es `T(12)−T_a≈0.869743 °C`; por eso el error de 0.82746 °C no es pequeño respecto del estado final aunque parezca pequeño frente a la caída inicial de 58 °C. Al reducir h a la mitad, las razones observadas entre errores son aproximadamente 1.53, 1.82 y 1.92, coherentes con el orden global uno de Euler explícito.

El factor para el exceso en cada paso es `1−hk`. Para esta ecuación, estabilidad lineal exige `0<hk<2`; acercamiento monótono desde arriba exige `0<hk≤1`. Los valores de laboratorio (`hk=0.7, 0.35, 0.175, 0.0875`) son monótonos.

## Ajuste exploratorio del Cuaderno 20

Ocho observaciones sintéticas, semilla 7; generadores `T0=85`, `k=0.32`, `Ta=22`, ruido normal `σ=0.8`. Cinco puntos ajustan tres parámetros; los tres tiempos siguientes se reservan para validación temporal. Ajustes reproducidos: `T0≈85.0984`, `k≈0.312665`, `Ta≈20.4282`; RMSE entrenamiento `≈0.2132 °C`, RMSE temporal reservado `≈1.3325 °C`; residuos de validación `≈+0.05, −0.95, −2.10 °C`. Es una demostración pequeña con potencial compensación de parámetros, no validación experimental robusta. Redondear en voz y pantalla.

## Conexión con V001

Solo si la tasa depende de t, Euler acumula rectángulos por la izquierda de esa tasa. En el enfriamiento, la tasa depende también de T, que se actualiza en cada paso; no presentar los dos problemas como idénticos.
