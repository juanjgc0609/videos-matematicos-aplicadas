# Verificación de estabilidad — V024

- Ecuación de referencia: `y′=−1000(y−cos t)−sin t`, `y(0)=0`. Solución exacta: `y(t)=cos t−e^(−1000t)`.
- Escalas aproximadas: `τ_fast=0.001`, `τ_slow=1`.
- Para Euler explícito en `y′=λy`, `R(z)=1+z`; sobre el eje real negativo la estabilidad estricta requiere `−2< hλ <0`. Con `λ=−1000`, `0<h<0.002`.
- En el Cuaderno 11 se comparan RK45, Radau y BDF con `rtol=1e−6`, `atol=1e−8`. `nfev`, `njev`, `nlu` y error cambian con versión y tolerancias; no se fijan cifras universales en la locución.
- Método de líneas: los autovalores negativos crecen en magnitud aproximadamente como `Δx⁻²` al refinar la malla espacial.
