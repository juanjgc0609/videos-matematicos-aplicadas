# V021 — La ley del cambio no es la trayectoria

**Curso:** Matemáticas Aplicadas IV · **Unidad:** U1  
**ID curricular estable:** `VID-MAIV-U1-01`  
**RA:** RA1  
**Bloque:** EDO como modelos dinámicos y problemas de valor inicial  
**Material:** Cuaderno 1; articulación con Cuaderno 5 y Cuaderno 6 como puente  
**Laboratorio:** Laboratorio 1 — EDO y métodos de orden superior  
**Colabs:** Colab 1 — EDO lineales de primer orden y modelación  
**Simulador:** simulador_edo_campos.html  
**Estado:** guion escrito; no hay voz, escena animada ni render en esta entrega.

## Pregunta narrativa

¿Qué información hace falta para convertir una ley de cambio en una trayectoria concreta, y qué puede impedir que esa trayectoria exista para todo tiempo?

## Propósito didáctico

Introducir la formulación de EDO y problemas de valor inicial desde una variable de estado, la ley de cambio y la condición inicial; distinguir modelos lineales/no lineales, equilibrio, campo de direcciones, existencia, unicidad e intervalo máximo sin repetir separación de variables ni Euler escalar de Matemáticas Aplicadas I.

## Escena 1 — La temperatura inicial no cuenta toda la historia

**Narración**

Un componente electrónico acaba de salir de una prueba. El sensor marca ochenta grados y el ambiente está a veintidós. Si mañana repetimos la prueba con el mismo componente y la misma temperatura inicial, ¿obtendremos exactamente la misma curva? No basta con conocer el punto de partida. Necesitamos una regla que diga cómo cambia la temperatura cuando el componente está a cada temperatura posible. Esa regla es el modelo; la curva que veremos después es una solución del modelo.

**Dirección visual para futura producción**

Abrir con un termograma muy simple de un componente y un termómetro en 80 °C; el ambiente queda marcado en 22 °C. Congelar la lectura inicial. Mostrar dos trayectorias posibles que parten del mismo punto pero responden a parámetros distintos, sin adjudicarles todavía una ley. La pregunta aparece antes de que entre la ecuación. No usar sombreado de temperatura espacial: el modelo es de una sola temperatura de estado.

**Qué debe comprenderse**

La condición inicial fija el estado de partida, pero la ley de cambio determina la evolución.

**Formulación/datos que se mostrarán**

`Componente en prueba; T0=80 °C; Ta=22 °C; parámetros k distintos como comparación conceptual.`

## Escena 2 — De la observación a una ley de cambio

**Narración**

La variable de estado es la temperatura T, el tiempo es la variable independiente y la constante k mide qué tan rápido responde el componente. La hipótesis de Newton dice que la rapidez de cambio es proporcional a la diferencia con el ambiente. Por eso la derivada es negativa cuando el componente está más caliente y positiva si estuviera más frío. El parámetro k tiene unidades de inverso del tiempo: no es una temperatura ni una tasa con unidades de grados.

**Dirección visual para futura producción**

Construir el diagrama variable→estado→ley. La flecha de cambio apunta hacia abajo si T>Ta y hacia arriba si T<Ta. Introducir gradualmente dT/dt=−k(T−Ta), k>0. Mostrar unidades: si t está en minutos, k se mide en min⁻¹. Separar visualmente variable, parámetro y condición inicial.

**Qué debe comprenderse**

La forma del lado derecho codifica el mecanismo: el cambio apunta hacia el equilibrio y su magnitud depende de la distancia a él.

**Formulación/datos que se mostrarán**

`dT/dt=−k(T−Ta), k>0; T(0)=T0.`

## Escena 3 — Una ecuación diferencial admite muchas trayectorias

**Narración**

La ecuación por sí sola no indica desde qué temperatura empieza la prueba. Una familia de soluciones reúne todos los movimientos compatibles con la misma ley; la condición inicial selecciona uno. Escribimos un problema de valor inicial: una ecuación para la derivada y un valor de la variable en un instante. En este curso no volveremos a convertir la ecuación en una integral paso a paso: nos interesa qué significa el dato inicial y qué garantías tenemos sobre la trayectoria que selecciona.

**Dirección visual para futura producción**

Mostrar una familia de curvas solución para la misma ley; resaltar una curva al fijar T(0)=80. Poner la condición inicial como una chincheta sobre el campo. Escribir y'=f(t,y), y(t0)=y0, y luego adaptar a T. Nota visual breve: “ley + estado inicial → trayectoria”. No reexplicar el procedimiento de separación de variables.

**Qué debe comprenderse**

Un problema de valor inicial contiene la ley y el estado inicial; ambos son parte del modelo.

**Formulación/datos que se mostrarán**

`y′=f(t,y), y(t0)=y0.`

## Escena 4 — El campo de direcciones muestra el comportamiento antes de resolver

**Narración**

Cada punto del plano tiempo–estado tiene asociada una pendiente. El campo de direcciones dibuja muchas de esas pendientes a la vez. Donde T coincide con la temperatura ambiente, la pendiente es cero: esa línea es un equilibrio. Por encima, las flechas apuntan hacia abajo; por debajo, apuntan hacia arriba. Sin conocer una fórmula explícita podemos anticipar que las soluciones se acercan al ambiente.

**Dirección visual para futura producción**

Construir un campo de segmentos en el plano (t,T). Resaltar la recta horizontal T=Ta. Animar pequeñas curvas tangentes al campo desde distintos valores iniciales. No unir segmentos arbitrariamente: cada curva debe seguir la dirección local. Mostrar que soluciones que comienzan por encima o debajo se aproximan a Ta.

**Qué debe comprenderse**

El campo permite leer tendencias cualitativas y equilibrios sin calcular una fórmula explícita.

**Formulación/datos que se mostrarán**

`T′=−k(T−Ta); equilibrio T=Ta.`

## Escena 5 — La misma condición inicial puede tener destinos muy distintos

**Narración**

Para entender por qué la ley importa, comparemos ahora dos modelos matemáticos. En uno, la tasa disminuye cuando el estado se acerca a un equilibrio. En otro, y prima es y al cuadrado. Si empezamos con y igual a uno, la segunda solución crece sin límite cuando el tiempo se acerca a uno. No es un fallo del dibujo: la solución deja de ser finita en ese instante. Una ecuación diferencial no garantiza por sí sola una trayectoria global para siempre.

**Dirección visual para futura producción**

Cortar del modelo térmico a un panel de contraste explícitamente rotulado “otro modelo, no el mismo componente”: y′=y², y(0)=1. Dibujar la curva y=1/(1−t), acercándose a una asíntota vertical en t=1. Mantener el primer modelo como trayectoria acotada en miniatura. La comparación es conceptual; no atribuir y′=y² al componente electrónico.

**Qué debe comprenderse**

La existencia puede limitarse a un intervalo máximo; una solución puede experimentar explosión en tiempo finito.

**Formulación/datos que se mostrarán**

`y′=y², y(0)=1; y(t)=1/(1−t), t<1.`

## Escena 6 — Existencia y unicidad responden preguntas distintas

**Narración**

La existencia pregunta si hay al menos una solución que satisface el problema. La unicidad pregunta si hay una sola. Un criterio suficiente habitual exige que la función del lado derecho sea continua y localmente Lipschitz respecto del estado cerca del dato inicial. Estas hipótesis permiten afirmar existencia y unicidad local; no prometen que la solución permanezca acotada ni que exista para todo tiempo. El ejemplo anterior cumple las condiciones locales y aun así deja de existir como solución finita al llegar a uno.

**Dirección visual para futura producción**

Mostrar dos puertas distintas: “¿existe?” y “¿es única?”. Colocar las hipótesis como sello de garantía local, y luego hacer zoom a la trayectoria y′=y² que se aproxima a t=1. Mostrar “local no significa global”. No presentar el teorema como equivalencia ni como condición necesaria en toda formulación.

**Qué debe comprenderse**

Continuidad y condición Lipschitz local son hipótesis suficientes para existencia y unicidad local; no aseguran existencia global.

**Formulación/datos que se mostrarán**

`f continua y localmente Lipschitz en y ⇒ existencia y unicidad local.`

## Escena 7 — Un modelo también tiene supuestos y límites

**Narración**

La solución matemática responde a las hipótesis que elegimos. En el enfriamiento supusimos ambiente constante y coeficiente de transferencia constante; si el ambiente cambia, si la potencia interna varía o si la temperatura no es uniforme, el modelo debe ampliarse. La calidad de un integrador no corrige una ecuación física mal formulada. Antes de confiar en una trayectoria hay que preguntar qué representa cada parámetro y qué mecanismos quedaron fuera.

**Dirección visual para futura producción**

Volver al componente. Mostrar tres etiquetas de supuestos: Ta constante, k constante, temperatura uniforme. Desactivar una a una y marcar “el modelo cambia”. Evitar mostrar una simulación 3D de gradientes internos, porque la EDO de una sola variable no los describe.

**Qué debe comprenderse**

La solución exacta o numérica solo es válida dentro del modelo y sus supuestos.

**Formulación/datos que se mostrarán**

`Supuestos del modelo de enfriamiento; no añadir parámetros ausentes.`

## Escena 8 — Del estado escalar al sistema de estados

**Narración**

Un solo estado basta para algunos procesos. En otros, conocer la posición sin conocer la velocidad no determina el movimiento; necesitamos ambas variables. Entonces una ecuación de segundo orden se reescribe como un sistema de primer orden. Esa transición será el siguiente paso: varias variables de estado, varias tasas acopladas y una trayectoria en el plano de fase. Por ahora, la idea fundamental queda establecida: una dinámica se construye con variables, ley, parámetros y condición inicial.

**Dirección visual para futura producción**

El componente se transforma en un esquema de masa–resorte pequeño. Mostrar x(t) y v(t) como dos lecturas de estado; no desarrollar aún matriz A ni autovalores (eso pertenece al video U2-01). Cerrar con una trayectoria en el plano estado, rotulada “próximo bloque: sistemas”.

**Qué debe comprenderse**

El estado debe contener la información suficiente para determinar la evolución dentro del modelo.

**Formulación/datos que se mostrarán**

`X=(x,v) como anticipo; sin derivar todavía el sistema matricial.`

## Duración orientativa

Narración: **617 palabras**; locución continua aproximada de 4.26 min a 145 palabras/min. Con 7 % de pausas y retenciones, referencia aproximada: **4.55 min**. No equivale a duración de edición.
