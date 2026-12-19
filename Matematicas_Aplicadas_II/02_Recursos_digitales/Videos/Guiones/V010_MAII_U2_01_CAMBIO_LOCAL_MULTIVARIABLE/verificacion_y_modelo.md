# Verificación matemática y modelos — V010

## Modelos y resultados que aparecen en el guion

- **Escena 01:** Δz≈? con Δx y Δy pequeños.
  - Límite o hipótesis: Ejemplo geométrico conceptual; no presentar todavía una aproximación lineal como exacta.
- **Escena 02:** f=x²+2y²; f(1,1)=3; f_x=2x→2; f_y=4y→4 en (1,1).
  - Límite o hipótesis: Las otras variables se mantienen constantes al calcular cada parcial. Las pendientes son locales y dependen del punto.
- **Escena 03:** z≈3+2(x−1)+4(y−1)=2x+4y−3.
  - Límite o hipótesis: La aproximación lineal es local y requiere diferenciabilidad; no es una identidad global.
- **Escena 04:** ∇f=(f_x,f_y); D_uf=∇f·u. En (1,1), ∇f=(2,4); para u=(3/5,4/5), D_uf=4.4; ||∇f||=2√5.
  - Límite o hipótesis: u debe ser unitario para interpretar D_uf como tasa por unidad de distancia. El gradiente señala máximo crecimiento, no descenso.
- **Escena 05:** f(a+h)=f(a)+∇f(a)·h+o(||h||).
  - Límite o hipótesis: La continuidad de parciales en una vecindad es suficiente, no necesaria, para diferenciabilidad. No afirmar que parciales existentes bastan.
- **Escena 06:** F(x₁,x₂)=(x₁²+e^{x₂}, x₁x₂+sin x₁); J_F=[[2x₁,e^{x₂}],[x₂+cos x₁,x₁]].
  - Límite o hipótesis: El Jacobiano tiene filas asociadas a componentes de salida y columnas a variables de entrada. No confundir con el determinante Jacobiano de cambio de variables de V012.
- **Escena 07:** g(x)=(x²,e^x), h(u,v)=u+2v; d(h∘g)/dx=[1,2]·[2x,e^x]ᵀ=2x+2e^x.
  - Límite o hipótesis: El ejemplo es escalar de salida y una entrada; la regla matricial generaliza esta composición.
- **Escena 08:** H_f=[[f_xx,f_xy],[f_yx,f_yy]]. Para f=x²+2y²: H=diag(2,4).
  - Límite o hipótesis: Para una función C², las derivadas mixtas coinciden bajo las hipótesis usuales; Hessiano simétrico. No concluir mínimo solo por “curvatura positiva” en un corte.
- **Escena 09:** F(u,v)=(u²+v²−1, u−v−0.2); J=[[2u,2v],[1,−1]]; J_F(x_k)s_k=−F(x_k); x_(k+1)=x_k+s_k.
  - Límite o hipótesis: Cuaderno 8. Para x0=(0.8,0.4), el método converge a la raíz (0.8,0.6) con el sistema del ejemplo. No confundir este algoritmo con Newton de optimización, que usa gradiente y Hessiano.
- **Escena 10:** Σ_y≈JΣ_xJᵀ. Ejemplo del cuaderno: μ=(2,3), Σ=[[.04,.01],[.01,.09]], J=[[1,2],[3,2]], Σ_y=[[.44,.56],[.56,.84]].
  - Límite o hipótesis: Propagación de primer orden; no asumir normalidad ni equivalencia entre elipse y región de confianza sin hipótesis adicionales.
- **Escena 11:** Primer orden: ∇f. Segundo orden: H_f. Aproximación: f(x+h)≈f(x)+∇fᵀh+½hᵀH_fh.
  - Límite o hipótesis: No introducir aún un algoritmo de minimización ni afirmar que el gradiente siempre lleva a un óptimo global.

## Estado de verificación

Los cálculos consignados se reproducen mediante `../verificacion_numerica/verificar_calculos_maii_v2.py` desde la raíz del paquete. Esta comprobación numérica independiente no equivale a ejecutar los once notebooks completos ni a compilar el sitio MyST.
