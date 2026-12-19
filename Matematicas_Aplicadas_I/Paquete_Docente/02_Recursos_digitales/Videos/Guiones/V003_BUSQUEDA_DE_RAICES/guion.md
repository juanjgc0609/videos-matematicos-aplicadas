# V003 — Encontrar una raíz: cómo decide una calculadora

**Curso:** Matemáticas Aplicadas I  
**Unidad operativa del catálogo/RA:** 1; existe una tensión documentada con el mapa general de Manim que ubica ceros y ecuaciones no lineales en Unidad 2. No resolver aquí.  
**ID curricular:** `VID-MAI-U1-02`  
**Resultado de aprendizaje:** RA2  
**Material base:** Cuadernos 5, 15 y 16; contraste con la calibración lineal del Laboratorio 1.  
**Estado:** revisión de pares adicional adjudicada v1.5; pendiente de aprobación editorial.

> Solo los párrafos bajo **Narración** se pronuncian. No pronunciar el número de unidad. Las direcciones y notas de fidelidad no forman parte de la voz.

## Pregunta central e intención narrativa

Una calculadora puede encontrar una raíz sin que el usuario escriba una fórmula simbólica para cada caso. ¿Qué hace para llegar a ella y qué puede salir mal? El episodio utiliza `x³−x−1=0` como problema de referencia del Cuaderno 08, no como ejemplo de una ecuación imposible de resolver por fórmulas. Compara existencia, bisección, punto fijo, Newton, secante y Brent, poniendo el foco en las hipótesis, los fallos y el costo de las evaluaciones.

## Guion por escenas

### Escena 1 — ¿Cómo encuentra una calculadora ese número?

**Narración**

Escribes una ecuación en una calculadora y, después de un instante, aparece una raíz con varios decimales. ¿De dónde salió ese número? ¿La máquina probó valores al azar? ¿Dibujó la curva? ¿O construyó una secuencia de aproximaciones cada vez mejor?

En el video anterior, la iteración de Herón nos llevó a la raíz cuadrada de dos. Era un caso particular de Newton. Ahora usemos una ecuación distinta, `x³−x−1=0`, para comparar varias estrategias y descubrir por qué algunas necesitan una garantía y otras dependen mucho del punto de partida.

**Dirección visual**

Abrir con una pantalla de calculadora que recibe la ecuación y devuelve `1.3247…`; congelar el número antes de mostrar el algoritmo. Recuperar la iteración de Herón de V002 y transformarla en una curva cúbica. Una única ecuación se mantiene durante el episodio.

**Fidelidad**: el cúbico tiene una fórmula algebraica cerrada (Cardano); no afirmar que sea imposible despejar. Se utiliza como problema de referencia para comparar algoritmos numéricos generales y condiciones de convergencia.

### Escena 2 — Una raíz es un cero

**Narración**

Resolver la ecuación significa encontrar un valor de x que haga que la función valga cero. Para nuestro ejemplo, definimos `f(x)=x³−x−1`. La raíz es el punto donde la curva corta el eje horizontal.

La calculadora no necesita dibujar toda la curva para ejecutar un método, pero la gráfica nos permite ver qué estamos buscando: un número que hace desaparecer el residuo de la ecuación. El objetivo no es producir decimales por producirlos; es encontrar un cero con una tolerancia y una justificación.

**Dirección visual**

Transformar la ecuación en la curva `f(x)`. La línea `y=0` aparece como referencia y la intersección en torno a 1.3247 queda marcada. Mostrar residuo `|f(x)|` como distancia vertical al eje, sin equipararlo todavía con error verdadero.

**Fidelidad**: usar `f(x)=x³−x−1`. La raíz numérica es aproximadamente 1.3247179572. Distinguir residuo de error verdadero, enlazando con V002.

### Escena 3 — ¿Podemos garantizar que existe?

**Narración**

Miremos el intervalo entre uno y dos. En el extremo izquierdo, la función vale menos uno. En el derecho, vale cinco. Como la función es continua y cambia de signo, el teorema del valor intermedio garantiza que hay al menos una raíz dentro.

Eso todavía no demuestra que sea la única. Para este intervalo, la derivada es positiva en todos sus puntos: la función crece de manera estricta. Por eso no puede cruzar el eje más de una vez. Existencia y unicidad son preguntas distintas, y cada una necesita su argumento.

**Dirección visual**

Encerrar `[1,2]`, marcar `f(1)=-1` y `f(2)=5`; después recorrer la derivada `f'(x)=3x²−1` sobre el intervalo y mostrar que permanece positiva. No inferir unicidad únicamente del cambio de signo.

**Fidelidad**: continuidad y cambio de signo garantizan al menos una raíz; monotonía estricta en `[1,2]` justifica como máximo una raíz en ese intervalo.

### Escena 4 — Bisección: una garantía que se estrecha

**Narración**

El método de bisección empieza con un intervalo donde la función cambia de signo. Calcula el punto medio. Si el cambio de signo queda entre el extremo izquierdo y el punto medio, conserva esa mitad. Si queda entre el punto medio y el extremo derecho, conserva esa otra mitad. En ambos casos mantiene el subintervalo que todavía encierra una raíz.

Después repite. Cada paso reduce a la mitad la longitud del intervalo. No necesita una buena conjetura inicial dentro de ese intervalo: necesita continuidad y un cambio de signo en los extremos.

**Dirección visual**

Representar el intervalo como un pasillo que se estrecha. En cada iteración, mostrar los signos en los extremos y el signo del punto medio; iluminar únicamente el subintervalo con cambio de signo. El ancho se reduce por `2⁻ⁿ`.

**Fidelidad**: para ambas ramas se conserva el subintervalo con producto de signos negativo. No decir «la otra mitad» sin especificar la condición. Después de n iteraciones, el ancho es `(b−a)/2ⁿ`.

### Escena 5 — Punto fijo: dos ecuaciones equivalentes, dos destinos

**Narración**

Podemos reorganizar la misma ecuación para escribirla como `x=g(x)`. La solución será un punto donde la gráfica de g cruce la recta y=x. Pero una ecuación equivalente no garantiza que la iteración converja.

Para este problema, la transformación `g(x)=(x+1)^(1/3)` contrae las distancias dentro del intervalo entre uno y dos. Desde uno coma cinco, las iteraciones se acercan a la raíz y cumplen la tolerancia del cuaderno en catorce pasos.

Ahora probemos otra reorganización algebraicamente equivalente: `g(x)=x³−1`. Desde el mismo inicio, las iteraciones se disparan. La solución de la ecuación no cambió; cambió la regla que usamos para buscarla.

**Dirección visual**

Dos telarañas parten de `x₀=1.5` sobre el mismo gráfico `y=x`. En la primera, `g(x)=(x+1)^(1/3)` converge hacia el cruce. En la segunda, `g(x)=x³−1` sale rápidamente del encuadre; una etiqueta persistente dice «misma ecuación, distinta iteración». Mostrar el límite `|g'|<1` solo para la transformación contractiva.

**Fidelidad**: en `[1,2]`, `g([1,2])⊂[1,2]` y `|g'(x)|≤1/(3·2^(2/3))≈0.210<1`; eso da una condición suficiente de convergencia. La transformación `x³−1` tiene `|g'(r)|≈5.26>1` en la raíz y no es contractiva allí. No afirmar que toda transformación equivalente converge.

### Escena 6 — Newton: una tangente puede acertar… o fallar

**Narración**

Newton usa la pendiente local para proponer el siguiente valor. Desde una aproximación actual, dibuja la tangente a la curva y toma dónde esa recta corta el eje horizontal. Repite el proceso.

Con el inicio uno coma cinco, nuestro ejemplo llega a la raíz en cinco iteraciones con la tolerancia usada en el cuaderno. Si empezamos en cero coma cinco, tarda veintiuna. Y si colocamos el punto inicial donde la derivada se hace cero, la tangente es horizontal y la fórmula de Newton no puede dividir por esa pendiente. El método no es una máquina infalible; su rapidez depende de la función y del inicio.

**Dirección visual**

Primero construir tangentes sucesivas desde `x₀=1.5`. Luego desplazar el punto a `x₀=1/√3`, donde `f'(x₀)=0`; la tangente queda horizontal y el siguiente paso no está definido. En una nota secundaria, indicar que desde `x₀=0.5` este ejemplo tarda 21 iteraciones, frente a cinco desde 1.5.

**Fidelidad**: `x_(n+1)=x_n−f(x_n)/f'(x_n)`. En `x₀=1/√3`, `f'(x₀)=0` exactamente; el código del cuaderno detiene la rutina. La cuenta de cinco iteraciones depende de tolerancias y de la implementación. No convertir un fallo concreto en afirmación de que Newton siempre falla.

### Escena 7 — Secante y Brent: reducir el costo sin perder el contexto

**Narración**

La secante evita calcular una derivada explícita. En lugar de una tangente, usa la recta que pasa por dos aproximaciones anteriores. Puede avanzar rápido, pero no conserva por sí sola la misma garantía de un intervalo con cambio de signo.

Brent combina pasos de bisección con aproximaciones por secante e interpolación cuadrática inversa. Cuando se trabaja con un intervalo válido, utiliza pasos rápidos si son seguros y regresa a bisección cuando hace falta conservar el encierro. No es simplemente «el método más rápido»: es una estrategia híbrida que intenta equilibrar rapidez y robustez.

**Dirección visual**

Panel izquierdo: la secante une dos aproximaciones y propone el siguiente corte con el eje. Panel derecho: Brent alterna una propuesta interpolada con el intervalo de seguridad; cuando la propuesta deja de ser adecuada, el encierro vuelve a dominar. No usar podios ni medallas.

**Fidelidad**: secante no requiere `f'` explícita. Brent para raíces combina bisección, secante e interpolación cuadrática inversa bajo salvaguardas. No confundirlo con el Brent acotado de minimización de V005.

### Escena 8 — Contar pasos no es contar todo el trabajo

**Narración**

Comparemos una ejecución concreta con la tolerancia del cuaderno. Bisección necesitó treinta y cuatro iteraciones y treinta y seis evaluaciones de la función. El punto fijo necesitó catorce iteraciones de su regla. Brent necesitó ocho iteraciones y nueve evaluaciones; secante, también ocho y nueve. Newton necesitó cinco iteraciones, pero evaluó tanto la función como su derivada, diez llamadas en total.

Esos conteos no son un ranking universal. Cambian con el punto inicial, la tolerancia, la función y la implementación. Además, una evaluación de la derivada puede costar más que una evaluación de la función. Elegir un método exige considerar la información disponible y el tipo de garantía que necesitamos.

**Dirección visual**

Tabla comparativa minimalista: bisección 34 iteraciones / 36 llamadas a f; punto fijo 14 iteraciones de g (no comparar su coste interno directamente con las llamadas a f); Brent 8 / 9; secante 8 / 9; Newton 5 iteraciones / 10 evaluaciones combinadas de f y f'. Separar visualmente `f`, `g` y `f'`. Mantener la tolerancia en el encabezado y poner «una ejecución; no ranking universal» como rótulo.

**Fidelidad**: resultados de `scipy.optimize.root_scalar` para `f=x³−x−1`, bracket `(1,2)`, `x0=1`, `x1=2`, `x0=1.5`, `xtol=1e-10`, versión SciPy 1.17.0 del entorno de verificación: bisección 34 iteraciones/36 llamadas; Brent 8/9; secante 8/9; Newton 5/10 (incluye evaluaciones de función y derivada). Las cifras no son propiedades universales de los métodos.

### Escena 9 — La raíz no explica por sí sola el problema

**Narración**

La iteración de Herón del episodio anterior era Newton aplicado a `x²−2`. Aquí hemos utilizado la misma idea para una ecuación distinta y hemos visto también sus límites. La bisección ofrece un encierro; el punto fijo exige una transformación adecuada; Newton aprovecha derivadas; secante evita calcularlas; Brent combina pasos interpolados con una salvaguarda.

En el Laboratorio 1, la calibración lineal se puede invertir directamente y no necesita todos estos métodos. Eso también es una buena decisión matemática: no usar un algoritmo más complejo cuando una solución sencilla basta. Buscar un cero es encontrar una respuesta; comprender el modelo, el intervalo y el error es lo que permite confiar en ella.

**Dirección visual**

Reunir los cinco métodos como rutas distintas hacia el mismo cero. Recuperar luego la recta de calibración lineal del Laboratorio 1 y resolverla por despeje, como contraste. Terminar con la curva cúbica, el intervalo y la tolerancia visibles.

**Fidelidad**: la calibración del Laboratorio 1 es lineal; su estimación para `V=1.30 V` se reporta con precisión coherente como `34.9 ± 0.6 °C`, donde `0.6 °C` es solo la incertidumbre de lectura propagada. No afirmar que ese laboratorio requiere un solucionador no lineal. No cambiar la adscripción curricular operativa ni el ID legado.

## Cierre editorial

La apertura se apoya en una pregunta de computación numérica, no en un sensor que se resuelve linealmente. El cúbico es un caso matemático de referencia y no una afirmación de que carezca de solución algebraica cerrada. Los conteos son de una ejecución concreta y no forman un ranking.
