# V008 — Matrices que cuentan historias: covarianza, sistemas y cadenas de Markov

**Identificador curricular:** `VID-MAII-U1-02`  
**Curso:** Matemáticas Aplicadas II · Unidad 1  
**Cuadernos:** Cuaderno 3 — Datos, covarianza, sistemas lineales y cadenas de Markov<br>
**Laboratorio de preparación:** Laboratorio 1 — Transformaciones y Markov  
**Simulador asociado:** `simulador_markov.html`  
**Resultado de aprendizaje:** RA2

## Propósito conceptual
Distinguir tres papeles de las matrices: organizar datos, representar balances lineales y actualizar distribuciones de probabilidad; interpretar covarianza, correlación, residuos y estados estacionarios.

## Pregunta narrativa central
¿Cómo puede una misma notación matricial describir relaciones entre datos, resolver un balance y modelar la evolución probabilística de un sistema sin confundir esos significados?

## Criterio de narración
La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador deben abrir pausas reales de predicción en una etapa posterior de voz/edición; no se fijan segundos en esta fase. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

## Guion dialogado y dirección visual

### Escena 01. Tres sensores, seis equipos, una pregunta

**Intención narrativa:** Establecer un conjunto de datos único y una pregunta persistente.

**Narración:**

«Seis equipos registran temperatura, vibración y consumo. A primera vista tenemos dieciocho números. Pero la pregunta importante no es cuánto mide cada sensor por separado: es si las variables se mueven juntas. Cuando una temperatura aumenta, ¿también suele aumentar la vibración? ¿Y el consumo? Para responder necesitamos organizar las observaciones, distinguir lo que cambia por la escala y lo que realmente indica una asociación.»

**Dirección visual conceptual:**

Aparece una tabla de seis equipos con tres columnas. La tabla se transforma en una matriz X: filas = equipos, columnas = variables. Cada columna conserva su etiqueta y unidad. Un recorrido visual sigue una fila y luego una columna para que no se confundan observaciones y variables.

**Formulación matemática / datos:**

X=[[62,2.1,120],[65,2.8,135],[58,1.9,110],[71,4.0,160],[68,3.2,150],[60,2.2,118]].

**Fidelidad y límites:**

Datos sintéticos de ejercicio, no mediciones reales de una empresa. Unidades: °C, mm/s y kWh, según el ejemplo del material.

### Escena 02. Antes de comparar, centrar

**Intención narrativa:** Explicar el centrado como quitar el nivel medio de cada variable.

**Narración:**

«Las tres columnas viven en escalas muy distintas. Una temperatura ronda los sesenta grados; la vibración ronda dos o tres; el consumo está cerca de ciento treinta. Si queremos estudiar variación conjunta, primero separamos el nivel medio de cada variable. Restamos a cada observación la media de su columna. El resultado no dice que el equipo consuma cero o tenga temperatura cero: dice cuánto se aparta del promedio de esta muestra. Es importante distinguir trasladar una variable de cambiar sus unidades: restar una constante no altera la covarianza, pero multiplicar una columna por un factor sí cambia las covarianzas que la contienen.»

**Dirección visual conceptual:**

La tabla se desplaza a una gráfica de puntos por variable. Una línea horizontal marca la media de cada columna. Los puntos se trasladan verticalmente para mostrar desviaciones respecto de la media; las unidades originales permanecen indicadas. La matriz centrada aparece después de la operación, no antes.

**Formulación matemática / datos:**

X_c=X−1μᵀ; μ=(64, 2.7, 132.1667).

**Fidelidad y límites:**

Centrado por columna; no estandarizar todavía. La media muestral no es una constante física universal.

### Escena 03. La covarianza pregunta si dos variables se acompañan

**Intención narrativa:** Construir la matriz de covarianza y explicar unidades.

**Narración:**

«Ahora multiplicamos desviaciones de dos columnas y promediamos. Si suelen tener el mismo signo, la covarianza será positiva; si suelen tener signos opuestos, será negativa. En la diagonal aparece la varianza de cada variable. Fuera de ella aparecen las covarianzas. La matriz resume cómo varían juntas las columnas, pero sus números conservan las unidades de ambas variables multiplicadas. Por eso no conviene comparar directamente una covarianza temperatura–vibración con una covarianza temperatura–consumo.»

**Dirección visual conceptual:**

Se eligen dos columnas centradas. En cada fila se muestra el producto de desviaciones; productos positivos y negativos se acumulan y se promedian con n−1. Luego se llena una matriz simétrica; la diagonal se diferencia visualmente de los términos cruzados.

**Formulación matemática / datos:**

S=(X_cᵀX_c)/(n−1). S=[[24.4,3.84,96.6],[3.84,0.64,15.5],[96.6,15.5,388.1667]].

**Fidelidad y límites:**

Covarianza muestral con ddof=1. Las unidades de cada entrada son el producto de las unidades de sus dos variables.

### Escena 04. Correlación: la misma asociación en una escala común

**Intención narrativa:** Normalizar covarianza y evitar inferencia causal.

**Narración:**

«Para comparar asociaciones en una escala común, dividimos cada covarianza por el producto de las desviaciones estándar. Así obtenemos la correlación, que está entre menos uno y uno. En estos datos, temperatura y vibración tienen una correlación cercana a 0.972, y temperatura y consumo una cercana a 0.993. Son asociaciones lineales muy altas en esta pequeña muestra. Si cambiáramos grados Celsius por otra escala con un factor positivo, la covarianza cambiaría, pero la correlación se mantendría. Esa invariancia facilita comparar relaciones entre variables con escalas distintas. Aun así, seis filas no explican por qué ocurre la relación. Correlación no demuestra causalidad, y una muestra pequeña puede ocultar otros factores.»

**Dirección visual conceptual:**

Los mismos puntos se reescalan a una vista normalizada. Una nube ascendente se contrasta con el coeficiente r. Se resalta que las unidades desaparecen del valor de correlación, pero no aparece ninguna flecha causal entre variables.

**Formulación matemática / datos:**

R_ij=S_ij/(s_i s_j). r(T,vib)=0.9717; r(T,consumo)=0.9926.

**Fidelidad y límites:**

Valores reproducibles con la matriz sintética del Cuaderno 3. No inferir causalidad ni generalizar a población.

### Escena 05. Otra matriz: un balance que debe cerrarse

**Intención narrativa:** Introducir sistemas lineales como otro papel matricial, enlazado por interpretación.

**Narración:**

«Una matriz también puede representar un sistema de balances. Imagina tres cantidades desconocidas que deben satisfacer tres ecuaciones simultáneamente. Ya no estamos describiendo cómo varían dos sensores, sino buscando un estado que cumpla todas las restricciones. La solución exacta del sistema sirve como referencia; en sistemas mayores, podemos construir aproximaciones iterativas y vigilar cuánto incumplen todavía las ecuaciones.»

**Dirección visual conceptual:**

La tabla de datos se pliega en una red de tres ecuaciones, con nodos x1,x2,x3. La matriz de coeficientes se muestra como conexiones del balance. Se resuelve el ejemplo pequeño y se deja claro que no es el mismo X de las mediciones.

**Formulación matemática / datos:**

A=[[4,−1,0],[−1,4,−1],[0,−1,3]], b=(15,10,10)ᵀ, solución x=(5,5,5)ᵀ.

**Fidelidad y límites:**

Ejemplo algebraico de sistema lineal del material. No atribuir unidades físicas que no están definidas.

### Escena 06. Aproximar una solución y medir el residuo

**Intención narrativa:** Mostrar Jacobi/Gauss–Seidel, convergencia y condicionamiento sin convertirlo en clase de algoritmos.

**Narración:**

«En vez de resolver todo de una vez, un método iterativo genera una sucesión de aproximaciones. En Jacobi cada componente nueva usa los valores de la iteración anterior; Gauss–Seidel aprovecha inmediatamente los valores recién calculados. Pero una lista de números que parece estabilizarse no basta. Sustituimos la aproximación en el sistema original y calculamos el residuo. Si el residuo es pequeño, las ecuaciones se satisfacen aproximadamente; la sensibilidad de la solución frente a perturbaciones depende además del condicionamiento. Un sistema mal condicionado puede amplificar una pequeña perturbación de los datos y desplazar bastante la solución, incluso cuando el residuo calculado sea pequeño. En nuestro ejemplo la dominancia diagonal estricta ofrece una condición suficiente útil para la convergencia de Jacobi; no es una regla universal para cualquier matriz.»

**Dirección visual conceptual:**

Se ve una iteración por fila. Jacobi actualiza simultáneamente; Gauss–Seidel actualiza en secuencia y reutiliza componentes nuevas. Al final, un vector de flechas residuales se reduce. Una barra indica ||Ax−b||, sin confundirla con el error verdadero de x.

**Formulación matemática / datos:**

x^(k+1)=D⁻¹(b−(L+U)x^k) para Jacobi; r=b−Ax. Para el ejemplo, Jacobi desde 0: iteración 1=(3.75,2.5,3.3333); iteración 5≈(4.9734,4.9468,4.9646), ||r||₂≈0.1684.

**Fidelidad y límites:**

No presentar residuo pequeño como garantía universal de error pequeño si A está mal condicionada. La dominancia diagonal estricta del ejemplo da una condición suficiente útil para convergencia de Jacobi.

### Escena 07. Una matriz de transición no es un sistema de balance

**Intención narrativa:** Introducir cadenas de Markov con estados y probabilidades.

**Narración:**

«Ahora imaginemos que cada equipo puede estar en tres estados: funcionamiento normal, alerta o mantenimiento. En cada periodo puede cambiar de estado con ciertas probabilidades. La matriz ya no contiene coeficientes de un balance ni observaciones de sensores: contiene probabilidades de transición. Si el vector p describe la distribución actual entre estados, multiplicar por P produce la distribución del siguiente periodo. La hipótesis de Markov dice que, dentro del modelo, el próximo estado depende del estado actual, no de toda la historia anterior. En símbolos, conocer los estados previos no añade información una vez que conocemos el estado presente, según el supuesto del modelo. Esa es la propiedad de Markov: no significa que el sistema no tenga historia, sino que la historia queda resumida en el estado actual.»

**Dirección visual conceptual:**

Tres estados aparecen como nodos. Flechas con probabilidades salen de cada estado. Se arma una matriz por columnas; cada columna suma uno porque recoge los posibles destinos desde un estado de origen. El vector p se anima como barras que se redistribuyen.

**Formulación matemática / datos:**

P=[[.82,.25,.15],[.10,.60,.20],[.08,.15,.65]], p_(k+1)=P p_k. Sumas de columnas =1.

**Fidelidad y límites:**

Convención de vectores columna. Las probabilidades se leen columna a columna. El simulador asociado es de dos estados; el cuaderno usa un ejemplo de tres estados, no deben confundirse.

### Escena 08. ¿El sistema termina en una distribución estable?

**Intención narrativa:** Explicar estado estacionario y condiciones de convergencia.

**Narración:**

«Si repetimos la actualización, ¿la distribución sigue cambiando para siempre o puede estabilizarse? Buscamos un vector que no cambie al aplicar P: una distribución estacionaria. En este ejemplo todas las transiciones tienen probabilidad positiva. Para una cadena finita, esa positividad garantiza irreducibilidad y aperiodicidad; existe una única distribución estacionaria y las distribuciones iniciales convergen hacia ella. No significa que cada equipo deje de cambiar de estado: lo que se estabiliza es la distribución de probabilidades.»

**Dirección visual conceptual:**

Las barras de probabilidad cambian durante varios pasos desde una distribución inicial asimétrica. Luego se aproximan a alturas fijas. Se muestra simultáneamente que las flechas entre estados siguen activas: estabilidad de distribución no equivale a inmovilidad de los individuos.

**Formulación matemática / datos:**

p*=Pp*, p*≈(0.528846,0.245192,0.225962)ᵀ.

**Fidelidad y límites:**

Conclusión de convergencia válida por la positividad de todas las entradas en esta matriz estocástica finita.

### Escena 09. Tres trabajos distintos para una misma notación

**Intención narrativa:** Cerrar con síntesis y una pregunta de exploración del laboratorio.

**Narración:**

«Hemos usado matrices de tres maneras. Una organiza observaciones y permite estudiar asociaciones. Otra expresa un sistema de ecuaciones que buscamos satisfacer. La tercera transforma una distribución de probabilidades y describe su evolución. La multiplicación se parece en los tres casos; lo que cambia es el significado de los objetos. En el Laboratorio 1 podrás explorar una cadena de Markov. Antes de mover los parámetros, predice si la distribución estacionaria cambia y distingue lo que ocurre con el individuo de lo que ocurre con la población.»

**Dirección visual conceptual:**

Tres paneles se alinean: matriz de datos, sistema Ax=b y matriz de transición P. Una misma multiplicación se ilumina en los tres, pero cambian sus etiquetas, unidades y significado. El panel Markov queda listo para abrir el simulador.

**Formulación matemática / datos:**

Datos: X; balance: Ax=b; Markov: p_(k+1)=Pp_k.

**Fidelidad y límites:**

No transferir causalidad desde correlación ni identificar el simulador binario con el ejemplo ternario.

## Continuidad entre escenas
El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

## Alcance de esta versión
Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; no fijan cámara definitiva, keyframes, segundos de animación ni técnica de producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
