# V016 — Cuando una aproximación se convierte en una proyección

**Curso:** Matemáticas Aplicadas III · Unidad 2  
**ID curricular:** `VID-MAIII-U2-01`  
**Bloque:** mínimos cuadrados, proyección ortogonal, residuo, ecuaciones normales, QR, ajuste y validación  
**Material principal:** Cuadernos 4–5; Laboratorio 2; Entregas 3–4; `simulador_proyecciones_ajuste.html`  
**Estado:** guion escrito; no se ha grabado voz ni producido animación.

## Pregunta narrativa

Cuando un sistema tiene más ecuaciones que incógnitas, las mediciones no siempre pueden satisfacerse exactamente. ¿Qué significa, geométricamente, escoger la mejor respuesta? Seguiremos el mismo vector de observaciones desde los puntos del plano hasta un espacio de tres dimensiones. Allí veremos que mínimos cuadrados no “promedia errores” de manera misteriosa: proyecta un vector sobre el espacio de predicciones posibles y deja un residuo perpendicular.

---

## Escena 1 — Tres observaciones que ninguna recta puede satisfacer

**Narración**

Tomemos tres observaciones: cuando la entrada vale uno, la salida observada es dos; cuando vale cero, la salida es menos uno; y cuando vale menos uno, la salida vuelve a ser dos. Son datos sintéticos, elegidos para que podamos seguir cada número sin confundir el ejemplo con una medición experimental.

Busquemos una recta. ¿Puede pasar por los tres puntos? No. Si intentamos ajustar primero dos, el tercero queda fuera; si movemos la recta para acercarnos al tercero, cambian los otros dos residuos. La pregunta ya no es cómo resolver tres ecuaciones exactamente, sino qué recta deja el menor error total.

Sumar los residuos con signo permitiría que uno positivo cancelara a otro negativo. Por eso usaremos cuadrados: cada desviación contribuye de manera no negativa y las desviaciones grandes pesan más.

**Dirección visual**

Abrir con el plano cartesiano vacío. Colocar, uno a uno, los puntos `(1,2)`, `(0,-1)` y `(-1,2)`. Dibujar dos rectas que pasan por pares distintos y dejar visible que ninguna pasa por los tres. Probar una recta horizontal `y=1` pero no llamarla todavía óptima. Al final, dibujar segmentos verticales desde cada punto a esa recta, con signos `+1`, `−2`, `+1`. Mantener el sistema x-y y sus escalas fijos.

## Escena 2 — El mismo ajuste visto como un vector en R³

**Narración**

Ahora no cambiaremos los datos; cambiaremos la forma de mirarlos. En vez de guardar las tres salidas en tres puntos separados, las reunimos en un vector: dos, menos uno, dos. Ese vector vive en el espacio de observaciones, que aquí es R³.

Toda recta del modelo tiene dos parámetros: una ordenada al origen y una pendiente. La matriz de diseño contiene una columna de unos y otra con las entradas uno, cero y menos uno. Al multiplicarla por un vector de parámetros obtenemos las tres predicciones simultáneamente.

Las predicciones posibles son combinaciones de las dos columnas de esa matriz. Como son independientes, generan un plano que pasa por el origen dentro de R³. Nuestro vector de datos no está en ese plano: por eso no existe una solución exacta. La mejor predicción será el punto del plano más cercano al vector observado.

**Dirección visual**

Retirar los ejes x-y y rotular la transición: «misma información; otro espacio». Construir tres ejes `Observación 1`, `Observación 2`, `Observación 3`. Mostrar `A=[[1,1],[1,0],[1,-1]]`, separar sus columnas `c₁=(1,1,1)` y `c₂=(1,0,−1)`, y barrer todas sus combinaciones lineales hasta formar el plano `C(A)`. Colocar `b=(2,−1,2)` fuera del plano. No mezclar estos ejes con la entrada x ni la salida y del gráfico anterior.

## Escena 3 — La proyección y el residuo perpendicular

**Narración**

Imaginemos una esfera centrada en el vector observado. Su radio mide la distancia a los puntos del plano. Reducimos ese radio. La esfera toca el plano por primera vez en un único punto: esa tangencia es la proyección, la mejor predicción posible.

En este ejemplo, los parámetros son uno y cero. La proyección es el vector uno, uno, uno. El residuo —definido aquí como observado menos proyectado— es uno, menos dos, uno. No es un vector cualquiera: es perpendicular al plano. Por eso su producto interno con cada columna de la matriz es cero.

La norma del residuo es la distancia mínima; su cuadrado es seis. Si nos moviéramos a cualquier otro punto del plano, aparecería una componente adicional dentro del plano y la distancia total sería mayor. Es Pitágoras trabajando en el espacio de observaciones.

**Dirección visual**

La esfera se contrae alrededor de `b` hasta su primera tangencia con el plano en `p=(1,1,1)`. Dibujar `r=b−p=(1,−2,1)` desde p hasta b, perpendicular al plano. Mostrar después el normal `n=(1,−2,1)` —coincide con r en este ejemplo— y los dos productos internos nulos. Panel lateral: `x̂=(1,0)`, `p=(1,1,1)`, `r=(1,−2,1)`, `||r||²=6`, `Aᵀr=(0,0)`. Incluir una miniatura del gráfico x-y: la recta `y=1` y los mismos residuos verticales. La miniatura se etiqueta «vista de datos»; el 3D se etiqueta «espacio de observaciones».

## Escena 4 — De la geometría a la suma de cuadrados

**Narración**

La perpendicularidad no es solamente una imagen bonita. Nos da una condición algebraica. El residuo tiene producto interno cero con todas las columnas de la matriz; escrito de una vez, eso es `A` transpuesta por el residuo igual a cero.

Sustituimos el residuo por datos observados menos predicciones y obtenemos las ecuaciones normales. Pero hay otra puerta de entrada: escribimos la suma de residuos cuadrados como una función de los dos parámetros. Sus curvas de nivel son elipses; el centro de esas curvas es el mínimo. Allí el gradiente de la función se anula y llegamos a la misma ecuación.

Así conectamos tres objetos: el vector observado, su proyección sobre el espacio columna y el mínimo de una función de dos parámetros. Son representaciones distintas de una misma decisión.

**Dirección visual**

Partir del ángulo recto y escribir `Aᵀr=0`, luego `Aᵀ(b−Ax̂)=0` y finalmente `AᵀA x̂=Aᵀb`. En una segunda cámara —ahora en el espacio de parámetros `(intercepto, pendiente)`— dibujar `φ(θ)=½||Aθ−b||²` con curvas de nivel cerradas y marcar `x̂=(1,0)` en el centro. No llamar descenso de gradiente a este razonamiento: aquí se muestra la condición geométrica y analítica del óptimo.

## Escena 5 — Por qué QR importa después de encontrar el óptimo

**Narración**

Las ecuaciones normales describen el óptimo, pero formar la matriz `A` transpuesta por `A` puede empeorar el condicionamiento: el número de condición en norma dos se eleva al cuadrado cuando las columnas tienen rango completo.

Por eso el cuaderno compara esa ruta con la factorización QR. La matriz se escribe como `Q` por `R`: las columnas de `Q` son ortonormales y `R` es triangular superior. En lugar de resolver directamente las ecuaciones normales, resolvemos un sistema triangular con `Q` transpuesta por los datos como lado derecho.

La geometría de la proyección no cambia. Lo que cambia es la estabilidad de la ruta de cálculo. QR no cura un problema mal condicionado, pero evita agravar innecesariamente el problema al formar `AᵀA`.

**Dirección visual**

Mostrar dos rutas desde el mismo conjunto de datos: `AᵀA x=Aᵀb` y `A=QR → Rx=Qᵀb`. Apretar progresivamente el ángulo entre columnas de una matriz ilustrativa y mostrar el crecimiento de `κ(A)` y `κ(AᵀA)`. No afirmar que QR hace bien condicionado a un problema intrínsecamente sensible.

## Escena 6 — La familia de curvas también cambia el ajuste

**Narración**

Hasta ahora hemos elegido una recta. Pero la forma del modelo también es una decisión. Si agregamos columnas con potencias de la entrada, podemos ajustar una parábola o un polinomio de mayor grado. El modelo sigue siendo lineal respecto de sus coeficientes, aunque la curva sea no lineal respecto de x.

Con más flexibilidad, el error de entrenamiento puede bajar. Pero eso no demuestra que el modelo describa mejor el fenómeno. Una curva demasiado compleja puede seguir el ruido de los datos que ya vio y fallar cuando recibe observaciones nuevas.

**Dirección visual**

Mantener un conjunto sintético reproducible generado en el Cuaderno 5. Mostrar una recta, un cúbico y un polinomio de grado ocho sobre los mismos puntos. Separar visualmente error de entrenamiento y error de validación; la complejidad aumenta, pero la calidad predictiva no mejora necesariamente.

## Escena 7 — La validación revela lo que el ajuste no ve

**Narración**

En el experimento reproducible del cuaderno, los datos se generan a partir de una función seno con ruido. Se separan en entrenamiento, validación y prueba. Los modelos se ajustan únicamente con entrenamiento; la validación ayuda a seleccionar la complejidad y el conjunto de prueba queda reservado para una evaluación final.

En esta realización, el modelo cúbico obtiene un error de validación menor que la recta y ligeramente menor que el polinomio de grado ocho. El polinomio de grado ocho ajusta mejor los datos de entrenamiento, pero no gana cuando aparecen datos que no participaron en el ajuste.

No es una ley universal que los polinomios cúbicos sean mejores. Es una demostración de que el error que minimizamos depende del conjunto que utilizamos, y que necesitamos evidencia separada para hablar de generalización.

**Dirección visual**

Reproducir exactamente `x=linspace(−2,2,80)`, `y=sin(1.4x)+0.12·ruido`, semilla 77, división `random_state=12` y grados 1, 3 y 8. Identificar entrenamiento, validación y prueba con símbolos distintos. Mostrar MSE de cada conjunto; los números exactos quedan en pantalla, no se leen todos en voz alta. Etiquetar claramente que los datos son sintéticos.

## Escena 8 — Una proyección explica la mejor aproximación; la validación decide si confiar

**Narración**

La geometría nos enseñó qué significa la mejor aproximación dentro de una familia lineal: proyectar el vector de datos sobre el espacio de predicciones posibles. La factorización QR nos dio una ruta numérica más estable para calcularla. Y la validación nos recordó que minimizar el error observado no garantiza predecir bien lo que todavía no hemos visto.

En el Laboratorio 2 podrás cambiar datos y explorar cómo se mueve la proyección. En las Entregas 3 y 4 se amplía el trabajo hacia la construcción y validación de modelos. La pregunta no es solo qué curva se ajusta mejor; es qué criterio minimiza, qué información conserva y qué evidencia permite confiar en ella.

**Dirección visual**

Volver brevemente a la proyección 3D y luego al conjunto de datos dividido. Cerrar con la secuencia `datos → espacio de predicciones → proyección → validación`. Dejar en pantalla: «¿Qué evidencia tienes de que el ajuste generaliza?».
