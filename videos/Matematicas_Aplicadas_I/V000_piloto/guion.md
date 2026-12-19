# Guion de narración — V000

## 1. Hook: el sistema se protege (00:00–00:31)

**Narración**

Son las cuatro y cincuenta y dos de la tarde. En una red que abastece a millones de personas, un rayo toca una línea de transmisión. La línea se protege y vuelve a operar. Pero, casi al mismo tiempo, dos grandes fuentes de generación dejan de aportar energía. La frecuencia empieza a caer. Y entonces ocurre algo inesperado: más generación se desconecta al detectar que la frecuencia está cambiando demasiado rápido.

¿Cómo puede un aparato decidir eso a partir de dos lecturas? La respuesta empieza con una pendiente.

**Visual y sonido**

Fondo casi negro. Una red eléctrica dibujada como un mapa vivo: subestaciones que laten, líneas por donde viajan pulsos, turbinas eólicas y una central conectadas a la red. Un relámpago ilumina una línea; el diagrama se sacude, dos aportes caen y un medidor analógico de frecuencia pierde estabilidad. Un relé calcula entre dos muestras; aparece una isla de generación distribuida que se separa. Cortamos a silencio justo antes de revelar el concepto. Datos y tiempos representados en forma esquemática, no como reconstrucción literal.

## 2. Identidad del curso (00:32–00:42)

**Cortinilla sonora original:** dos pulsos breves y un tono que se estabiliza; alrededor de dos segundos.

**Narración**

Unidad uno de Matemáticas Aplicadas. Hoy vamos a seguir una idea del cálculo hasta una decisión de ingeniería: cuánto está cambiando una señal y qué hacemos con esa información.

**Visual**

Las líneas de la red se convierten en dos puntos sobre una señal. Una recta los une y se transforma gradualmente en la tangente. Rótulo de unidad integrado a la escena, no diapositiva fija.

## 3. De la secante a la decisión (00:43–01:27)

**Narración**

Imagina una señal que muestra la frecuencia de una red a lo largo del tiempo. El instrumento no observa todos los instantes: toma muestras. Entre dos lecturas, la pendiente es el cambio de frecuencia dividido por el tiempo transcurrido.

En el dibujo, separamos las muestras: la secante cambia de inclinación. Reducimos el intervalo y la secante se acerca a la tangente. En el límite aparece la derivada, la rapidez de cambio en ese instante.

Pero un relé no recibe un límite matemático. Recibe números, separados por un periodo de muestreo. Esa diferencia importa: la aproximación tiene que ser suficientemente rápida para reaccionar y suficientemente estable para no confundir ruido con una emergencia.

**Visual**

Una señal recorre la pantalla como una cinta de medición. Un sensor toma muestras luminosas. Líneas secantes conectan pares de muestras; una cámara virtual se acerca y el segmento gira hacia la tangente. La etiqueta \(\Delta f/\Delta t\) se convierte en \(df/dt\), y luego vuelve a la forma discreta \((f_k-f_{k-1})/\Delta t\) al aparecer el relé real.

## 4. La misma idea en seis lugares (01:28–02:03)

**Narración**

La pendiente aparece cada vez que preguntamos qué tan rápido cambia algo.

En una red, la pendiente de la energía acumulada es potencia.

En un circuito, la corriente describe cómo cambia la carga.

En control, una señal de cambio ayuda a corregir el rumbo.

En mecánica, derivar posición da velocidad, y derivar otra vez da aceleración.

En un reactor químico, la concentración revela la velocidad de reacción.

Y al entrenar un modelo, el gradiente indica hacia dónde puede bajar la pérdida.

Seis sistemas distintos. La misma pregunta: ¿cuánto cambia una cantidad cuando avanza otra?

**Visual**

Montaje continuo de seis microescenas: rueda de medidor que acumula energía y aguja de potencia; condensador que carga y flechas de corriente; dron que corrige trayectoria con una señal de control; esfera que se mueve y deja estelas de posición/velocidad; reactor transparente con partículas que reaccionan; esfera que desciende por un relieve de pérdida. Cada escena entrega una línea luminosa a la siguiente y conserva un elemento visual común: dos muestras y su pendiente.

## 5. Caso de la red británica (02:04–03:42)

**Narración**

Volvamos al nueve de agosto de dos mil diecinueve. El rayo no fue toda la historia: la línea se despejó, pero coincidieron pérdidas de generación en Hornsea y Little Barford.

Al caer la frecuencia, una protección llamada RoCoF —rapidez de cambio de frecuencia— detectó una variación grande.

Los informes estiman que unos trescientos cincuenta megavatios de generación distribuida se desconectaron por RoCoF.

Más tarde, al caer la frecuencia por debajo de cuarenta y ocho coma ocho hercios, actuó el deslastre automático de demanda. El operador reportó novecientos treinta y un megavatios de demanda desconectada.

El relé no dibuja una tangente perfecta. Compara lecturas: frecuencia ahora menos frecuencia antes, dividido por el tiempo entre ambas. Eso es una secante aplicada a datos.

Si usa una ventana muy corta, responde deprisa, pero el ruido puede exagerar la pendiente.

Si la ventana es larga, la medida se suaviza, pero puede reaccionar tarde.

Hay otra protección que conviene no confundir con RoCoF. El desplazamiento vectorial observa un salto del ángulo de fase, no la pendiente de la frecuencia. En equipos antiguos se usó históricamente un umbral de seis grados.

A veces se compara con veinte grados, pero esa cifra corresponde al ride-through de IEEE 1547-2018, otra norma y otro contexto. No significa que Gran Bretaña recomendara configurar RoCoF a veinte grados.

La lección no es «hacer la ventana lo más pequeña posible». Es medir con una ventana apropiada, entender qué protección está actuando y conocer los límites del instrumento.

**Visual**

La red animada se reconstruye como una secuencia esquemática con rótulos «pérdida de generación», «RoCoF: Δf/Δt» y «LFDD: demanda». El medidor dibuja muestras antes/después y su secante. En una escena separada, una rueda/fasor cambia de ángulo; se etiqueta VECTOR SHIFT y se contrasta con la lectura de frecuencia ROCOF. Las cifras aparecen junto al evento exacto que describen, con nota visual «estimación del informe» cuando corresponda.

## 6. Casos diarios y promedio de siete días (03:43–04:24)

**Narración**

La misma idea sirve para leer una epidemia. Si trazamos casos acumulados, su pendiente representa cuántos casos nuevos se notifican por unidad de tiempo. Pero los reportes diarios pueden oscilar por retrasos y ciclos semanales; un lunes puede reunir notificaciones atrasadas del fin de semana.

Un promedio móvil de siete días reduce esa oscilación. Visto sobre la curva acumulada, equivale a medir la pendiente de una secante que abarca una semana: el cambio total de casos acumulados dividido por siete días.

La curva que ves aquí es sintética: la inventamos para mostrar el efecto del calendario, no son casos reales ni una afirmación epidemiológica.

**Visual**

Una cinta transportadora lleva fichas de casos a una pila acumulada. Las entregas llegan en pulsos irregulares durante la semana; una ventana móvil de siete casillas las promedia y mueve una aguja de tendencia. Se muestran claramente las etiquetas «datos sintéticos», «casos acumulados» y «promedio diario en 7 días».

## 7. ¿Cuánto conviene acercarse? (04:25–05:18)

**Narración**

Hasta aquí podría parecer que debemos hacer cada vez más pequeño el intervalo. Con datos perfectos, la secante se acerca a la tangente. Pero una medición real también trae ruido.

Al estimar una pendiente, el error de aproximación suele bajar cuando reducimos el intervalo. En cambio, el ruido de las lecturas se divide por ese intervalo: cuanto más pequeño, más puede amplificarse. Sumamos ambos efectos y aparece un compromiso. Ni la ventana más grande ni la más pequeña tiene por qué ser la mejor.

Mira el laboratorio simulado. La partícula representa el error total. En este ejemplo sintético, el mínimo aparece cerca de dos centésimas de segundo. Ese valor depende de la señal, el sensor y el nivel de ruido; no es una regla para todos los sistemas.

Elegir el intervalo es una decisión de ingeniería: cambia con lo que medimos y con el instrumento que tenemos.

**Visual**

Un técnico animado ajusta una perilla de intervalo. Una señal ideal y una señal ruidosa se separan en capas. Al disminuir el intervalo, una cinta métrica reduce el error de aproximación, mientras el ruido se amplifica en un segundo canal. Ambos canales se combinan en una superficie animada con un valle; una partícula rueda hasta el mínimo. Rótulo permanente: «simulación sintética; mínimo ilustrativo».

## 8. Cierre y puente al laboratorio (05:19–05:51)

**Narración**

Quédate con tres ideas.

Una: la derivada describe una rapidez de cambio y se estima en la práctica con secantes sobre datos muestreados.

Dos: el intervalo de muestreo influye en el equilibrio entre aproximación, ruido y rapidez de respuesta.

Y tres: en el Laboratorio uno vas a explorar esa sucesión de secantes, fijar un criterio de error épsilon y escribir el código que lo comprueba.

Antes de programar, prueba el simulador: cambia el intervalo y observa qué mejora y qué empeora. La pregunta que nos llevamos es esta: ¿qué tan cerca basta?

**Visual**

Las seis microescenas regresan como nodos conectados por una curva. La partícula del laboratorio se transforma en un cursor que mueve el intervalo de las secantes. Aparece la consigna del laboratorio y queda en pantalla una pausa para pensar.

---

**Notas de producción:** voz conversacional, no lectura de diapositivas; las indicaciones visuales no se narran. Tiempos provisionales: ajustar con voz real/sintética. Evitar presentar el video como reconstrucción documental exacta; las gráficas del evento serán esquemáticas y las de COVID/error, sintéticas.
