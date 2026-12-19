# V025 — Los puntos donde nada cambia no cuentan toda la historia

**Curso:** Matemáticas Aplicadas IV · **Unidad:** U3  
**ID curricular estable:** `VID-MAIV-U3-01`  
**RA:** RA4  
**Bloque:** Sistemas no lineales: equilibrios, nulclinas y estabilidad local  
**Material:** Cuadernos 11–13: sistemas autónomos, péndulo, Jacobiana, linealización, Lotka–Volterra y competencia  
**Laboratorio:** Laboratorio 3 — Equilibrios no lineales y calibración  
**Colabs:** Colab 6 — No linealidad y energía  
**Simulador:** simulador_no_lineal.html  
**Estado:** guion escrito; no hay voz, escena animada ni render en esta entrega.

## Pregunta narrativa

¿Cómo localizar estados de equilibrio de dos poblaciones y saber si las trayectorias regresan, se alejan o giran alrededor de ellos?

## Propósito didáctico

Explicar sistemas autónomos no lineales en el plano, campos vectoriales, equilibrios, nulclinas, Jacobiana, linealización local y límite de las conclusiones globales.

## Escena 1 — Dos poblaciones cambian al interactuar

**Narración**

Imaginemos una población de presas y otra de depredadores. Si hay muchas presas, los depredadores encuentran alimento; si los depredadores aumentan demasiado, la población de presas cae; después, los propios depredadores pueden quedarse sin alimento. Ninguna de las dos poblaciones evoluciona aislada. Para describirlas necesitamos dos variables de estado y dos tasas que dependen de ambas.

**Dirección visual para futura producción**

Mostrar dos poblaciones como contadores que crecen y decrecen. Cuando una cambia, la otra reacciona con retraso. Introducir R(t) y F(t) sin poner aún las ecuaciones. Pregunta: “¿en qué combinación dejarían de cambiar ambas al mismo tiempo?”

**Qué debe comprenderse**

La interacción acopla las tasas: cada derivada depende del estado de ambas poblaciones.

**Formulación/datos que se mostrarán**

`R(t): presas; F(t): depredadores; sistema autónomo.`

## Escena 2 — El campo vectorial describe todas las direcciones posibles

**Narración**

En cada estado (R,F), el modelo asigna un vector de velocidades: cuánto cambia la presa y cuánto cambia el depredador en ese instante. Ese vector no es la trayectoria; es la dirección en la que empezaría a moverse una solución si pasara por ese punto. Al dibujar muchos vectores construimos el campo vectorial. Las curvas solución deben seguir esas flechas, pero no son las flechas mismas.

**Dirección visual para futura producción**

Construir el plano de fase con R horizontal y F vertical. Colocar flechas calculadas desde el sistema; después trazar algunas curvas que sigan el campo. Diferenciar vector local de trayectoria global. Mantener escala y región física R,F≥0.

**Qué debe comprenderse**

El campo asigna una velocidad instantánea a cada estado; las trayectorias integran ese campo en el tiempo.

**Formulación/datos que se mostrarán**

`X′=F(X), X=(R,F).`

## Escena 3 — Las nulclinas separan dónde sube y dónde baja cada población

**Narración**

Para el modelo clásico del cuaderno, la tasa de las presas se anula cuando no hay presas o cuando hay cinco mil depredadores. La tasa de los depredadores se anula cuando no hay depredadores o cuando hay cuatrocientas presas. Esas curvas se llaman nulclinas. No son trayectorias ni necesariamente equilibrios: cada una hace cero una sola componente del vector de velocidad.

**Dirección visual para futura producción**

Escribir el modelo y factorizar R′=R(0.1−0.00002F), F′=F(0.0001R−0.04). Dibujar nulclinas R=0, F=5000, F=0 y R=400. En cada región, colocar flechas con signos de R′ y F′. Evitar convertir una línea nulclina en una solución.

**Qué debe comprenderse**

Una nulclina anula una componente de la velocidad; un equilibrio requiere que ambas componentes sean cero.

**Formulación/datos que se mostrarán**

`R′=0: R=0 o F=5000; F′=0: F=0 o R=400.`

## Escena 4 — Los equilibrios son intersecciones simultáneas

**Narración**

Un equilibrio aparece donde ambas tasas se anulan a la vez. En este modelo hay dos: el origen, donde ninguna población existe, y el punto de coexistencia, con cuatrocientas presas y cinco mil depredadores. En el segundo punto no significa que las poblaciones sean pequeñas ni que no haya interacción; significa que los aumentos y disminuciones se compensan exactamente en ese estado.

**Dirección visual para futura producción**

Iluminar las intersecciones de ambas familias de nulclinas: (0,0) y (400,5000). En el segundo colocar una burbuja de “R′=0 y F′=0”. Mostrar la región de signos alrededor y una trayectoria cercana.

**Qué debe comprenderse**

Equilibrio significa F(X*)=0; no significa que el sistema esté ausente de actividad en todo el entorno.

**Formulación/datos que se mostrarán**

`(R*,F*)=(0,0) y (400,5000).`

## Escena 5 — La Jacobiana aproxima el campo cerca del equilibrio

**Narración**

La matriz de derivadas parciales del campo se llama Jacobiana. Evaluada en un equilibrio, describe la mejor aproximación lineal local del sistema no lineal. Para el punto de coexistencia, sus autovalores son puramente imaginarios. La linealización muestra un centro en el modelo lineal, pero ese resultado por sí solo no basta para clasificar todo sistema no lineal con autovalores sobre el eje imaginario. Necesitamos más información.

**Dirección visual para futura producción**

Acercar la cámara al equilibrio (400,5000). Dibujar pequeñas flechas reales y su aproximación lineal; cuanto más lejos, más difieren. Mostrar la Jacobiana `[[0,-0.008],[0.5,0]]` y los autovalores ±0.0632456i. Etiquetar “linealización local; no es conclusión global automática”.

**Qué debe comprenderse**

La Jacobiana describe el comportamiento de primer orden cerca del equilibrio; los casos no hiperbólicos exigen cuidado.

**Formulación/datos que se mostrarán**

`J(400,5000)=[[0,-0.008],[0.5,0]]; λ=±i√0.004.`

## Escena 6 — Aquí existe una cantidad que permanece constante

**Narración**

En el modelo clásico de Lotka–Volterra existe una función de las dos poblaciones que se conserva a lo largo de las soluciones. Sus curvas de nivel rodean el equilibrio de coexistencia y explican por qué las trayectorias cercanas forman órbitas cerradas en lugar de acercarse a un punto. Esto resuelve la duda que los autovalores imaginarios dejaban abierta. Pero también revela una limitación: el modelo ideal no incorpora capacidad de carga ni otros mecanismos que puedan amortiguar las oscilaciones.

**Dirección visual para futura producción**

Mostrar una función invariante del modelo y sus curvas de nivel alrededor del punto de coexistencia. Una partícula recorre una curva cerrada y vuelve al mismo estado. No interpretar el centro como atractor: las órbitas no convergen hacia el equilibrio. Añadir rótulo “modelo ideal de Lotka–Volterra”.

**Qué debe comprenderse**

La cantidad conservada ofrece información adicional que la linealización sola no proporciona.

**Formulación/datos que se mostrarán**

`H=δR−γ ln R+βF−α ln F, constante para R,F>0; α=.1, β=.00002, δ=.0001, γ=.04.`

## Escena 7 — Local no significa global

**Narración**

La linealización responde cómo se comportan las trayectorias suficientemente cerca de un equilibrio hiperbólico. No determina por sí sola qué ocurre desde cualquier condición inicial. En sistemas no lineales pueden coexistir regiones de atracción, separatrices, varios equilibrios y trayectorias que salen del dominio físico. Además, los parámetros y supuestos biológicos del modelo son idealizaciones. Una clasificación local debe decir explícitamente hasta dónde llega su conclusión.

**Dirección visual para futura producción**

Comparar zoom local alrededor del equilibrio con el plano completo. Dibujar una trayectoria cercana y otra que parte lejos; mostrar que la aproximación lineal pierde fidelidad al alejarse. Rótulos “local”, “global”, “dominio físico” y “supuestos del modelo”.

**Qué debe comprenderse**

La linealización es una herramienta local; no sustituye el análisis global ni la validación del modelo.

**Formulación/datos que se mostrarán**

`Cuaderno 13; teorema de linealización aplicable bajo hipótesis de hiperbolicidad.`

## Escena 8 — Explorar un sistema exige mirar más de una gráfica

**Narración**

En el Laboratorio 3 podrás cambiar condiciones iniciales y parámetros y observar cómo se mueven las nulclinas, los equilibrios y las trayectorias. La gráfica temporal responde cómo cambia una población; el retrato de fase muestra cómo evoluciona el estado conjunto. Ninguna vista basta por sí sola. La interpretación debe conectar ambas con el modelo, sus hipótesis y el alcance local o global del argumento.

**Dirección visual para futura producción**

Montaje de tres vistas sincronizadas: R(t), F(t), retrato de fase y nulclinas. Cambiar un parámetro y mostrar qué cambia y qué permanece. Cierre con la pregunta “¿qué puedes concluir del equilibrio y desde qué región de estados?”

**Qué debe comprenderse**

La exploración útil combina modelo, nulclinas, retrato de fase, condiciones iniciales y límites.

**Formulación/datos que se mostrarán**

`RA4; Laboratorio 3; Colab 6; simulador_no_lineal.html.`

## Duración orientativa

Narración: **521 palabras**; locución continua aproximada de 3.59 min a 145 palabras/min. Con 7 % de pausas y retenciones, referencia aproximada: **3.84 min**. No equivale a duración de edición.
