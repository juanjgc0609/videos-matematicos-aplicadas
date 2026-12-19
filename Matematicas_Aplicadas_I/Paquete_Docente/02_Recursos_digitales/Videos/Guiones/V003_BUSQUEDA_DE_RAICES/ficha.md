# Ficha de episodio — V003

- **Título:** Encontrar una raíz: cómo decide una calculadora.
- **Unidad operativa de catálogo/RA:** 1; existe tensión documental con el mapa general Manim que menciona ceros/no linealidad en Unidad 2. No se cambia unidad ni ID aquí.
- **ID curricular:** `VID-MAI-U1-02` · **RA:** RA2.
- **Bloque:** existencia y unicidad, bisección, punto fijo, Newton, secante y Brent.
- **Material base:** Cuadernos 5, 15 y 16; contraste con la calibración lineal del Laboratorio 1.
- **Narrativa:** pregunta cómo calcula una calculadora una raíz; utiliza `x³−x−1` como benchmark general, enlaza Herón con Newton, muestra una reescritura de punto fijo convergente y otra divergente, y un fallo de Newton cuando `f'(x₀)=0`.
- **Escenas:** 9.
- **Duración estimada:** 887 palabras habladas en 9 escenas; 6:07 de locución a 145 ppm y aproximadamente 6:36 con una reserva editorial del 8 % para pausas. Es estimación de lectura, no timestamp ni duración de montaje.
- **Comparación:** en una ejecución documentada con SciPy 1.17.0 y `xtol=1e-10`, se reportan iteraciones y evaluaciones de función/derivada; no es un ranking universal.
- **Laboratorio 1:** la calibración es lineal y se puede invertir directamente. La estimación se expresa como `34.9 ± 0.6 °C`; no se inventa una necesidad de raíz no lineal para el laboratorio.
- **Límites:** el cúbico tiene solución algebraica cerrada por Cardano; no decir que no se puede resolver por fórmulas. Las cuentas dependen de tolerancia e implementación. La transformación `g(x)` debe satisfacer condiciones de convergencia para que punto fijo funcione.
- **Estado:** guion de trabajo v1.5; pendiente de aprobación editorial. Sin voz ni animación producidas.
