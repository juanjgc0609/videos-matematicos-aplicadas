# Verificación matemática y modelos — V009

## Modelos y resultados que aparecen en el guion

- **Escena 01:** z=f(x,y), f:D⊂R²→R.
  - Límite o hipótesis: Ejemplo conceptual de un campo escalar. No afirmar que el modelo sea una medición térmica real.
- **Escena 02:** log(x−y): x>y. f(x,y)=sqrt(4−x²−y²): x²+y²≤4.
  - Límite o hipótesis: El dominio de la raíz incluye el borde donde la salida es cero. El del logaritmo excluye la recta x=y.
- **Escena 03:** z=sqrt(4−x²−y²), máximo z=2 en (0,0); z=0 cuando x²+y²=4.
  - Límite o hipótesis: No representar la semiesfera como volumen lleno ni extender la superficie fuera del disco.
- **Escena 04:** f(x,y)=c ⇒ x²+y²=4−c², 0≤c≤2.
  - Límite o hipótesis: Las curvas de nivel son conjuntos en el plano de entrada; no confundirlas con secciones verticales.
- **Escena 05:** F(x,y)=(-y,x); F·(x,y)=0.
  - Límite o hipótesis: Campo vectorial ilustrativo. El producto punto cero confirma ortogonalidad a los radios.
- **Escena 06:** f(x,y)=xy/(x²+y²), (x,y)≠(0,0). Por y=0: 0. Por y=x: 1/2.
  - Límite o hipótesis: Dos trayectorias con límites distintos prueban que el límite no existe. No definir arbitrariamente el valor en el origen.
- **Escena 07:** g(x,y)=x²y/(x⁴+y²). Ejes: 0. Por y=x²: 1/2.
  - Límite o hipótesis: La expresión se evalúa fuera del origen; las trayectorias demuestran no existencia del límite.
- **Escena 08:** z=f(x,y); cortes f(x,y₀), f(x₀,y); niveles f(x,y)=c.
  - Límite o hipótesis: Las vistas deben corresponder a la misma función, dominio, escalas y punto seleccionado.
- **Escena 09:** Preparación: dominio, superficie, curvas de nivel y punto de evaluación.
  - Límite o hipótesis: No adelantar las derivadas parciales ni llamar gradiente a las pendientes todavía.

## Estado de verificación

Los cálculos consignados se reproducen mediante `../verificacion_numerica/verificar_calculos_maii_v2.py` desde la raíz del paquete. Esta comprobación numérica independiente no equivale a ejecutar los once notebooks completos ni a compilar el sitio MyST.
