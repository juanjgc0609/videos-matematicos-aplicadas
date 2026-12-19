# Verificación matemática y modelos — V011

## Modelos y resultados que aparecen en el guion

- **Escena 01:** f=4(x−1)²+(y+1)². f(2.8,1.7)=20.25. α=.12: x₁=(1.072,1.052), f=4.23144. α=.28: x₁=(−1.232,.188), f=21.33864.
  - Límite o hipótesis: Ejemplo exacto del Cuaderno 7. Ambos pasos parten del mismo punto y utilizan el mismo gradiente inicial.
- **Escena 02:** p_k=−∇f(x_k); D_uf=∇f·u, ||u||=1.
  - Límite o hipótesis: El gradiente define máximo crecimiento local; no garantiza que cualquier paso finito reduzca la función.
- **Escena 03:** x_(k+1)=x_k−α_k∇f(x_k).
  - Límite o hipótesis: No sugerir que existe un único α óptimo para cualquier función o punto. El ejemplo numérico de escena 1 muestra una instancia concreta.
- **Escena 04:** f(x+αp)≤f(x)+cα∇f(x)ᵀp, 0<c<1, p=−∇f(x).
  - Límite o hipótesis: Armijo requiere una dirección de descenso, con ∇fᵀp<0. No fijar c o factor de reducción como universal del curso si la implementación no los especifica.
- **Escena 05:** H_f(x*) simétrico. Definido positivo: mínimo local estricto; definido negativo: máximo local estricto; indefinido: punto silla.
  - Límite o hipótesis: Criterio local para funciones C². No afirmar mínimo global sin convexidad u otro argumento global.
- **Escena 06:** f(x+s)≈f(x)+∇fᵀs+½sᵀHs; Hs=−∇f.
  - Límite o hipótesis: Este es Newton para minimizar una función escalar; no confundir con Newton para resolver F(x)=0, que usa el Jacobiano del sistema.
- **Escena 07:** f(x,y)=100(y−x²)²+(1−x)²; BFGS aproxima la matriz Hessiana inversa a partir de diferencias de gradientes y desplazamientos.
  - Límite o hipótesis: Rosenbrock del Cuaderno 8. No mostrar cifras de iteraciones como ranking sin fijar tolerancias e implementaciones.
- **Escena 08:** g(x,y)=x+y−1=0. En el óptimo regular: ∇f=λ∇g. Para f=x²+y²: (2x,2y)=λ(1,1) y x+y=1 ⇒ (x*,y*)=(0.5,0.5), λ=1.
  - Límite o hipótesis: Ejemplo geométrico ilustrativo. La condición exige regularidad ∇g≠0 y es necesaria para candidatos interiores regulares, no una garantía automática de mínimo global.
- **Escena 09:** Minimizar (x−2)²+(y−1)², sujeto a x+y=1, x≥0, y≥0. Solución (1,0). KKT: factibilidad primal/dual, estacionariedad y complementariedad.
  - Límite o hipótesis: Ejemplo de SLSQP en Cuaderno 8. KKT requiere hipótesis de regularidad; en problemas convexos las condiciones adecuadas pueden certificar optimalidad global.
- **Escena 10:** Descenso: x_{k+1}=x_k−α_k∇f. Lagrange: ∇f=λ∇g. KKT para desigualdades.
  - Límite o hipótesis: No presentar algoritmo como certificación de un óptimo global. Separar salida computacional de argumento matemático.

## Estado de verificación

Los cálculos consignados se reproducen mediante `../verificacion_numerica/verificar_calculos_maii_v2.py` desde la raíz del paquete. Esta comprobación numérica independiente no equivale a ejecutar los once notebooks completos ni a compilar el sitio MyST.
