# V002 — ¿Cuándo podemos confiar en una aproximación?

**Curso:** Matemáticas Aplicadas I  
**Unidad:** 1  
**ID curricular:** `VID-MAI-U1-01`  
**Resultado de aprendizaje:** RA1  
**Material base:** Cuadernos 3 y 15; conexión conceptual con Laboratorio 1.  
**Estado:** revisión de pares adicional adjudicada v1.5; pendiente de aprobación editorial.

> Solo los párrafos bajo **Narración** se pronuncian. Las direcciones visuales, ecuaciones y notas de fidelidad no se leen. No fijar tiempos de escena antes de revisar el texto y construir posteriormente el animatic.

## Pregunta central e intención narrativa

Una computadora produce aproximaciones sucesivas a √2. ¿Cuándo podemos detenerla y confiar en el resultado? El episodio sigue un único objeto —la iteración de Herón— para introducir sucesión, límite y criterio ε–N. El descubrimiento central es que un residuo pequeño puede corresponder a errores verdaderos muy distintos según el problema. Una serie geométrica muestra después cómo una acumulación también puede acompañarse de una cota de resto. El cierre distingue precisión numérica de variabilidad de los datos.

## Guion por escenas

### Escena 1 — La máquina se acerca, pero ¿cuándo se detiene?

**Narración**

Una computadora intenta calcular la raíz cuadrada de dos. Empieza con uno. La primera corrección da uno coma cinco. La siguiente, uno coma cuatro uno seis seis seis… Después, uno coma cuatro uno cuatro dos uno seis… Los números parecen estabilizarse con rapidez.

Pero imagina que eres quien debe utilizar el resultado. ¿En qué momento detienes el cálculo? ¿Cuando aparecen diez decimales? ¿Cuando dos resultados consecutivos casi no cambian? ¿O cuando tienes una razón matemática para afirmar que el error ya es suficientemente pequeño?

Vamos a seguir esta aproximación hasta encontrar una respuesta.

**Dirección visual**

Pantalla oscura; cada iteración de Herón aparece como un nuevo valor sobre una regla numérica. No mostrar √2 con todos sus dígitos desde el comienzo. El movimiento de las cifras se ralentiza, pero el botón «detener» permanece sin pulsar.

**Fidelidad**: usar `x_(n+1)=0.5(x_n+2/x_n)`, `x_0=1`. Valores redondeados solo como rótulos; conservar precisión interna.

### Escena 2 — Una lista de aproximaciones

**Narración**

Lo que produce el algoritmo es una sucesión: una lista ordenada de términos, cada uno identificado por un índice. Aquí, el índice cuenta las correcciones que ha realizado la máquina.

La sucesión no es una curva continua. Son puntos: el valor inicial, la primera corrección, la segunda y las siguientes. Para saber si el procedimiento se acerca a una respuesta, no basta con mirar unos pocos puntos: necesitamos describir qué ocurre con todos los términos suficientemente avanzados.

**Dirección visual**

Los valores de Herón se convierten en puntos discretos indexados. Una cámara lateral sigue la lista y luego se aleja para mostrar que no hay una línea continua entre los índices. Mantener √2 oculto como referencia tenue hasta la siguiente escena.

**Fidelidad**: distinguir sucesión discreta de trayectoria continua. No afirmar que una cantidad finita de términos demuestra convergencia.

### Escena 3 — ¿Qué significa estar suficientemente cerca?

**Narración**

Decir que una sucesión converge a un límite L significa que podemos fijar cualquier tolerancia positiva, por pequeña que sea, y existe un índice a partir del cual todos los términos quedan a menos de esa distancia del límite.

La palabra decisiva es «todos». No basta con encontrar una aproximación muy cercana si después el algoritmo se aleja. La garantía dice que, una vez superado cierto índice, ningún término posterior sale de la banda que elegimos.

Apliquémoslo a nuestra raíz cuadrada de dos. Si pedimos una tolerancia de una cienmilésima, la tercera corrección ya queda dentro de la banda. Como esta iteración genera aproximaciones superiores que decrecen hacia √2, todos los términos posteriores permanecen dentro.

**Dirección visual**

Mostrar la banda `(√2−ε,√2+ε)` y hacerla estrecharse hasta `ε=10⁻⁵`. Los puntos de Herón aparecen uno a uno: `x₀=1`, `x₁=1.5`, `x₂≈1.41667`, `x₃≈1.41421569`. Marcar `N=2` y el primer índice posterior `n=3`; iluminar todos los términos que siguen.


\forall\varepsilon>0,\ \exists N:\ n>N\Rightarrow |x_n-\sqrt2|<\varepsilon

**Fidelidad**: para `ε=10⁻⁵`, `|x₂−√2|≈2.4531×10⁻³` no cumple, mientras `|x₃−√2|≈2.1239×10⁻⁶` sí cumple. La monotonía decreciente de las aproximaciones desde `x₁` y su cota inferior √2 justifican que los términos posteriores permanezcan dentro. Con la convención estricta `n>N`, puede elegirse `N=2`.

### Escena 4 — Un residuo pequeño no siempre significa un error pequeño

**Narración**

Ahora viene una trampa. Para comprobar una raíz, muchas veces evaluamos cuánto falta para que la ecuación sea cero. A esa cantidad la llamamos residuo. Pero el residuo no es automáticamente el error verdadero de la aproximación.

Comparemos dos problemas con exactamente el mismo residuo: una milmillonésima. Para `x²−2=0`, elegimos la aproximación positiva que deja ese residuo; su distancia real a √2 es de aproximadamente tres coma cinco por diez a la menos diez. Pero para `(x−1)³=0`, el valor `x=1,001` produce la misma milmillonésima de residuo y todavía está a una milésima de la raíz.

El residuo es idéntico; el segundo error verdadero es casi dos coma ocho millones de veces mayor. La razón está en la forma de cada función cerca de su raíz: una función suficientemente inclinada permite relacionar residuo y distancia, mientras que una función muy plana puede esconder un error considerable.

**Dirección visual**

Dos paneles con el mismo rótulo `|f(x)|=10⁻⁹`. En el primero, `f(x)=x²−2` y `x=√(2+10⁻⁹)`: la distancia real a √2 es ≈3.54×10⁻¹⁰. En el segundo, `g(x)=(x−1)³` y `x=1.001`: la distancia real a 1 es 10⁻³. Utilizar escalas separadas claramente rotuladas y una comparación final que indique que el segundo error es casi 2.83 millones de veces mayor.

**Fidelidad**: ambos residuos son `10⁻⁹` (salvo redondeo de coma flotante). Para `x=√(2+10⁻⁹)`, `|x−√2|≈3.5355×10⁻¹⁰`; para `x=1.001`, `|(x−1)^3|=10⁻⁹` y `|x−1|=10⁻³`. La relación residuo-error depende del comportamiento local de la función y de su condicionamiento; no afirmar que el residuo carezca siempre de utilidad.

### Escena 5 — Una serie también tiene una cola que podemos medir

**Narración**

Hasta ahora hemos seguido una lista de aproximaciones. Hay otra pregunta parecida: ¿qué ocurre cuando acumulamos infinitos aportes?

Considera uno más un tercio más un noveno y así sucesivamente. Aquí cada término es exactamente un tercio del anterior. Las sumas parciales forman una nueva sucesión y se acercan a tres medios. Después de nueve términos, la parte que falta es menor que una diezmilésima.

Pero cuidado: que los términos de una serie tiendan a cero es necesario, no suficiente. La serie armónica suma uno, más un medio, más un tercio, más un cuarto… Sus términos se hacen pequeños y, aun así, la suma crece sin límite.

No basta con que cada aporte disminuya. Importa cómo disminuye.

**Dirección visual**

Bloques geométricos de razón 1/3 se agregan a una barra de acumulación que se aproxima a 3/2. Una cola residual queda visible. En un segundo momento, mostrar la serie armónica con bloques decrecientes que siguen acumulándose sin alcanzar una cota. Evitar que las dos demostraciones compitan: primero completar la geométrica, luego contraste breve con la armónica.

**Fidelidad**: `Σ_(k=0)^∞(1/3)^k=3/2`; `S_8` contiene nueve términos y `R_8=1/(2·3^8)≈0.00007621<0.0001`. La razón geométrica constante `1/3` permite la fórmula exacta. La serie armónica `Σ 1/n` diverge aunque `1/n→0`. No decir que «ser decreciente» garantiza convergencia.

### Escena 6 — La rapidez de convergencia también importa

**Narración**

Regresemos a √2. Las aproximaciones no solo se acercan: cada corrección utiliza la anterior para reducir el error con una rapidez extraordinaria. En este caso, una vez cerca de la raíz, el error siguiente es aproximadamente proporcional al cuadrado del error actual. Por eso la cantidad de cifras correctas puede crecer de golpe.

Esa es la convergencia cuadrática de la iteración de Herón, que es un caso particular del método de Newton. No significa que cualquier iteración sea así de rápida ni que cualquier punto inicial funcione.

En el siguiente video veremos cómo la misma idea de Newton se utiliza para encontrar raíces de otras ecuaciones.

**Dirección visual**

Mostrar la secuencia de errores en escala logarítmica: aproximadamente `4.14×10⁻¹`, `8.58×10⁻²`, `2.45×10⁻³`, `2.12×10⁻⁶`, `1.59×10⁻¹²`. Los dígitos correctos se fijan progresivamente. Conectar la recurrencia de Herón con la fórmula general de Newton que aparecerá en V003.

**Fidelidad**: el orden cuadrático es local y corresponde a esta iteración aplicada a √2. No presentar la velocidad como garantía global para cualquier semilla o función.

### Escena 7 — Detenerse no convierte los datos en exactos

**Narración**

Entonces, ¿cuándo podemos detener la máquina? Cuando el criterio de error que necesitamos está respaldado por una garantía apropiada, no simplemente cuando la pantalla muestra muchos decimales.

Y hay una última distinción. En el Laboratorio 1, la calibración utiliza mediciones con dispersión. El cálculo puede converger con gran precisión y, aun así, los datos pueden variar. Mejorar la aproximación numérica no elimina el ruido de una medición ni convierte un modelo en una descripción perfecta del fenómeno.

La confianza depende del cálculo, de los datos y de las hipótesis que conectan ambos.

**Dirección visual**

Volver a la pantalla inicial: la sucesión se detiene al cumplir la tolerancia. Al lado, mostrar una nube sintética de mediciones de calibración alrededor de la recta ajustada. Mantenerlos como dos objetos distintos: banda de error numérico para √2 y dispersión de mediciones para calibración.

**Fidelidad**: no mezclar residuo y error verdadero con variabilidad de datos. La dispersión de calibración es sintética; no introducir aquí desarrollos extensos de condicionamiento o estabilidad que pertenecen al Cuaderno 07.

## Cierre editorial

El episodio permanece en siete escenas y usa √2 como objeto persistente. La serie geométrica es un bloque de transferencia breve, no un segundo episodio. No se leen fórmulas algebraicas extensas en voz; los símbolos aparecen en pantalla y la voz explica su significado.
