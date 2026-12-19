# Verificación del sistema — V025

Modelo del Cuaderno 14: `R′=0.1R−0.00002RF`, `F′=0.0001RF−0.04F`.
- Nulclinas: `R′=0` si `R=0` o `F=5000`; `F′=0` si `F=0` o `R=400`.
- Equilibrios: `(0,0)` y `(400,5000)`.
- Jacobiana en coexistencia: `[[0,−0.008],[0.5,0]]`; autovalores `±i√0.004≈±0.0632456i`.
- El punto de coexistencia no es hiperbólico. La clasificación de centro de la linealización no basta por sí sola; el Lotka–Volterra clásico posee una primera integral en el primer cuadrante, que explica órbitas cerradas alrededor del equilibrio.

Una función conservada posible es `H=δR−γ ln R+βF−α ln F`, con `α=.1`, `β=.00002`, `δ=.0001`, `γ=.04`, para `R,F>0`.
