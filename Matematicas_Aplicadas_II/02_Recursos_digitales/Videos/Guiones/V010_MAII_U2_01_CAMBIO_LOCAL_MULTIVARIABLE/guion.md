# V010 — El cambio visto de cerca: parciales, gradiente, Jacobiano y Hessiano

**Identificador curricular:** `VID-MAII-U2-01`  
**Curso:** Matemáticas Aplicadas II · Unidad 2  
**Cuadernos:** Cuadernos 4–5 — Derivadas parciales, diferenciabilidad, gradiente, Jacobiano, regla de la cadena, propagación de incertidumbre y Hessiano  
**Laboratorio de preparación:** Laboratorio 2 — Geometría, gradiente y optimización  
**Simulador asociado:** `simulador_gradiente_superficies.html`  
**Resultado de aprendizaje:** RA3

## Propósito conceptual
Comprender el cambio local de funciones escalares y vectoriales mediante derivadas parciales, diferenciabilidad, plano tangente, gradiente, Jacobiano, regla de la cadena, Hessiano y propagación lineal de incertidumbre.

## Pregunta narrativa central
¿Cómo aproximamos el efecto de un pequeño cambio en varias entradas sin recalcular desde cero todo el sistema?

## Criterio de narración
La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador deben abrir pausas reales de predicción en una etapa posterior de voz/edición; no se fijan segundos en esta fase. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

## Guion dialogado y dirección visual

### Escena 01. Una pequeña variación puede cambiar la salida

**Intención narrativa:** Retomar la superficie de V009 y plantear una pregunta de cambio local.

**Narración:**

«En el video anterior aprendimos a leer una superficie. Ahora supongamos que estamos en un punto y movemos un poco las entradas. ¿Cuánto cambia la salida? Si cambiamos solo x, obtenemos una tasa; si cambiamos solo y, obtenemos otra. Pero en una aplicación real ambas entradas pueden variar al mismo tiempo. Necesitamos una regla que reúna esos cambios y nos permita predecir la respuesta cerca del punto.»

**Dirección visual conceptual:**

Se recupera una superficie suave con un punto marcado. Primero se mueve solo en x, luego solo en y, y finalmente en una dirección diagonal. Las pequeñas variaciones se dibujan como desplazamientos sobre el plano y cambios verticales sobre la superficie.

**Formulación matemática / datos:**

Δz≈? con Δx y Δy pequeños.

**Fidelidad y límites:**

Ejemplo geométrico conceptual; no presentar todavía una aproximación lineal como exacta.

### Escena 02. Las derivadas parciales son cortes de la misma superficie

**Intención narrativa:** Explicar derivadas parciales manteniendo fija la otra entrada.

**Narración:**

«Para medir el cambio respecto a x, congelamos y y recorremos una sección de la superficie. Para medirlo respecto a y, congelamos x. Son dos cortes de la misma función. En el ejemplo f(x,y)=x²+2y², en el punto (1,1), la salida vale tres; la pendiente del corte en x es dos y la del corte en y es cuatro. No son dos funciones desconectadas: son las respuestas locales de una misma superficie ante dos movimientos coordinados.»

**Dirección visual conceptual:**

La superficie se ilumina en el punto (1,1). Una cortina vertical recorre la sección y=1 para mostrar ∂f/∂x; después otra fija x=1 para mostrar ∂f/∂y. Se comparan las pendientes en los dos cortes, manteniendo una escala compatible.

**Formulación matemática / datos:**

f=x²+2y²; f(1,1)=3; f_x=2x→2; f_y=4y→4 en (1,1).

**Fidelidad y límites:**

Las otras variables se mantienen constantes al calcular cada parcial. Las pendientes son locales y dependen del punto.

### Escena 03. El plano tangente reúne los dos cambios

**Intención narrativa:** Introducir diferenciabilidad y aproximación lineal mediante un plano que toca localmente.

**Narración:**

«Si la superficie es suficientemente regular, las dos tasas se combinan en un plano tangente. Cerca del punto, ese plano funciona como una aproximación local: predice la salida sumando los cambios aportados por x y por y. En nuestro ejemplo, el plano pasa por (1,1,3) y tiene pendientes dos y cuatro. Cuanto más cerca del punto nos quedemos, mejor suele representar a la superficie; lejos de él, la curvatura puede hacer que la aproximación pierda precisión.»

**Dirección visual conceptual:**

Un plano tangente se construye en (1,1,3). La cámara se acerca al contacto: a gran escala el plano y la superficie se separan; en zoom local parecen coincidir. Se muestra un desplazamiento pequeño desde el punto y se comparan alturas exacta y aproximada.

**Formulación matemática / datos:**

z≈3+2(x−1)+4(y−1)=2x+4y−3.

**Fidelidad y límites:**

La aproximación lineal es local y requiere diferenciabilidad; no es una identidad global.

### Escena 04. El gradiente responde dónde crece más rápido

**Intención narrativa:** Construir el gradiente como vector normal a curvas de nivel y dirección de máximo crecimiento.

**Narración:**

«Las derivadas parciales pueden reunirse en un vector: el gradiente. En un punto, apunta hacia la dirección de máximo crecimiento local. Su longitud indica la tasa máxima por unidad de distancia. Si queremos disminuir la función con mayor rapidez local, usamos la dirección contraria. Y si nos movemos a lo largo de una curva de nivel, el cambio de primer orden es cero: por eso el gradiente es perpendicular a esa curva cuando no es nulo.»

**Dirección visual conceptual:**

La vista cambia a curvas de nivel. Una flecha de gradiente emerge perpendicular al contorno; otra flecha opuesta apunta hacia descenso. Se comparan varias direcciones unitarias y se resalta la que tiene mayor producto con el gradiente.

**Formulación matemática / datos:**

∇f=(f_x,f_y); D_uf=∇f·u. En (1,1), ∇f=(2,4); para u=(3/5,4/5), D_uf=4.4; ||∇f||=2√5.

**Fidelidad y límites:**

u debe ser unitario para interpretar D_uf como tasa por unidad de distancia. El gradiente señala máximo crecimiento, no descenso.

### Escena 05. Tener parciales no basta para tener un buen plano

**Intención narrativa:** Distinguir existencia de parciales y diferenciabilidad.

**Narración:**

«Hay una precaución. Que existan las dos derivadas parciales en un punto no garantiza, por sí solo, que la función tenga un único plano que la aproxime bien desde todas las direcciones. La diferenciabilidad exige un modelo lineal común cuyo error sea pequeño comparado con la distancia al punto. Una condición práctica suficiente es que las parciales sean continuas en una vecindad. No es la única forma de demostrarlo, pero evita confundir dos cortes correctos con una superficie bien aproximada en conjunto.»

**Dirección visual conceptual:**

Se muestran dos secciones coordinadas que parecen tener pendiente definida, pero al acercarse por distintas trayectorias la superficie presenta una punta o discontinuidad de pendiente. Luego se muestra una superficie suave con plano tangente común. No usar una animación que sugiera que basta con evaluar dos cortes.

**Formulación matemática / datos:**

f(a+h)=f(a)+∇f(a)·h+o(||h||).

**Fidelidad y límites:**

La continuidad de parciales en una vecindad es suficiente, no necesaria, para diferenciabilidad. No afirmar que parciales existentes bastan.

### Escena 06. Cuando la salida tiene varias componentes, aparece el Jacobiano

**Intención narrativa:** Extender la aproximación local a aplicaciones vectoriales.

**Narración:**

«Hasta ahora una entrada con dos componentes producía un número. Pero un sistema puede transformar dos entradas en dos salidas: una nueva posición, dos mediciones o dos características calculadas. La derivada ya no es un vector, sino una matriz. Cada fila registra cómo cambia una salida respecto de todas las entradas. Esa matriz es el Jacobiano: la mejor transformación lineal local de la aplicación.»

**Dirección visual conceptual:**

Dos controles de entrada mueven un punto en el plano; dos salidas aparecen en otro panel. Se colorea la influencia de cada entrada en cada salida y se forma una matriz 2×2. Un pequeño vecindario alrededor del punto se compara con su imagen aproximada por el Jacobiano.

**Formulación matemática / datos:**

F(x₁,x₂)=(x₁²+e^{x₂}, x₁x₂+sin x₁); J_F=[[2x₁,e^{x₂}],[x₂+cos x₁,x₁]].

**Fidelidad y límites:**

El Jacobiano tiene filas asociadas a componentes de salida y columnas a variables de entrada. No confundir con el determinante Jacobiano de cambio de variables de V012.

### Escena 07. Las derivadas también se encadenan

**Intención narrativa:** Explicar la regla de la cadena como composición de transformaciones locales.

**Narración:**

«En un proceso de varias etapas, una salida intermedia alimenta a otra función. Para saber cómo una entrada inicial afecta al resultado final, no basta con mirar una sola etapa. Multiplicamos las sensibilidades locales en el orden de la composición. Es la regla de la cadena en forma matricial. Esta misma estructura permite calcular cómo se propaga el cambio a través de redes de operaciones y es la base matemática de la retropropagación en aprendizaje automático.»

**Dirección visual conceptual:**

Una entrada x genera dos variables intermedias u=x² y v=e^x; ambas entran luego a h(u,v)=u+2v. Se ilumina cada derivada local y las matrices Jacobianas se multiplican para obtener la derivada total.

**Formulación matemática / datos:**

g(x)=(x²,e^x), h(u,v)=u+2v; d(h∘g)/dx=[1,2]·[2x,e^x]ᵀ=2x+2e^x.

**Fidelidad y límites:**

El ejemplo es escalar de salida y una entrada; la regla matricial generaliza esta composición.

### Escena 08. La curvatura aparece en el Hessiano

**Intención narrativa:** Interpretar segundas derivadas como variación del gradiente y aproximación cuadrática.

**Narración:**

«El plano tangente explica el primer cambio, pero no toda la forma de la superficie. ¿El gradiente cambia rápido? ¿La curvatura es igual en todas las direcciones? El Hessiano reúne las segundas derivadas parciales y describe cómo cambia el gradiente. Cerca de un punto, permite construir una aproximación cuadrática. En optimización será decisivo para distinguir un valle, una cima o una silla.»

**Dirección visual conceptual:**

La superficie se observa desde el punto. Dos cortes perpendiculares muestran curvaturas distintas; una matriz simétrica aparece como resumen. La escena no clasifica aún un óptimo, solo anticipa que curvatura local cambia la estrategia.

**Formulación matemática / datos:**

H_f=[[f_xx,f_xy],[f_yx,f_yy]]. Para f=x²+2y²: H=diag(2,4).

**Fidelidad y límites:**

Para una función C², las derivadas mixtas coinciden bajo las hipótesis usuales; Hessiano simétrico. No concluir mínimo solo por “curvatura positiva” en un corte.

### Escena 09. El Jacobiano también guía la búsqueda de una raíz

**Intención narrativa:** Incluir el uso de Newton multivariable para sistemas no lineales sin confundirlo con Newton de optimización.

**Narración:**

«El Jacobiano también puede corregir un sistema de ecuaciones no lineales. Cerca de una aproximación, reemplazamos el sistema por su modelo lineal y buscamos un desplazamiento que cancele el residuo. En cada iteración resolvemos un sistema lineal con el Jacobiano; no calculamos su inversa. Este es Newton para raíces. Es distinto del paso de Newton para minimizar una función: aquí queremos que varias ecuaciones valgan cero, no reducir directamente un objetivo.»

**Dirección visual conceptual:**

Se dibuja la intersección de una circunferencia con una recta. El punto inicial genera dos residuos; el Jacobiano aproxima ambas curvas por sus tangentes y el sistema lineal determina un desplazamiento hacia una intersección. Se muestra el residuo decreciendo y se etiqueta el objetivo F(x)=0.

**Formulación matemática / datos:**

F(u,v)=(u²+v²−1, u−v−0.2); J=[[2u,2v],[1,−1]]; J_F(x_k)s_k=−F(x_k); x_(k+1)=x_k+s_k.

**Fidelidad y límites:**

Cuaderno 7. Para x0=(0.8,0.4), el método converge a la raíz (0.8,0.6) con el sistema del ejemplo. No confundir este algoritmo con Newton de optimización, que usa gradiente y Hessiano.

### Escena 10. La incertidumbre también se transforma

**Intención narrativa:** Mostrar propagación lineal de incertidumbre usando el Jacobiano.

**Narración:**

«Si las entradas tienen incertidumbre, las salidas también. Cerca de un punto, el Jacobiano permite aproximar cómo se transforma la covarianza de las entradas. No elimina la incertidumbre ni describe toda distribución posible: es una aproximación lineal local. Su calidad depende de que las perturbaciones sean suficientemente pequeñas y el modelo esté bien aproximado por su Jacobiano.»

**Dirección visual conceptual:**

Una nube elíptica alrededor de la entrada pasa por el mapa local; en el espacio de salida aparece otra elipse rotada y escalada. Los ejes principales se muestran como bandas de incertidumbre, no como límites deterministas.

**Formulación matemática / datos:**

Σ_y≈JΣ_xJᵀ. Ejemplo del cuaderno: μ=(2,3), Σ=[[.04,.01],[.01,.09]], J=[[1,2],[3,2]], Σ_y=[[.44,.56],[.56,.84]].

**Fidelidad y límites:**

Propagación de primer orden; no asumir normalidad ni equivalencia entre elipse y región de confianza sin hipótesis adicionales.

### Escena 11. De la pendiente local a una decisión

**Intención narrativa:** Cerrar y preparar optimización multivariable.

**Narración:**

«Ya tenemos tres escalas de información: las parciales describen cambios coordenados, el gradiente resume la dirección de crecimiento, y el Hessiano describe cómo cambia esa dirección. Con estas piezas podemos pasar de preguntar cuánto cambia una función a decidir dónde conviene que esté un sistema. En el siguiente video veremos cómo se construye esa decisión cuando queremos minimizar, maximizar o respetar restricciones.»

**Dirección visual conceptual:**

Se reúnen en una sola superficie la curva de nivel, el gradiente, el plano tangente y el Hessiano en paneles sincronizados. La flecha de descenso se mantiene como puente a V011.

**Formulación matemática / datos:**

Primer orden: ∇f. Segundo orden: H_f. Aproximación: f(x+h)≈f(x)+∇fᵀh+½hᵀH_fh.

**Fidelidad y límites:**

No introducir aún un algoritmo de minimización ni afirmar que el gradiente siempre lleva a un óptimo global.

## Continuidad entre escenas
El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

## Alcance de esta versión
Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; no fijan cámara definitiva, keyframes, segundos de animación ni técnica de producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
