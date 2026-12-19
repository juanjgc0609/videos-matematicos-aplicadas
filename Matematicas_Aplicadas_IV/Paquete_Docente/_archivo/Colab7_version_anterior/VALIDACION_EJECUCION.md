# Validación de Colab 7 — Matemáticas Aplicadas IV

Se ejecutaron las dos copias activas completas mediante `nbclient` en kernel Python:

- Copia estudiantil: 20/20 celdas procesadas; 2 celdas de código ejecutadas.
- Copia docente: 19/19 celdas procesadas; 2 celdas de código ejecutadas.

Correcciones integradas:
1. El ejercicio transcrítico ahora usa `x′=rx−x²`, con ramas `x*=0` y `x*=r` que se cruzan e intercambian estabilidad. En `r=0`, el campo es `x′=−x²`, no nulo para todo x; el equilibrio es semiestable en la recta real.
2. El simulador conserva su modelo separado de pitchfork `x′=μx−x³`, con potencial `W=x⁴/4−μx²/2`. La Colab identifica explícitamente que son bifurcaciones y modelos distintos.
3. En el problema rígido, la solución exacta de código se corrigió a `cos(t)−exp(−1000t)`, coherente con la ecuación diferencial y `y(0)=0`. Antes se comparaba erróneamente contra `cos(t)`, creando un error inicial artificial de 1.

Errores máximos obtenidos con RK45, Radau y BDF (rtol=1e−7, atol=1e−9):
- RK45: 5.317e−08
- Radau: 1.797e−06
- BDF: 1.672e−07

La celda ahora comprueba `sol.success` y `error < 3e−6` para cada método.
