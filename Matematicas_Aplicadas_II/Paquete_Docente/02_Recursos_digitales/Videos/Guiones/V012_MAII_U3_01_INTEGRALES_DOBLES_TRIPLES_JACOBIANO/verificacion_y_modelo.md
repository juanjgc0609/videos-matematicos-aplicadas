# Verificación matemática y modelos — V012

## Modelos y resultados que aparecen en el guion

- **Escena 01:** ∬_R f(x,y)dA ≈ Σᵢⱼ f(xᵢ*,yⱼ*) ΔAᵢⱼ.
  - Límite o hipótesis: La integral doble puede representar volumen bajo una superficie o una cantidad distribuida; el significado de f y dA depende del modelo.
- **Escena 02:** R=[−1,1]×[0,1], f=x²+y². ∬_R f dA = ∫₀¹∫₋₁¹(x²+y²)dxdy=4/3.
  - Límite o hipótesis: Resultado exacto 4/3. No interpretar la suma finita como exacta; el punto de muestra influye en la aproximación.
- **Escena 03:** D={(x,y):0≤y≤x≤π/2}; ∬_D 1 dA=∫₀^{π/2}∫₀^x 1 dy dx=π²/8.
  - Límite o hipótesis: Integral de 1 = área de la región. Mantener el dominio cerrado y los límites no negativos.
- **Escena 04:** ∫₀^{π/2}∫₀^x 1 dy dx = ∫₀^{π/2}∫_y^{π/2}1 dx dy = π²/8.
  - Límite o hipótesis: Las dos expresiones corresponden a la misma región. Fubini requiere integrabilidad apropiada; no intercambiar límites sin reescribir el dominio.
- **Escena 05:** dA=r dr dθ; |J|=r. Área del disco radio 2: ∫₀^{2π}∫₀² r dr dθ=4π.
  - Límite o hipótesis: Polares con r≥0 y θ en [0,2π) para el disco. El valor absoluto del Jacobiano es r.
- **Escena 06:** ∭_V f(x,y,z)dV. Ejemplo de caja unidad: ∭_[0,1]^3 (x+2y+3z)² dV=61/6.
  - Límite o hipótesis: El valor 61/6 corresponde al integrando y dominio indicados. No atribuirle masa física sin densidad/unidades.
- **Escena 07:** Cilíndricas: dV=r dr dθ dz. Esféricas: dV=ρ² sinφ dρ dφ dθ, con φ desde +z.
  - Límite o hipótesis: Usar la convención estándar: φ polar desde eje z; θ azimutal en el plano xy. Si se usa otra convención, debe declararse.
- **Escena 08:** ∫_D f(x)dx=∫_{D*} f(T(u)) |det DT(u)| du, bajo hipótesis de transformación apropiadas.
  - Límite o hipótesis: T debe ser suficientemente regular e invertible en la región, salvo conjuntos de medida nula según el teorema utilizado. Usar valor absoluto.
- **Escena 09:** Decisión según geometría: cartesiano, polar, cilíndrico o esférico; orden de integración guiado por la región.
  - Límite o hipótesis: No ofrecer una regla mecánica universal; la decisión depende de dominio, integrando y objetivo.

## Estado de verificación

Los cálculos consignados se reproducen mediante `../verificacion_numerica/verificar_calculos_maii_v2.py` desde la raíz del paquete. Esta comprobación numérica independiente no equivale a ejecutar los once notebooks completos ni a compilar el sitio MyST.
