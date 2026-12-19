# Claves docentes y criterios de calificación — Matemáticas Aplicadas I

**Documento de uso docente. No distribuir en el repositorio de estudiantes.**  
Curso 11354-CFT · tres Jornadas · 2 horas cada una · 50 puntos por Jornada.

Las respuestas que siguen son soluciones de referencia. Se aceptan métodos equivalentes matemáticamente correctos. La puntuación se asigna por el razonamiento, el uso de hipótesis y la interpretación, no solo por obtener una cifra.

---

# Jornada 1. Sucesiones, series y métodos de aproximación

## Tarea A. Una sucesión que aproxima una raíz (15 puntos)

**1. Interpretación de Newton (4 pts).** La ecuación buscada es $x^2-3=0$. Aplicando Newton a $g(x)=x^2-3$, se obtiene

$$x_{k+1}=x_k-\frac{x_k^2-3}{2x_k}=\frac12\left(x_k+\frac{3}{x_k}\right),$$

siempre que $x_k\ne0$. La sucesión se define mediante una regla que usa la aproximación actual para producir la siguiente. Si converge a un límite $L\ne0$, por continuidad de la regla, $L=\tfrac12(L+3/L)$ y por tanto $L^2=3$. Como se parte de $x_0>0$ y la actualización conserva positividad, el límite relevante es $+\sqrt3$.

**2. Iteración adicional y rapidez (4 pts).**

$$x_4=\tfrac12\left(1.732050810015+\frac{3}{1.732050810015}\right)\approx1.732050807568877.$$

El error frente a $\sqrt3$ es del orden de $10^{-15}$, limitado ya por la precisión de representación de la computadora. Para una raíz simple, con función suficientemente suave y una semilla suficientemente cercana, Newton tiene convergencia cuadrática: aproximadamente, el error nuevo es proporcional al cuadrado del error anterior. La condición es local; no garantiza que cualquier semilla llegue a la raíz.

**3. La tabla no prueba convergencia global (4 pts).** La tabla muestra el comportamiento para una sola semilla. No demuestra un resultado para cualquier $x_0$. Por ejemplo, $x_0=0$ no está permitido porque la actualización divide por cero. Si $x_0<0$, la sucesión conserva signo negativo y puede aproximar $-\sqrt3$, no $+\sqrt3$. En otros problemas, Newton puede divergir, oscilar o abandonar la región de interés.

**4. Sucesiones y algoritmos iterativos (3 pts).** Muchos algoritmos producen una sucesión $x_0,x_1,\ldots$ de aproximaciones. La convergencia significa que los términos se acercan a un límite que resuelve el problema bajo las hipótesis correspondientes. Un criterio de parada busca decidir cuándo la aproximación es suficientemente buena; debe distinguirse el cambio entre iterados, el residuo y el error verdadero.

## Tarea B. Una serie como algoritmo (15 puntos)

**1. Primeros seis términos (4 pts).**

$$S_5=1+\frac12+\frac14+\frac18+\frac1{16}+\frac1{32}=1.96875.$$

Una suma parcial suma un número finito de términos de una serie. Como el índice va de $k=0$ a $k=5$, hay seis términos.

**2. Resto y primer término omitido (4 pts).**

$$2-S_5=2-1.96875=0.03125=\frac1{32}.$$

El primer término omitido corresponde a $k=6$ y vale $1/64$. El resto completo es la cola geométrica

$$\sum_{k=6}^{\infty}\left(\frac12\right)^k=\frac{(1/2)^6}{1-1/2}=\frac1{32}.$$

**3. Convergencia de la serie (4 pts).** Una serie $\sum a_k$ se define mediante la sucesión de sumas parciales $S_n=\sum_{k=0}^{n}a_k$. La serie converge cuando esa sucesión tiene un límite finito. En este caso,

$$S_n=\sum_{k=0}^{n}\left(\frac12\right)^k=2\left(1-\left(\frac12\right)^{n+1}\right)\longrightarrow2.$$

**4. Método numérico como sucesión (3 pts).** Respuestas válidas incluyen bisección, Newton, punto fijo, interpolación sucesiva o Euler. Debe identificarse una secuencia de aproximaciones y un criterio de parada pertinente. En bisección puede detenerse cuando la mitad de la longitud del intervalo es menor que la tolerancia; en Newton se suele controlar el cambio de iterados y/o el residuo, sin confundirlos con el error verdadero.

## Tarea C. ¿Qué raíz puede garantizar el algoritmo? (20 puntos)

**1. Existencia (4 pts).** $f(x)=x^3-x-1$ es un polinomio y por tanto continua. $f(1)=-1$ y $f(2)=5$, de modo que hay un cambio de signo. Por el teorema del valor intermedio existe al menos una raíz en $(1,2)$.

**2. Bisección y cota (5 pts).** El algoritmo conserva el subintervalo cuyos extremos mantienen signos opuestos; por continuidad, ese subintervalo sigue conteniendo al menos una raíz. Tras cinco iteraciones, la longitud es

$$\frac{2-1}{2^5}=\frac1{32}=0.03125.$$

El intervalo dado $[1.3125,1.34375]$ tiene esa longitud. Si se toma su punto medio $m=1.328125$, el error frente a una raíz contenida en él satisface

$$|m-r|\leq\frac{1}{64}=0.015625.$$

La cota es una garantía superior, no el error exacto.

**3. Brent (4 pts).** Brent combina pasos de interpolación (secante/interpolación cuadrática inversa) con salvaguardas de bisección. Cuando la interpolación propone un paso no seguro, vuelve a una reducción que conserva el intervalo con cambio de signo. Por eso puede acelerar la convergencia sin abandonar el encierro garantizado.

**4. Newton no es siempre superior (4 pts).** La convergencia cuadrática es local. Newton requiere una semilla adecuada y una derivada utilizable. Puede divergir, oscilar, producir pasos demasiado grandes o fallar si la derivada se anula o es muy pequeña. La rapidez observada cerca de la raíz no constituye garantía global.

**5. Recomendación (3 pts).** Si se exige robustez y no existe una buena semilla, conviene iniciar con un intervalo verificado que presente cambio de signo y usar bisección; Brent suele ser una elección práctica porque mantiene el encierro y a menudo acelera el proceso. Si no puede establecerse un intervalo de cambio de signo, primero debe explorarse la función y justificar otro procedimiento; no se debe atribuir garantía a Brent sin ese requisito.

---

# Jornada 2. Derivación numérica, sensibilidad y optimización

## Tarea A. Una derivada obtenida numéricamente (15 puntos)

**1. Efecto de reducir $h$ (4 pts).** En la tabla, el error baja aproximadamente por un factor de cien cuando $h$ se divide por diez. En el rango mostrado domina el error de truncamiento de orden cuadrático de la diferencia centrada, por lo que reducir el paso mejora la aproximación.

**2. Orden de error (4 pts).** Los cocientes son $9.0005\times10^{-4}/9.0050\times10^{-6}\approx99.95$ y $9.0050\times10^{-6}/9.0050\times10^{-8}\approx100$. Como $10^2=100$, el comportamiento es consistente con $E(h)=O(h^2)$.

**3. Richardson (4 pts).** Para una diferencia centrada, $D(h)=f'(x)+Ch^2+O(h^4)$. Al combinar pasos $h$ y $h/2$,

$$D_R=\frac{4D(h/2)-D(h)}{3},$$

se cancela el término dominante $Ch^2$. Si las observaciones contienen ruido, las diferencias dividen por $h$ o $2h$ y pueden amplificar el ruido; la cancelación del error de truncamiento no elimina el error de medición.

**4. Por qué no elegir el menor $h$ (3 pts).** Para $h$ demasiado pequeño, el redondeo, la cancelación y el ruido pueden dominar. La elección debe equilibrar error de truncamiento, error de redondeo y calidad de datos.

## Tarea B. Leer una iteración de Newton (15 puntos)

**1. Actualización (4 pts).** Para $f(x)=x^2-2$, $f'(x)=2x$:

$$x_{k+1}=x_k-\frac{x_k^2-2}{2x_k}=\frac12\left(x_k+\frac2{x_k}\right).$$

**2. Estabilización (4 pts).** Los iterados se acercan a $\sqrt2\approx1.41421356237$. El criterio $|x_{k+1}-x_k|<\mathrm{tol}$ indica que dos aproximaciones sucesivas son cercanas. Es un criterio computable de estancamiento o convergencia práctica, pero por sí solo no demuestra que el error verdadero sea menor que `tol`.

**3. Diferencia entre iterados y error verdadero (4 pts).** $|x_{k+1}-x_k|$ compara dos valores generados por el método; $|x_k-r|$ requiere la raíz exacta o una cota. Una sucesión puede cambiar muy poco y estar lejos de la solución (por ejemplo, cerca de un punto donde la actualización se estanca). Es recomendable combinar cambio de iterados con residuo y, cuando sea posible, una cota de error.

**4. Falla posible (3 pts).** Semilla $x_0=0$ (división por cero), derivada pequeña, semilla lejos de la raíz, iteración que diverge u oscilación. Basta describir una situación con claridad.

## Tarea C. Optimización y tamaño de paso (20 puntos)

**1. Actualización (5 pts).** Como $f'(x)=4x$, el descenso de gradiente produce

$$x_{k+1}=x_k-\alpha4x_k=(1-4\alpha)x_k.$$

Con $\alpha=0.2$, el factor es $0.2$, por lo que $5\to1\to0.2\to0.04$. La función disminuye y los iterados se acercan a su mínimo en $x=0$.

**2. Intervalo de paso (5 pts).** Para que $x_k\to0$ desde cualquier $x_0$, se requiere

$$|1-4\alpha|<1\quad\Longleftrightarrow\quad0<\alpha<\frac12.$$

**3. Fuera del intervalo (4 pts).** Si $\alpha=1/2$, el factor es $-1$: se alterna entre $x_0$ y $-x_0$ sin converger (salvo $x_0=0$). Si $\alpha>1/2$ o $\alpha<0$, el factor tiene módulo mayor que uno y los iterados se alejan; si $\alpha=0$, no se actualiza el punto inicial.

**4. Gradiente frente a sección áurea (3 pts).** Descenso de gradiente usa derivada y dirección local de descenso; la sección áurea no necesita derivada, pero requiere un intervalo que encierre un mínimo de una función unimodal. Sus hipótesis y costos son distintos.

**5. Interpretar el modelo (3 pts).** Un mínimo numérico solo tiene sentido respecto del dominio y las restricciones del problema. Es necesario comprobar que el resultado es factible, que corresponde al objetivo formulado y que no es un artefacto de una mala escala o de parámetros inadecuados.

---

# Jornada 3. Cuadratura, calibración y ecuaciones diferenciales

## Tarea A. ¿Qué regla de cuadratura elegir? (15 puntos)

**1. Error mínimo en esta prueba (3 pts).** El valor exacto es $e-1\approx1.7182818285$. Errores absolutos aproximados:

| Método | Error absoluto |
|---|---:|
| Punto medio | $1.11816\times10^{-3}$ |
| Trapecio | $2.23676\times10^{-3}$ |
| Simpson | $2.32624\times10^{-6}$ |
| Gauss–Legendre (2 nodos) | $3.85450\times10^{-4}$ |

Simpson es el más preciso para este caso y esta partición; no debe generalizarse a cualquier función o presupuesto de evaluaciones.

**2. Simpson y orden (4 pts).** La regla compuesta de Simpson usa pares de subintervalos, por lo que el número $n$ de subintervalos debe ser par. Para una función suficientemente suave (por ejemplo, con cuarta derivada continua), el error global compuesto es de orden $O(h^4)$.

**3. Gauss–Legendre y datos medidos (4 pts).** Gauss–Legendre elige nodos y pesos específicos que no coinciden, en general, con una malla fija de mediciones. Si solo se tienen muestras ya tomadas en posiciones prefijadas, quizá no se disponga del valor de la función en los nodos gaussianos; se necesitaría interpolar o usar una regla que aproveche la malla. Si la función puede evaluarse libremente, Gauss puede ser muy eficiente.

**4. Cuadratura adaptativa (4 pts).** Estima el error local y subdivide más donde la función cambia rápido o la aproximación es menos precisa. Concentra evaluaciones donde hacen falta y evita gastar el mismo esfuerzo en regiones suaves. Su resultado depende de una estimación de error y tolerancias; no debe presentarse como garantía absoluta sin hipótesis.

## Tarea B. Calibrar no es validar (15 puntos)

**1. Parámetros (4 pts).** En $y(t)=ae^{-kt}+c$, $a$ representa la amplitud inicial por encima del nivel asintótico, $k$ la tasa de decaimiento (unidad inversa del tiempo) y $c$ el nivel de equilibrio o desplazamiento asintótico.

**2. Norma residual (4 pts).** La norma $0.0221$ resume la discrepancia entre observaciones y predicciones de entrenamiento. No permite por sí sola asegurar que el modelo sea correcto, que los parámetros sean únicos, que el error sea pequeño en relación con la escala del dato o que prediga bien observaciones nuevas. Sin unidades, número de mediciones y escala de la variable, no debe calificarse de “pequeña” de forma absoluta.

**3. Identificabilidad (4 pts).** Un modelo es identificable si los datos y el modelo permiten distinguir los parámetros. Parámetros correlacionados, mediciones en un intervalo temporal estrecho, ruido o un diseño experimental poco informativo pueden producir combinaciones distintas con residuos parecidos. Un residuo pequeño no elimina esta ambigüedad.

**4. Validación (3 pts).** Reservar datos no usados en el ajuste y comparar predicciones con ellos; inspeccionar residuos frente al tiempo; repetir mediciones o ampliar el intervalo temporal; analizar sensibilidad/correlación de parámetros. Cualquier estrategia razonable y justificada recibe crédito.

## Tarea C. Método de Euler, error y estabilidad (20 puntos)

**1. Actualización y factor de amplificación (4 pts).** Para $y'=-0.8y$, Euler explícito es

$$y_{n+1}=y_n+h(-0.8y_n)=(1-0.8h)y_n.$$

Por tanto, cada paso multiplica el valor anterior por el factor $1-0.8h$.

**2. Orden empírico (4 pts).** Al dividir el paso a la mitad, los cocientes de error son aproximadamente

$$\frac{3.111702\times10^{-2}}{1.494051\times10^{-2}}\approx2.08,
\qquad
\frac{1.494051\times10^{-2}}{7.326530\times10^{-3}}\approx2.04.$$

Como $2^1=2$, el comportamiento observado es consistente con error global de primer orden, $O(h)$, esperado para Euler en una EDO suficientemente suave.

**3. Precisión no equivale a estabilidad (4 pts).** La reducción del error en esta tabla describe este problema y los pasos probados. La estabilidad analiza cómo se propagan perturbaciones o errores iterativos; una trayectoria puede parecer cercana para pocos pasos y aun así amplificar errores en otro régimen o con un paso mayor. Debe distinguirse la comparación con la solución exacta de la condición de estabilidad del método.

**4. Condición de estabilidad y caso límite (4 pts).** Para $y'=-ky$, con $k>0$, Euler produce

$$y_{n+1}=(1-kh)y_n.$$

La estabilidad asintótica requiere $|1-kh|<1$, por lo que

$$0<h<\frac{2}{k}.$$

En $h=2/k$, el factor es $-1$: los valores alternan de signo y mantienen la amplitud, de modo que no decaen asintóticamente. Para $h>2/k$, el módulo del factor es mayor que uno y las iteraciones crecen en magnitud.

**5. Euler escalar y extensión a sistemas (4 pts).** En I se estudia la actualización para una ecuación escalar, $y_{n+1}=y_n+h f(t_n,y_n)$, para comprender la aproximación local mediante la pendiente inicial. En cursos posteriores puede aplicarse la misma regla a un sistema vectorial, reemplazando $y$ por un vector de estados y $f$ por el campo vectorial correspondiente. La idea numérica es la misma, aunque la dimensión y el análisis se amplían.
---

## Reglas comunes de calificación

1. Si el estudiante obtiene una cifra correcta con procedimiento inválido, otorgar solo el puntaje correspondiente al cálculo, no a la justificación.
2. Si declara una condición de convergencia o estabilidad sin indicar el supuesto del que depende, descontar el componente de hipótesis.
3. Aceptar notación equivalente si define las variables y mantiene consistencia.
4. No exigir demostraciones abstractas largas: basta una justificación breve y pertinente que conecte hipótesis, regla matemática y conclusión.
5. Las tres Jornadas son evaluaciones escritas sin computador. El estudiante interpreta salidas de código ya calculadas; no debe exigirse ejecución de código durante la prueba.
