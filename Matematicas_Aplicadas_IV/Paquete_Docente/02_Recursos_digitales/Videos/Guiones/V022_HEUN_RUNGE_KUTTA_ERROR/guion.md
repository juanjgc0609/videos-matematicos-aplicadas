# V022 — Dos pendientes no son lo mismo que una buena predicción

**Curso:** Matemáticas Aplicadas IV · **Unidad:** U1
**ID curricular estable:** `VID-MAIV-U1-02`
**RA:** RA2
**Bloque:** Heun y Runge–Kutta: aproximar trayectorias y controlar el error
**Material:** Cuaderno 5: Heun, RK4, orden, error y control adaptativo
**Laboratorio:** Laboratorio 1 — EDO y métodos de orden superior
**Entrega vinculada:** Entrega 2 — Heun, RK4, error y convergencia; referencia adicional Entrega 1
**Simulador:** simulador_heun_rk4.html
**Estado:** guion escrito; no hay voz, escena animada ni render en esta entrega.

## Pregunta narrativa

¿Cuánta información local necesita un método numérico para seguir una trayectoria y cómo sabemos si el paso elegido es suficiente?

## Propósito didáctico

Explicar el mecanismo de Heun y RK4, distinguir error local/global, mostrar el orden de convergencia mediante refinamiento del paso y explicar criterios de selección/adaptación sin reenseñar Euler escalar.

## Escena 1 — Una trayectoria exacta como referencia

**Narración**

Tomemos una variable que decae según una ley proporcional a su estado: y prima es menos diez por y, y comienza en uno. En medio segundo, la solución exacta vale e a la menos cinco: aproximadamente cero coma cero cero seis siete cuatro. La computadora no avanza de manera continua; construye la trayectoria paso a paso. La pregunta es cuánto puede desviarse sin que esa aproximación deje de ser útil.

**Dirección visual para futura producción**

Un punto parte de y=1 y sigue una curva exponencial hasta t=0.5. Congelar el valor exacto al final, y mostrar una regla temporal con solo cinco pasos. No introducir método todavía. Pregunta en pantalla: “¿qué ocurre si solo miramos la pendiente al comienzo de cada paso?”

**Qué debe comprenderse**

El método numérico construye una trayectoria a partir de información local en pasos finitos.

**Formulación/datos que se mostrarán**

`y′=−10y, y(0)=1, 0≤t≤0.5; y(0.5)=e⁻⁵≈0.006737947.`

## Escena 2 — Heun mira el comienzo y el final previsto

**Narración**

Euler, que ya conoces, utiliza la pendiente al comienzo del paso. Heun mejora esa idea: primero hace una predicción con esa pendiente; después evalúa la pendiente en el extremo predicho y promedia las dos. La primera pendiente estima cómo empieza el cambio; la segunda corrige la dirección usando el estado al que acabamos de llegar. La actualización no es una media arbitraria: es la regla trapezoidal explícita para la pendiente.

**Dirección visual para futura producción**

Dibujar un paso h desde (t_n,y_n). La pendiente k1 genera un punto predictor al final; allí aparece k2. Trazar una recta de predicción y después el segmento corregido con la pendiente promedio. Escribir las fórmulas en dos capas, primero el predictor y luego el corrector.

**Qué debe comprenderse**

Heun utiliza dos evaluaciones de la pendiente y una corrección basada en su promedio.

**Formulación/datos que se mostrarán**

`k1=f(tn,yn); y*=yn+h k1; k2=f(tn+h,y*); yn+1=yn+h(k1+k2)/2.`

## Escena 3 — RK4 toma cuatro muestras dentro del mismo paso

**Narración**

Runge–Kutta de cuarto orden utiliza cuatro pendientes: al inicio, dos estimaciones en el punto medio y una al final. No las promedia por igual. Combina la primera y la última con peso uno, y las dos centrales con peso dos. La ponderación permite que la información del interior del paso influya en la actualización. Cuatro evaluaciones no significan cuatro veces mejor en cualquier problema; significan un método con una estructura de aproximación distinta.

**Dirección visual para futura producción**

El paso se representa como un arco de trayectoria. Cuatro marcadores se colocan en inicio, punto medio dos veces (con estados intermedios distintos) y final. Cada vector de pendiente tiene un peso visual. La combinación ponderada produce un único desplazamiento final; no dibujar cuatro trayectorias independientes.

**Qué debe comprenderse**

RK4 combina cuatro pendientes ponderadas para obtener una aproximación de orden global cuatro en problemas suaves.

**Formulación/datos que se mostrarán**

`k1,k2,k3,k4; yn+1=yn+h(k1+2k2+2k3+k4)/6.`

## Escena 4 — En el mismo problema, los errores son distintos

**Narración**

Con cinco pasos en medio segundo, Heun termina cerca de cero coma cero tres uno dos cinco. RK4 termina cerca de cero coma cero cero siete cuatro uno seis. La referencia exacta es cero coma cero cero seis siete tres ocho. Heun conserva la tendencia, pero queda más lejos; RK4 ya está mucho más cerca. No basta decir que RK4 es mejor: debemos comprobar qué ocurre cuando cambiamos el paso y cuánto cuesta obtener esa mejora.

**Dirección visual para futura producción**

Mostrar tres curvas en la misma escala y un zoom del extremo final. Anotar solo los valores finales, con igual número de cifras significativas. El punto de RK4 queda junto a la referencia; Heun queda visible por encima. Mantener la misma h=0.1 y n=5 para ambos.

**Qué debe comprenderse**

La comparación justa usa la misma ecuación, intervalo, condición inicial y paso.

**Formulación/datos que se mostrarán**

`n=5, h=0.1; Heun=0.03125; RK4≈0.00741577; exacta≈0.00673795.`

## Escena 5 — Reducir el paso revela el orden

**Narración**

Ahora duplicamos el número de pasos y volvemos a hacerlo. Para Heun, al reducir h a la mitad, el error global tiende a reducirse aproximadamente por cuatro. Para RK4, tiende a reducirse por dieciséis. Esa es la huella de sus órdenes: dos y cuatro. En el experimento concreto, los cocientes se acercan a esos factores a medida que refinamos la malla. Al principio pueden desviarse porque aún no estamos en el régimen asintótico.

**Dirección visual para futura producción**

Animar las mallas n=5,10,20,40,80; debajo, dos curvas log–log de error frente a h. Superponer pendientes guía de 2 y 4, sin afirmar que todas las primeras muestras deban caer exactamente sobre la recta. Mostrar una tabla abreviada de errores finales por n.

**Qué debe comprenderse**

El orden global se observa en la tasa con que disminuye el error al refinar el paso.

**Formulación/datos que se mostrarán**

`Heun errores: 0.0245121,0.0023570,0.0004367,0.00009706; RK4: 6.778e−4,2.673e−5,1.352e−6,7.608e−8 para n=5,10,20,40.`

## Escena 6 — Error local y global no son la misma cantidad

**Narración**

El error local pregunta qué tan lejos queda un paso si comenzamos desde el valor exacto. El error global acumula los efectos de todos los pasos anteriores. Por eso el orden local de Heun es tres, pero el orden global es dos; para RK4 son cinco y cuatro, respectivamente. El error no se controla solo mirando el último punto: hay que estudiar la trayectoria, la regularidad de la solución y el rango de pasos usado.

**Dirección visual para futura producción**

Una sola etapa exacta se separa del recorrido acumulado. En el panel superior, un error local por paso; en el inferior, la suma de errores que llega al punto final. Etiquetar O(h³) local/O(h²) global para Heun y O(h⁵)/O(h⁴) para RK4. No mostrarlo como igualdad exacta de constantes.

**Qué debe comprenderse**

La acumulación de errores explica la diferencia entre orden local y orden global.

**Formulación/datos que se mostrarán**

`Heun: local O(h³), global O(h²); RK4: local O(h⁵), global O(h⁴), bajo suavidad.`

## Escena 7 — A veces conviene dejar que el método elija el paso

**Narración**

Un paso muy pequeño puede ser costoso; uno muy grande puede perder cambios importantes. Los integradores adaptativos estiman el error local y ajustan el tamaño del paso según tolerancias relativas y absolutas. Los eventos permiten detener la integración cuando ocurre una condición, por ejemplo, cuando una variable cruza cierto umbral. Las tolerancias guían el control numérico; no son una garantía universal del error global de la solución.

**Dirección visual para futura producción**

Mostrar una malla densa en una zona de cambio rápido y una malla más abierta donde la curva es suave. Aparece un evento como línea horizontal y un punto donde la trayectoria lo cruza. Panel lateral con rtol y atol; no presentar esos valores como error global certificado.

**Qué debe comprenderse**

El control adaptativo distribuye el esfuerzo de cómputo donde el estimador local lo necesita.

**Formulación/datos que se mostrarán**

`Entrega 2: solve_ivp, rtol, atol y eventos; no prometer cota global automática.`

## Escena 8 — Elegir un método es justificar una decisión

**Narración**

En el Laboratorio 1 compararás métodos con una misma ecuación y observarás cómo cambia el error al refinar el paso. La decisión no se reduce a escoger el método con más etapas: importa la precisión requerida, el costo de evaluar la función, la suavidad de la solución y si el proceso tiene eventos o escalas rápidas. La gráfica de convergencia convierte esa elección en evidencia.

**Dirección visual para futura producción**

Volver a las dos curvas del comienzo. Presentar una ficha de decisión con precisión, costo, regularidad y eventos. Cerrar sobre un caso de trayectoria donde se pregunta: “¿qué evidencia te haría reducir el paso?”

**Qué debe comprenderse**

La selección del integrador debe justificarse por error, costo y características del problema.

**Formulación/datos que se mostrarán**

`RA2; Laboratorio 1; Entrega 2; simulador Heun/RK4.`

## Duración orientativa

Narración: **570 palabras**; locución continua aproximada de 3.93 min a 145 palabras/min. Con 7 % de pausas y retenciones, referencia aproximada: **4.21 min**. No equivale a duración de edición.
