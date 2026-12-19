# V024 — Cuando el método numérico impone un paso imposible

**Curso:** Matemáticas Aplicadas IV · **Unidad:** U2  
**ID curricular estable:** `VID-MAIV-U2-02`  
**RA:** RA3  
**Bloque:** Rigidez y estabilidad numérica: cuándo cambiar el integrador  
**Material:** Cuaderno 11: estabilidad absoluta, rigidez, A-estabilidad, L-estabilidad y método de líneas  
**Laboratorio:** Laboratorio 2 — Sistemas lineales, estabilidad y rigidez  
**Colabs:** Colab 7 — Lyapunov, bifurcaciones y rigidez  
**Simulador:** simulador_rigidez.html  
**Estado:** guion escrito; no hay voz, escena animada ni render en esta entrega.

## Pregunta narrativa

¿Por qué un integrador puede necesitar miles de pasos para seguir una solución que, a simple vista, parece cambiar lentamente?

## Propósito didáctico

Explicar escalas temporales, estabilidad absoluta, región de Euler explícito, rigidez y criterios para elegir métodos implícitos Radau/BDF, separando estabilidad de precisión.

## Escena 1 — Una solución lenta puede esconder un modo rapidísimo

**Narración**

Consideremos una ecuación cuya solución exacta es el coseno del tiempo menos una exponencial que desaparece casi de inmediato. Después del instante inicial, la curva parece seguir tranquilamente al coseno. Sin embargo, al principio contiene un transitorio muy rápido. Si el método numérico no resuelve ese modo, puede volverse inestable incluso cuando la parte visible de la solución cambia despacio.

**Dirección visual para futura producción**

Mostrar la curva exacta `cos(t)−exp(−1000t)` en una vista global y luego un zoom en t≈0. El término exponencial rápido aparece como una capa inicial que desaparece en milésimas de unidad de tiempo. Mantener en pantalla la curva lenta cos(t) como referencia.

**Qué debe comprenderse**

La rigidez aparece cuando coexisten escalas temporales muy distintas y la estabilidad numérica restringe el paso.

**Formulación/datos que se mostrarán**

`y′=−1000(y−cos t)−sin t, y(0)=0; y(t)=cos t−e^(−1000t).`

## Escena 2 — Dos escalas temporales compiten

**Narración**

El modo rápido tiene una escala temporal aproximada de una milésima; el movimiento lento cambia en una escala del orden de uno. No necesitamos seguir cada detalle microscópico para describir la parte lenta, pero un método explícito puede estar obligado a utilizar pasos muy pequeños para no amplificar artificialmente el modo rápido. Esa es la tensión de un problema rígido: la estabilidad, no solo la precisión deseada, puede determinar el paso.

**Dirección visual para futura producción**

Colocar dos relojes: uno marca 0.001 y otro 1. Mostrar una ampliación temporal. Después, una malla uniforme basada en la escala lenta y una malla que cumple la restricción rápida. El contraste visual debe ser cuantitativo, no un adjetivo “rápido/lento” sin escala.

**Qué debe comprenderse**

La rigidez no es simplemente que una solución cambie rápido; es la coexistencia de escalas y restricciones de estabilidad.

**Formulación/datos que se mostrarán**

`τ_fast≈1/1000=0.001; τ_slow≈1.`

## Escena 3 — La estabilidad se estudia con una ecuación de prueba

**Narración**

Para estudiar qué hace un método con una exponencial, usamos y prima igual a lambda por y. La solución exacta se multiplica por e a la lambda t. Un método numérico produce, en cada paso, un factor de amplificación R de h lambda. Si ese factor tiene módulo mayor que uno, el error puede crecer aunque la solución exacta esté decayendo. La región de estabilidad pertenece al método, no al fenómeno físico.

**Dirección visual para futura producción**

Una barra de amplitud se actualiza por un factor R(hλ). Si |R|<1 la barra disminuye; si |R|>1 crece. Separar la curva exacta de la sucesión numérica. Introducir z=hλ como variable adimensional.

**Qué debe comprenderse**

La estabilidad absoluta analiza el comportamiento del factor de amplificación del método sobre la ecuación de prueba.

**Formulación/datos que se mostrarán**

`y′=λy; z=hλ; y_{n+1}=R(z)y_n.`

## Escena 4 — Euler explícito tiene una región limitada

**Narración**

Para Euler explícito, el factor es uno más h lambda. Cuando lambda es negativo y real, la estabilidad exige que ese factor tenga módulo menor que uno. Eso equivale a que h lambda esté entre menos dos y cero. En nuestro modo rápido, lambda es menos mil; por tanto, el paso debe ser menor que dos milésimas. Un paso más grande no solo pierde exactitud: puede hacer crecer una aproximación que debería decaer.

**Dirección visual para futura producción**

Dibujar `|1+z|` y sombrear el intervalo estable `−2<z<0`. Luego marcar z=−1000h sobre el eje: al aumentar h, el punto sale de la región. En el tiempo, mostrar un paso pequeño y otro que alterna/crece.

**Qué debe comprenderse**

La restricción de estabilidad explícita fuerza h<0.002 para λ=−1000 en Euler.

**Formulación/datos que se mostrarán**

`R(z)=1+z; −2< hλ <0; λ=−1000 ⇒ 0<h<0.002.`

## Escena 5 — Los métodos implícitos cambian la región de estabilidad

**Narración**

Los métodos implícitos calculan el nuevo estado a partir de una relación que también depende de ese estado. Eso requiere resolver una ecuación algebraica en cada paso, y en sistemas grandes puede exigir un Jacobiano y factorizaciones. A cambio, métodos como Radau IIA o BDF pueden tener regiones de estabilidad apropiadas para problemas rígidos y permitir pasos mayores. No son gratis ni universalmente superiores: hay que comparar error, costo y estructura del problema.

**Dirección visual para futura producción**

Mostrar RK45, Radau y BDF sobre la misma solución exacta. Al lado, contadores de evaluaciones, Jacobianos y factorizaciones LU. No destacar un método como ganador universal; la tabla se recalcula al ejecutar el notebook con tolerancias declaradas.

**Qué debe comprenderse**

Los integradores implícitos intercambian costo algebraico por mejores propiedades de estabilidad para problemas rígidos.

**Formulación/datos que se mostrarán**

`Cuaderno 11; solve_ivp: RK45, Radau, BDF; rtol y atol declarados.`

## Escena 6 — A-estabilidad y L-estabilidad responden preguntas distintas

**Narración**

Un método es A-estable si su región de estabilidad contiene todo el semiplano izquierdo. L-estabilidad añade que los modos muy rígidos se amortiguan fuertemente cuando h lambda se hace muy negativo. Esa diferencia importa cuando la parte rápida ya no es físicamente relevante para el horizonte que queremos estudiar. Radau IIA es L-estable; BDF tiene propiedades que dependen del orden, por eso no basta con decir que todo método implícito es estable para cualquier problema.

**Dirección visual para futura producción**

Mostrar el plano complejo y dos regiones: una contiene todo el semiplano izquierdo; otra además lleva los puntos muy a la izquierda hacia amplificación cercana a cero. Etiquetar A-estabilidad y L-estabilidad. Aclarar que no todos los métodos implícitos tienen estas propiedades.

**Qué debe comprenderse**

A-estabilidad y L-estabilidad son propiedades diferentes de la función de estabilidad del integrador.

**Formulación/datos que se mostrarán**

`|R(z)|≤1 para Re(z)≤0; L-estabilidad añade R(z)→0 cuando z→−∞.`

## Escena 7 — La rigidez también aparece al discretizar el espacio

**Narración**

Una ecuación de difusión en el espacio puede transformarse en un gran sistema de ecuaciones diferenciales al discretizar la variable espacial. Al refinar la malla, aparecen autovalores negativos cuya magnitud crece aproximadamente como uno sobre el paso espacial al cuadrado. Así, una malla más fina mejora la resolución espacial, pero puede endurecer la restricción de estabilidad temporal. Es una conexión entre discretización, espectro y elección del integrador.

**Dirección visual para futura producción**

Mostrar una barra de difusión sobre una malla gruesa y otra refinada. Al refinar Δx, aparecen modos espaciales con tasas más negativas. Visualizar la escala de autovalores creciendo como Δx⁻². Rotular este bloque como extensión del método de líneas en el Cuaderno 11, no como objetivo central del laboratorio.

**Qué debe comprenderse**

El método de líneas convierte difusión en un sistema rígido cuya escala temporal depende de la malla espacial.

**Formulación/datos que se mostrarán**

`u_t=u_xx; λ_min en magnitud escala aproximadamente con Δx⁻².`

## Escena 8 — Elegir el integrador exige mirar el problema y el error

**Narración**

En el Laboratorio 2 compararás un método explícito y dos métodos rígidos con tolerancias declaradas. El número de pasos no es el error; el número de evaluaciones no es la precisión; y una solución que parece suave puede ocultar una dinámica rápida. La decisión debe combinar estabilidad, error medido, tolerancias, costo y el horizonte físico de interés. Solo entonces tiene sentido cambiar de integrador.

**Dirección visual para futura producción**

Cerrar con una matriz de decisión: “escalas”, “estabilidad”, “error”, “costo”. El sistema rígido vuelve a aparecer con sus tres trayectorias y una tabla donde se reportan las métricas del entorno, sin convertir un conteo particular en ley general.

**Qué debe comprenderse**

La elección del integrador es una decisión basada en estabilidad, precisión, costo y objetivo del modelo.

**Formulación/datos que se mostrarán**

`RA3; Laboratorio 2; Cuaderno 11; Colab 7; simulador_rigidez.html.`

## Duración orientativa

Narración: **555 palabras**; locución continua aproximada de 3.83 min a 145 palabras/min. Con 7 % de pausas y retenciones, referencia aproximada: **4.10 min**. No equivale a duración de edición.
