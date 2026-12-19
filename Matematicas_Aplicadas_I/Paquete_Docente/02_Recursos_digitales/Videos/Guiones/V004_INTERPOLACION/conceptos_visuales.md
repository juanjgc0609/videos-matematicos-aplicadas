# Dirección visual y conceptos de animación — V004

## Arco visual

El episodio parte de siete datos aislados. Primero construye un polinomio único; luego muestra que incluso un interpolante exacto en los nodos puede oscilar violentamente entre ellos. La revelación de Runge conduce a dos remedios que no deben mezclarse: mover los nodos (Chebyshev-Lobatto) o cambiar la familia de funciones (splines). El cierre separa interpolación, ajuste y extrapolación.

## Secuencia vigente

1. **El dato que falta:** siete puntos académicos; dejar vacía la consulta V=2.5. No mostrar curva al inicio.
2. **Unicidad con una restricción:** mostrar varias curvas candidatas; después restringir a polinomios de grado ≤6 y dejar uno.
3. **Lagrange:** activar una función base por vez; `L_i(x_j)=δ_ij`; sumar contribuciones.
4. **Runge:** misma función sintética, 11 y luego 21 nodos equiespaciados. Mantener una escala y un panel separado para el error.
5. **Mover nodos:** animar la transformación de puntos equiespaciados a Chebyshev-Lobatto. Contador de error para n=11 y 21; valores muestreados según `chebpts2`.
6. **Splines y condiciones de borde:** construir polinomios cúbicos por tramos con continuidad C²; contrastar not-a-knot del cuaderno con natural. En x=2.5 mostrar 5.04252 frente a 5.04865; Lagrange da 5.04033. Esto evidencia que la condición de borde cambia la curva entre nodos.
7. **Diferencia de modelos no es error:** comparar Lagrange y not-a-knot en 4.5, sin presentar ninguno como verdad.
8. **Extrapolar:** viajar fuera de [0,6] hasta x=7.5 y −0.5 y revelar la separación de las tres curvas.
9. **Interpolar frente a ajustar:** comparar una curva que pasa por todos los datos con un ajuste que admite residuos; no declarar la curva verdadera.
10. **Cierre:** tres decisiones separadas: nodos, familia y dominio de uso.

## Datos de referencia que debe generar el mismo script

- Runge `f(x)=1/(1+25x²)`, `[-1,1]`; malla uniforme de 200001 puntos.
- Equiespaciados: máximo muestreado ≈1.91566 (n=11), ≈59.82231 (n=21).
- Chebyshev-Lobatto con `numpy.polynomial.chebyshev.chebpts2`: ≈0.13220 (n=11), ≈0.01774 (n=21).
- En x=2.5: Lagrange≈5.040332, not-a-knot≈5.042522, natural≈5.048654.
- Los resultados de la tabla son ejercicio académico; salida y unidades no especificadas.

## Tecnología y controles

Manim es suficiente; Blender no aporta una dimensión necesaria. La migración de nodos debe estar construida desde la definición de Chebyshev-Lobatto y no como redistribución arbitraria. Diferenciar máximos muestreados de cotas analíticas. No interpretar la diferencia entre interpolantes como error real.
