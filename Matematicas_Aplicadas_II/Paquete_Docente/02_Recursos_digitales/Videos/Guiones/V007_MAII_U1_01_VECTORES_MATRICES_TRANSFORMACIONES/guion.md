# V007 — El espacio obedece una regla: vectores, matrices y transformaciones lineales

**Identificador curricular:** `VID-MAII-U1-01`  
**Curso:** Matemáticas Aplicadas II · Unidad 1  
**Cuadernos:** Cuaderno 1 — Vectores, matrices y transformaciones  
**Laboratorio de preparación:** Laboratorio 1 — Transformaciones y Markov  
**Simulador asociado:** `simulador_transformaciones.html`  
**Resultado de aprendizaje:** RA1

## Propósito conceptual
Comprender vectores como estados geométricos, reconocer una transformación lineal por sus propiedades y leer una matriz como la regla que transforma todo el plano.

## Pregunta narrativa central
¿Qué distingue una deformación arbitraria del plano de una transformación lineal, y qué información geométrica permite conservar o perder?

## Criterio de narración
La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador deben abrir pausas reales de predicción en una etapa posterior de voz/edición; no se fijan segundos en esta fase. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

## Guion dialogado y dirección visual

### Escena 01. La cuadrícula no siempre se mueve igual

**Intención narrativa:** Abrir con una transformación no lineal visible antes de introducir matrices.

**Narración:**

«Imagina que el plano entero está dibujado sobre una lámina. No movemos un punto aislado: aplicamos una regla a todos los puntos a la vez. Con una regla, la cuadrícula puede girar o estirarse. Con otra, puede curvarse como si el espacio fuera de goma. A simple vista ambas cosas parecen deformaciones. Pero matemáticamente no son lo mismo. ¿Cómo distinguirlas? No basta con mirar un punto; tenemos que observar qué ocurre con las rectas, con el origen y con la suma de dos desplazamientos.»

**Dirección visual conceptual:**

Una cuadrícula cartesiana ocupa toda la pantalla. La regla no lineal Tα(x,y)=(x,y+0.25x²) se activa: las líneas horizontales se arquean en parábolas, mientras las verticales permanecen verticales. Se conserva el mismo dominio y se muestra una línea recta antes y su imagen después. La cámara no gira; la deformación del espacio es el movimiento protagonista.

**Formulación matemática / datos:**

Tα(x,y)=(x,y+αx²), α=0.25. Una recta horizontal y=c se transforma en y=c+αx².

**Fidelidad y límites:**

Este mapa es un ejemplo didáctico no lineal. No afirmar que toda transformación no lineal curva todas las rectas ni que toda deformación física sea un mapa de este tipo.

### Escena 02. Una prueba más fuerte que la apariencia

**Intención narrativa:** Dar criterios verificables de linealidad mediante aditividad y homogeneidad.

**Narración:**

«Probemos la regla con números. El punto (1,0) se envía a (1,0.25). Si la regla fuera lineal, duplicar primero el vector tendría que equivaler a duplicar después su imagen. Pero T(2,0) es (2,1), mientras que dos veces T(1,0) es (2,0.5). No coinciden. La regla falla la homogeneidad y, por tanto, no es lineal. Esta comprobación es más fiable que decir simplemente que la cuadrícula se ve curva: una transformación puede parecer visualmente sencilla y aun así incumplir la estructura lineal.»

**Dirección visual conceptual:**

Se resaltan los puntos (1,0) y (2,0). Dos rutas parten del origen: “duplicar entrada” y “duplicar salida”. Llegan a alturas distintas; la diferencia queda marcada con una llave vertical. Luego aparece la condición formal, después de la evidencia.

**Formulación matemática / datos:**

T(2u)≠2T(u) para u=(1,0); por tanto T no es lineal.

**Fidelidad y límites:**

Un solo contraejemplo basta para refutar linealidad. No presentar esta comprobación particular como prueba universal de no linealidad sin fijar el vector.

### Escena 03. No lineal no significa siempre curvo

**Intención narrativa:** Introducir el matiz de las transformaciones afines y evitar una falsa equivalencia.

**Narración:**

«Hay una sutileza importante. Una traslación mueve cada punto la misma cantidad: T(x)=x+b. No es lineal si b no es cero, porque el origen ya no queda fijo. Sin embargo, las rectas siguen siendo rectas. Por eso no debemos usar “no lineal” como sinónimo de “curva la cuadrícula”. La propiedad decisiva no es solo la forma de las líneas: es si la regla conserva sumas y multiplicaciones por escalares, y si envía el origen al origen.»

**Dirección visual conceptual:**

La cuadrícula inicial reaparece. Se aplica primero una traslación rígida: todas las líneas conservan dirección y paralelismo, pero el origen se mueve. En un panel se contrasta con la deformación parabólica anterior. Se dibujan dos etiquetas: “afín, no lineal como aplicación vectorial” y “no lineal que curva rectas”.

**Formulación matemática / datos:**

T(x)=Ax+b, b≠0: afín y no lineal como transformación vectorial; T(0)=b≠0.

**Fidelidad y límites:**

La traslación preserva rectas y paralelismo; puede enviar una recta a otra recta. No afirmar que toda aplicación no lineal deforma curvando líneas.

### Escena 04. Qué significa ser lineal

**Intención narrativa:** Presentar la propiedad estructural y su consecuencia geométrica.

**Narración:**

«Una transformación lineal conserva las combinaciones lineales. Si sumamos dos vectores antes de transformar, obtenemos lo mismo que si transformamos cada uno y luego sumamos. Si multiplicamos un vector por un escalar, su imagen se multiplica por el mismo escalar. De estas dos propiedades se deduce algo que ya podemos comprobar en la cuadrícula: el origen permanece fijo y las rectas que pasan por el origen siguen siendo rectas. Más aún, todas las rectas se transforman en rectas o, en casos degenerados, en puntos.»

**Dirección visual conceptual:**

Una suma de dos vectores se construye con paralelogramo antes y después de aplicar T. Después se escala un vector y se compara con la escala de su imagen. La cuadrícula se mantiene sobre el mismo sistema de coordenadas; aparecen las propiedades una a una, no como lista inicial.

**Formulación matemática / datos:**

T(αu+βv)=αT(u)+βT(v). En particular T(0)=0.

**Fidelidad y límites:**

La conservación de rectas se formula para transformaciones lineales; una recta puede colapsar en un punto si la transformación es singular.

### Escena 05. Dos vectores bastan para determinar el plano

**Intención narrativa:** Conectar vectores base con las columnas de una matriz.

**Narración:**

«En el plano hay dos direcciones básicas: una horizontal y otra vertical. Se llaman vectores de la base canónica. Cualquier vector puede escribirse como combinación de ellos. Si conocemos a dónde envía una transformación lineal esos dos vectores, ya conocemos la regla completa: las columnas de la matriz son precisamente esas dos imágenes. No estamos adivinando los efectos punto por punto. Estamos reconstruyendo la transformación desde lo que hace con la base.»

**Dirección visual conceptual:**

Se resaltan e₁=(1,0) y e₂=(0,1). La transformación lleva e₁ a (2,1) y e₂ a (1,3). Un vector genérico aparece como x₁e₁+x₂e₂ y su imagen como la misma combinación de las dos flechas imagen. La matriz se ensambla columna por columna.

**Formulación matemática / datos:**

A=[[2,1],[1,3]], Ae₁=(2,1), Ae₂=(1,3), Ax=x₁Ae₁+x₂Ae₂.

**Fidelidad y límites:**

Las columnas son las imágenes de la base canónica. Mantener explícito que el vector de entrada tiene dos componentes.

### Escena 06. La misma cuadrícula: girar, estirar, inclinar

**Intención narrativa:** Mostrar familias de transformaciones lineales de manera continua y comparativa.

**Narración:**

«Ahora sí: usemos una sola cuadrícula para recorrer varias reglas lineales. Primero gira sin cambiar longitudes. Luego se estira más en una dirección que en otra. Después se inclina mediante una cizalla. Una reflexión invierte la orientación. En una proyección, una dirección puede desaparecer por completo. Todas estas reglas son lineales: el origen queda fijo y las combinaciones se conservan. Lo que cambia es qué geometría preserva cada una.»

**Dirección visual conceptual:**

La cuadrícula original se transforma continuamente mediante controles visuales discretos, siempre desde el mismo estado inicial: rotación; escalamiento anisótropo; cizalla; reflexión; proyección sobre el eje x. En cada una, un círculo unitario y una pareja de vectores se mantienen como referencias para comparar ángulos, longitudes y dimensión.

**Formulación matemática / datos:**

Rθ=[[cosθ,−sinθ],[sinθ,cosθ]]; S=diag(2,0.5); H=[[1,k],[0,1]]; Rf=diag(−1,1); P=diag(1,0).

**Fidelidad y límites:**

Una rotación preserva longitudes y áreas; escala cambia longitudes/áreas; cizalla no preserva ángulos en general; reflexión invierte orientación; proyección reduce rango.

### Escena 07. El determinante mide cuánto espacio sobrevive

**Intención narrativa:** Dar interpretación de área, orientación, singularidad y rango.

**Narración:**

«El cuadrado unitario permite medir el efecto de una transformación en el área. Con nuestra matriz, el cuadrado se convierte en un paralelogramo cuya área es cinco veces mayor. El valor absoluto del determinante mide ese factor. El signo indica si la orientación se conserva o se invierte. Si el determinante es cero, el paralelogramo se aplasta: el área desaparece y la transformación no puede invertirse de forma única. No es solo un número para calcular; es una señal geométrica sobre la información que se conserva.»

**Dirección visual conceptual:**

Se sombrea el cuadrado de área uno y su paralelogramo imagen. Se muestra el determinante 5 y el área transformada. Después se usa la proyección de la escena anterior para aplastar el cuadrado en un segmento; se distinguen “pérdida de área” y “pérdida de una dirección”.

**Formulación matemática / datos:**

det(A)=2·3−1·1=5; factor de área=|det(A)|=5. Para P=diag(1,0), det(P)=0.

**Fidelidad y límites:**

El determinante es factor de área con signo en R². No usar det pequeño como sustituto del número de condición.

### Escena 08. El orden de las reglas importa

**Intención narrativa:** Explicar composición y no conmutatividad con una comparación visual clara.

**Narración:**

«Podemos aplicar más de una transformación, una después de otra. Pero cambiar el orden puede cambiar el resultado. Primero una cizalla y luego otra no produce necesariamente la misma figura que hacerlo al revés. Por eso el producto de matrices representa composición: en CD, actúa primero D y luego C. La multiplicación de matrices no es conmutativa en general. El orden forma parte del modelo, no es un detalle de notación.»

**Dirección visual conceptual:**

Se duplican dos copias idénticas de la cuadrícula. Ruta A: D y luego C. Ruta B: C y luego D. Las figuras finales se superponen y se revela la diferencia. Las matrices no aparecen hasta que el ojo observa que las formas no coinciden.

**Formulación matemática / datos:**

C=[[1,1],[0,1]], D=[[1,0],[1,1]]. CD=[[2,1],[1,1]], DC=[[1,1],[1,2]].

**Fidelidad y límites:**

CDx significa C(Dx): primero D, después C. Mostrar los productos calculados en el orden indicado.

### Escena 09. Combinar estados y transformarlos son dos operaciones

**Intención narrativa:** Integrar vectores, normas y aplicación de la matriz sin confundir significados.

**Narración:**

«Una matriz transforma un vector, pero antes podemos construir ese vector combinando otros. Por ejemplo, con u=(3,4) y v=(-1,2), la combinación 2u−v produce (7,6). Al aplicar A obtenemos (20,25). Son dos operaciones distintas: primero construimos un estado mediante una combinación lineal; después aplicamos la transformación. Las normas nos ayudan a medir su magnitud y el producto punto a comparar direcciones, siempre cuidando qué significan las coordenadas y sus unidades.»

**Dirección visual conceptual:**

Dos flechas se combinan mediante suma de paralelogramo y escala. El vector resultante cruza la cuadrícula transformada y llega a (20,25). Al margen se muestran las tres normas de u=(3,4): 7, 5 y 4; no se sobrecarga la acción central.

**Formulación matemática / datos:**

w=2u−v=(7,6); Aw=(20,25). Para u=(3,4): ||u||₁=7, ||u||₂=5, ||u||∞=4.

**Fidelidad y límites:**

Ejemplo algebraico sin unidades físicas. No confundir similitud coseno con correlación estadística, que se aborda en V008.

### Escena 10. Antes de mover la cuadrícula, predice

**Intención narrativa:** Cerrar con transferencia activa al Laboratorio 1.

**Narración:**

«En el simulador del Laboratorio 1 podrás modificar los coeficientes de una matriz y observar cómo cambia el plano. Antes de mover cada control, predice qué pasará con el origen, con una recta, con el área y con la orientación. Después comprueba si la transformación conserva sumas y escalas. La pregunta ya no es si la figura se ve bonita o extraña: es qué propiedades matemáticas sobreviven a la regla.»

**Dirección visual conceptual:**

Vuelve la cuadrícula inicial, ahora con una matriz configurable. Se resaltan cuatro preguntas como predicciones; la animación no resuelve el experimento, deja un estado inicial para el simulador.

**Formulación matemática / datos:**

Lista de predicciones: T(0), aditividad, homogeneidad, det(A), orientación.

**Fidelidad y límites:**

El video prepara el simulador; no lo sustituye ni presenta sus controles como resultados ya observados.

## Continuidad entre escenas
El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

## Alcance de esta versión
Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; no fijan cámara definitiva, keyframes, segundos de animación ni técnica de producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
