# Verificación matemática y modelos — V013

## Modelos y resultados que aparecen en el guion

- **Escena 01:** N^d celdas con N divisiones por coordenada y dimensión d.
  - Límite o hipótesis: Ejemplo de costo combinatorio de una cuadratura tensorial uniforme; otras cuadraturas pueden explotar estructura y no comparten exactamente ese costo.
- **Escena 02:** I=∫_[0,1]^d f(u)du=E[f(U)], U~Unif([0,1]^d); Î_N=(1/N)Σᵢ f(Uᵢ).
  - Límite o hipótesis: La equivalencia se muestra para el cubo unidad y muestreo uniforme. Para otros dominios/distribuciones aparece una transformación o ponderación.
- **Escena 03:** SE(Î_N)≈s/√N; escala típica O(N⁻¹/²).
  - Límite o hipótesis: La aproximación del error estándar requiere varianza finita y condiciones de muestreo apropiadas. No confundir error estándar con error absoluto verdadero.
- **Escena 04:** I=(e−1)²≈2.95249244. Semilla 2026, N=100000: MC≈2.94436504; SE≈0.00386189.
  - Límite o hipótesis: Una sola corrida reproducible; el error absoluto observado es ≈0.0081274. No usar el valor exacto como si fuese parte del algoritmo.
- **Escena 05:** ∫_D f(x)dx=∫_[0,1]^d f(T(u))|det DT(u)|du, para una parametrización adecuada.
  - Límite o hipótesis: La transformación debe cubrir el dominio con las hipótesis necesarias; no basta con deformar puntos sin corregir escala.
- **Escena 06:** Puntos pseudoaleatorios frente a secuencia de baja discrepancia; igual N, dominio e integrando.
  - Límite o hipótesis: Sobol no debe llamarse simplemente “más uniforme en todo caso”; la ventaja depende de regularidad, dimensión, transformación y función.
- **Escena 07:** I=(1−e⁻¹)^6≈0.063796887676. Semilla 2026, N=65536: MC≈0.064272643892; SE≈0.000195741530; Sobol scrambled≈0.063797103868.
  - Límite o hipótesis: No tratar el SE de MC como intervalo formal del resultado Sobol. Una sola corrida Sobol no proporciona por sí sola una estimación convencional de incertidumbre.
- **Escena 08:** p(x,y)=x+y, 0≤x,y≤1; p_X(x)=x+1/2; p_Y(y)=y+1/2; E[X]=E[Y]=7/12.
  - Límite o hipótesis: La densidad integra uno. No confundir este ejemplo probabilístico con la matriz de covarianza del Cuaderno 2.
- **Escena 09:** Comparar costo, regularidad, dimensión, error y presupuesto de evaluaciones.
  - Límite o hipótesis: No dar una regla universal por dimensión sin considerar integrando y dominio.

## Estado de verificación

Los cálculos consignados se reproducen mediante `../verificacion_numerica/verificar_calculos_maii_v2.py` desde la raíz del paquete. Esta comprobación numérica independiente no equivale a ejecutar los once notebooks completos ni a compilar el sitio MyST.
