# Modelo y verificación matemática — V002

## Hilo narrativo y materiales

El objeto persistente es la iteración de Herón para `√2`, tal como se desarrolla en el Cuaderno 3. La definición `ε–N` se aplica a esa misma sucesión; el ejemplo no se cambia a una sucesión racional aislada. La serie geométrica y la armónica aparecen como una transferencia breve desde sucesiones a sumas parciales. Los apartados amplios de condicionamiento y estabilidad se dejan fuera de la voz y permanecen en los cuadernos.

## Verificaciones

- Recurrencia de Herón: `x_(n+1)=0.5(x_n+2/x_n)`, `x_0=1`. Valores iniciales: `x_1=1.5`, `x_2≈1.41666667`, `x_3≈1.41421569`. Para `ε=10⁻⁵`, `x_2` queda fuera de la banda y `x_3` entra; desde ese índice, las aproximaciones decrecen y permanecen acotadas inferiormente por `√2`.
- Convergencia cuadrática local: el cociente `e_(n+1)/e_n²` se aproxima a `1/(2√2)≈0.353553` para esta iteración cerca de la raíz. No es garantía global para cualquier función o punto inicial.
- Residuo/error: `x=√(2+10⁻⁹)` produce residuo `|x²−2|=10⁻⁹` y error verdadero `≈3.5355×10⁻¹⁰`. Para `(x−1)³=0`, `x=1.001` produce el mismo residuo `10⁻⁹`, pero error verdadero `10⁻³`; la razón entre errores es `≈2.828×10⁶`. El residuo puede ser una medida útil, pero su relación con el error depende del comportamiento local y del condicionamiento.
- Serie geométrica: razón exacta `r=1/3`; `Σ_(k=0)^∞(1/3)^k=3/2`. `S_8` contiene nueve términos (`k=0,…,8`), y `R_8=1/(2·3⁸)≈7.6208×10⁻⁵<10⁻⁴`.
- Serie armónica: `1/n→0`, pero `Σ1/n` diverge. Por ello, que los términos tiendan a cero es condición necesaria, no suficiente, para la convergencia de una serie.

## Límites de interpretación

- La banda `ε` se aplica a la propia sucesión de Herón.
- No leer fórmulas algebraicas largas en voz; los símbolos aparecen en pantalla y la narración explica su significado.
- No confundir residuo, error verdadero y dispersión de mediciones.
- La nube de calibración que aparece al final es una ilustración sintética separada de la iteración de `√2`.
- Los valores de los ejemplos se recalculan en `verificacion_numerica/verificar_calculos.py`; esto verifica las expresiones y datos escritos, no la ejecución integral del notebook.
