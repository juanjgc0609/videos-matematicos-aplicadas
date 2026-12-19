# Verificación de Lyapunov y bifurcaciones — V026

- Péndulo amortiguado del Cuaderno 15: `θ′=ω`, `ω′=−sinθ−cω`, `H=½ω²+1−cosθ`; sustituyendo, `Hdot=−cω²≤0`.
- Para el oscilador amortiguado `x′=v`, `v′=−x−cv`, `V=½(x²+v²)` y `Vdot=−c v²`. El conjunto `Vdot=0` es `v=0`; su mayor subconjunto invariante es el origen para `c>0`, lo que permite aplicar LaSalle.
- Oscilador conservativo del notebook: `x′=v`, `v′=−x`, `h=0.1`, `T=200`; comparar deriva RK4 con comportamiento del error de energía de Störmer–Verlet. Verlet es simpléctico, no conserva exactamente energía en cada paso.
- **Entrega 7 — bifurcación transcrítica:** `x′=rx−x²=x(r−x)`. Equilibrios `x*=0` y `x*=r`; `f′(0)=r`, `f′(r)=−r`, por lo que las ramas se cruzan e intercambian estabilidad. En `r=0`, `x′=−x²`: no hiperbólico y semiestable en la recta real (atrae desde la derecha y repele desde la izquierda). Para `r>0`, cerca de `x*=r`, `V=½(x−r)²` tiene `Vdot=−x(x−r)²≤0` en `x>0`; la conclusión es local y usa el dominio positivo.
- **Simulador — bifurcación pitchfork:** `x′=μx−x³=−W′(x)`, `W=x⁴/4−μx²/2`; `Wdot=−(μx−x³)²≤0`. Si `μ<0`, el origen es el único equilibrio y es estable; si `μ=0`, `x′=−x³` y el origen es no hiperbólico pero asintóticamente estable; si `μ>0`, el origen es inestable y `±√μ` son estables. No confundir el potencial de este modelo con una función Lyapunov del modelo transcrítico.

## Control de consistencia con Entrega 7

- Modelo transcrítico de la actividad: `x′=rx−x²`; no usar el logístico `rx(1−x)` como si sus dos ramas fijas `0` y `1` se cruzaran. El campo `rx(1−x)` se anula para todo x cuando r=0, por lo que no es el modelo de bifurcación transcrítica que se pretende ilustrar.
- Modelo pitchfork del simulador: `x′=μx−x³`; potencial `W=x⁴/4−μx²/2`. Se mantiene como un segundo ejemplo distinto.
- Problema rígido de Entrega 7: la referencia exacta implementada en código debe ser `cos(t)−exp(−1000t)`, coherente con `y′=−1000(y−cos t)−sin t`, `y(0)=0`. Comparar contra `cos(t)` solo produce un error inicial artificial igual a 1. La celda corregida verifica éxito del integrador y error máximo menor que `3e−6` con `rtol=1e−7`, `atol=1e−9`.
