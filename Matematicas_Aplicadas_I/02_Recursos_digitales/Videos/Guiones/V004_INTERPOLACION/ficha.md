# Ficha de episodio — V004

- **Título:** Interpolar: construir lo que falta entre los datos.
- **Unidad operativa de catálogo:** 1; la ausencia de una entrada explícita de interpolación en el mapa general Manim permanece como tensión documental.
- **ID curricular:** `VID-MAI-U1-03` · **RA:** RA2.
- **Bloque:** polinomio de Lagrange, fenómeno de Runge, nodos Chebyshev-Lobatto, splines cúbicos not-a-knot, condiciones de borde, interpolación frente a ajuste y extrapolación.
- **Material base:** Cuaderno 08; conexión conceptual con Laboratorio 1 para distinguir interpolación de ajuste.
- **Narrativa:** tabla académica de siete datos; unicidad del polinomio de grado ≤6; Runge como descubrimiento; comparación cuantitativa de nodos; spline como familia diferente; sensibilidad a condición de borde; extrapolación.
- **Escenas:** 10.
- **Duración estimada:** 915 palabras habladas en 10 escenas; 6:19 de locución a 145 ppm y aproximadamente 6:49 con una reserva editorial del 8 % para pausas. Es estimación de lectura, no timestamp ni duración de montaje.
- **Datos:** tabla del Cuaderno 08, ejercicio académico sin unidades para y. Función de Runge como experimento sintético. El laboratorio de calibración es otro conjunto sintético y no ejecuta Lagrange/splines.
- **Cifras:** máximos muestreados en una malla de 200001 puntos; con 21 nodos, el error baja de ≈59.8223 (equi-espaciados) a ≈0.0177378 (Chebyshev-Lobatto), según `chebpts2` del cuaderno. No son cotas analíticas.
- **Límites:** `CubicSpline` usa `not-a-knot` por defecto; natural aparece solo como contraste. Diferencia entre interpolantes no es error verdadero. Extrapolación no tiene valores verdaderos conocidos en la tabla.
- **Estado:** guion de trabajo v1.5; pendiente de aprobación editorial. Sin voz ni animación producidas.
