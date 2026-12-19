# V003 — Encontrar una raíz: cómo decide una calculadora

**Curso:** Matemáticas Aplicadas I · **Unidad:** 1 · **ID curricular:** `VID-MAI-U1-02` · **Cuaderno:** 8.

> Solo los párrafos bajo **Narración** se pronuncian.

## Escena 1 — ¿Qué significa encontrar una raíz?

**Narración**

Una calculadora recibe una ecuación y devuelve un número con varios decimales. Ese número es una aproximación a una raíz: un valor que hace que la función se acerque a cero. Para confiar en él, necesitamos saber cómo se obtuvo y qué error puede tener.

Usaremos la función `f(x)=x³−x−1` como ejemplo. Buscamos un valor de x para el que `f(x)=0`.

**Dirección visual:** Mostrar la gráfica y marcar la intersección aproximada con el eje horizontal. Diferenciar residuo de error verdadero.

## Escena 2 — Bisección conserva un intervalo

**Narración**

En el intervalo de uno a dos, la función cambia de signo. Como es continua, el teorema del valor intermedio garantiza que allí hay al menos una raíz. Bisección calcula el punto medio y conserva la mitad cuyos extremos todavía tienen signos opuestos.

Cada paso reduce a la mitad la longitud del intervalo. Así obtenemos una garantía sencilla sobre dónde está la raíz, siempre que se mantengan las condiciones iniciales.

**Dirección visual:** Repetir el corte del intervalo y mostrar los signos en los extremos. Tras n pasos, el ancho es el ancho inicial dividido por `2ⁿ`.

## Escena 3 — Secante usa dos aproximaciones

**Narración**

La secante toma dos aproximaciones y traza la recta que pasa por los puntos correspondientes de la función. El corte de esa recta con el eje horizontal propone el siguiente valor. El método no necesita una derivada explícita y puede avanzar con rapidez, aunque no conserva por sí solo un intervalo que encierre la raíz.

**Dirección visual:** Unir los dos últimos puntos sobre la curva y animar la nueva intersección con el eje. Mostrar las aproximaciones sucesivas y el residuo.

## Escena 4 — Brent combina rapidez y resguardo

**Narración**

Brent combina bisección con pasos de secante e interpolación. Cuando una propuesta interpolada es adecuada, puede avanzar más rápido; si no, vuelve a un paso que conserva el intervalo. Por eso resulta útil cuando tenemos un intervalo válido y queremos equilibrar rapidez con una salvaguarda.

**Dirección visual:** Alternar propuestas interpoladas y reducción por bisección. Mantener visible el intervalo de resguardo; no presentar un ranking universal.

## Escena 5 — Elegir según la información disponible

**Narración**

Bisección ofrece un encierro claro. La secante utiliza dos evaluaciones previas para proponer el siguiente paso. Brent combina estrategias dentro de un intervalo válido. La elección depende de los datos, las garantías que necesitamos y el costo de cada evaluación.

En este curso empezamos por estos métodos porque trabajan con valores de la función. Más adelante, después de estudiar la derivada, podremos analizar métodos que también usan información sobre la pendiente.

**Dirección visual:** Resumir entradas y garantías de cada método; cerrar con el intervalo, la aproximación y la tolerancia.

## Notas de fidelidad

- La continuidad y el cambio de signo garantizan al menos una raíz, no necesariamente unicidad.
- La secante no requiere derivadas explícitas y no mantiene siempre un intervalo de encierro.
- Brent para raíces combina bisección, secante e interpolación cuadrática inversa con salvaguardas.
- No incluir Newton ni criterios basados en derivadas: se estudian en Unidad 2.
