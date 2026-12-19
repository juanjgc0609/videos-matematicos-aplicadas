# Dirección visual y conceptos de animación — V003

## Arco conceptual

La primera imagen es una calculadora que devuelve una raíz y oculta el procedimiento. El episodio abre esa caja negra con una sola ecuación cúbica de referencia, `f(x)=x³−x−1`. No se afirma que el cúbico sea imposible de resolver por fórmulas; se utiliza para comparar algoritmos numéricos. El hilo vuelve a V002: la iteración de Herón era Newton aplicado a `x²−2`.

## Secuencia visual

1. **La caja negra:** resultado `1.3247…` en pantalla; revelar que detrás hay una regla iterativa y una tolerancia. Manim + tipografía cinética, no sensor 3D.
2. **Raíz y residuo:** curva cúbica, eje `y=0`, intersección y distancia vertical `|f(x)|`; no confundir residuo con error verdadero.
3. **Existencia y unicidad:** encerrar `[1,2]`, mostrar `f(1)=−1`, `f(2)=5` y después `f′(x)>0` en el intervalo.
4. **Bisección:** conservar solo el subintervalo con cambio de signo, iluminar el punto medio y dividir el ancho entre dos.
5. **Punto fijo:** dos telarañas desde `x₀=1.5` sobre `y=x`; la transformación `g₁=(x+1)^(1/3)` converge y `g₂=x³−1` diverge. La misma raíz no garantiza el mismo comportamiento iterativo.
6. **Newton:** cinco pasos desde `x₀=1.5`, veintiuno desde `x₀=.5`; luego colocar `x₀=1/√3`, donde `f′=0` y la rutina del cuaderno se detiene por su guarda numérica.
7. **Secante y Brent:** la secante usa dos aproximaciones; Brent para raíces combina bisección, secante e interpolación cuadrática inversa con salvaguardas. Mantener visible el intervalo válido.
8. **Costo de una ejecución:** tabla de métodos y evaluaciones con `xtol=10⁻¹⁰`, versión SciPy 1.17.0. Bisección 34 iteraciones/36 llamadas; punto fijo 14 iteraciones de su mapa; Brent 8/9; secante 8/9; Newton 5 iteraciones/10 evaluaciones combinadas de función y derivada. No comparar directamente coste interno de `f` y `g` ni crear un ranking.
9. **Volver a elegir:** recordar Herón como Newton para `x²−2`; contrastar con la calibración lineal del Laboratorio 1, que se resuelve por despeje. Mostrar `34.9±0.6 °C` y aclarar que `0.6 °C` solo propaga incertidumbre de lectura.

## Reglas de fidelidad

- El cúbico tiene solución algebraica cerrada por Cardano; presentarlo como benchmark numérico, no como «imposible de resolver».
- El cambio de signo y la continuidad garantizan existencia; la monotonía justifica unicidad en `[1,2]`.
- Punto fijo requiere una transformación adecuada; la contracción mostrada es condición suficiente, no necesaria.
- En Newton, `x₀=1/√3` da derivada nula; la implementación detiene la rutina cuando `|f′|<10⁻¹⁴`.
- Conteos de una ejecución específica, dependientes de tolerancia, inicio e implementación.
- Brent para raíces no se debe confundir con el método acotado de minimización de V005.
- No afirmar que el Laboratorio 1 necesita un solucionador de raíces no lineal: su calibración base es lineal.

## Tecnología

Manim basta para curvas, intervalos, telarañas, tangentes y tabla comparativa. Motion graphics 2D puede ordenar los criterios de elección. Blender no añade comprensión a este episodio.
