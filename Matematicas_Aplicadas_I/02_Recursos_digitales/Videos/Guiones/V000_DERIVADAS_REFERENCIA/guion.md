# V000 — Cuando la frecuencia cambia demasiado rápido

**Curso:** Matemáticas Aplicadas I · **Unidad operativa del catálogo:** 2 · **ID curricular:** `VID-MAI-U2-01` · **RA:** RA3.  
**Estado:** piloto de referencia; guion de trabajo revisado v1.5. No es un máster final ni una instrucción de regrabación.

> Solo los párrafos bajo **Narración** forman parte de la voz. Las indicaciones visuales, ecuaciones y notas de fidelidad no se pronuncian. La secuencia del apagón es una reconstrucción explicativa basada en informes oficiales; no es una recreación operativa segundo a segundo.

## Pregunta central e intención narrativa

¿Cómo puede una red eléctrica reaccionar no solo a cuánto vale la frecuencia, sino a la rapidez con que está cambiando? El episodio sigue la perturbación británica del 9 de agosto de 2019 para distinguir valor y tasa de cambio. La derivada aparece cuando la secante entre mediciones se convierte en una pendiente instantánea; RoCoF ofrece el caso físico de una tasa, mientras LFDD responde a un umbral de frecuencia. El cierre conecta la lectura de pendientes con la función de costo del Laboratorio 2 y prepara V005.

## Guion por escenas

### Escena 1 — La red no espera a que el valor llegue al límite

**Narración**

A las cuatro y cincuenta y dos de la tarde del nueve de agosto de dos mil diecinueve, un rayo provocó una falla breve en una línea de transmisión de Gran Bretaña. La línea se protegió y la falla se despejó en milisegundos. Sin embargo, casi al mismo tiempo, varias fuentes de generación dejaron de aportar energía y la frecuencia comenzó a caer.

Lo decisivo no fue únicamente el valor que marcaba el medidor. También importaba qué tan rápido cambiaba. ¿Cómo puede una protección distinguir una caída moderada de una caída demasiado rápida? Para responder, necesitamos una idea del cálculo: la pendiente.

**Dirección visual**

Abrir con una secuencia contenida: reloj 16:52:33, relámpago, esquema de línea que se despeja y medidor de frecuencia que empieza a descender. No reconstruir una sala de control real ni atribuir a una sola protección todos los disparos. La pregunta aparece antes de revelar la palabra «derivada».

**Fidelidad**: Ofgem sitúa el rayo a las 16:52:33 y el despeje de la falla en aproximadamente 80 ms. La apertura no debe sugerir que la línea quedó fuera de servicio de forma prolongada.

### Escena 2 — Un valor y una rapidez cuentan historias distintas

**Narración**

Una frecuencia puede estar por debajo de su valor habitual y, aun así, estar recuperándose. También puede estar cerca de lo normal y caer con una rapidez preocupante. El número que muestra el medidor responde «¿cuánto vale ahora?». La tasa de cambio responde otra pregunta: «¿qué tan rápido se está moviendo ese valor?».

La frecuencia se mide en hercios. Su tasa de cambio se mide en hercios por segundo. No son dos formas de escribir la misma cantidad: una describe un estado; la otra, cómo evoluciona ese estado.

**Dirección visual**

Dos paneles sincronizados: a la izquierda, un valor instantáneo que se mantiene fijo; a la derecha, dos señales que pasan por el mismo valor pero tienen pendientes diferentes. La cámara debe detenerse en la diferencia entre altura e inclinación, no en decoraciones de la red.

**Fidelidad**: no comparar Hz y Hz/s como magnitudes intercambiables. Mantener unidades visibles en todos los rótulos.

### Escena 3 — De una secante a la derivada

**Narración**

Un instrumento no observa una señal en todos los instantes posibles. Registra muestras. Si tomamos dos lecturas, podemos calcular cuánto cambió la frecuencia y dividirlo por el tiempo transcurrido. Esa razón es la pendiente de una secante.

Al acercar los instantes de medición, la secante puede aproximarse a la tangente de la curva. Cuando existe el límite correspondiente, obtenemos la derivada: la tasa de cambio instantánea.

Un relé real no recibe una derivada escrita en una pizarra. Trabaja con señales medidas, procesamiento, filtros y lógica de protección. La diferencia finita nos ayuda a comprender la idea, pero no pretende describir por completo el algoritmo de cada dispositivo.

**Dirección visual**

Mostrar una señal con dos muestras, construir la secante y reducir el intervalo. La pendiente se transforma hacia la tangente. Después, recuperar la señal muestreada y el cociente discreto para recordar que una medición real trabaja con muestras y ventanas finitas.


f'(t)=\lim_{h\to0}\frac{f(t+h)-f(t)}{h}

**Fidelidad**: usar la definición de derivada solo bajo las condiciones de existencia del límite. La forma discreta `Δf/Δt` es una aproximación didáctica; no afirmar que todos los relés usan solo dos muestras.

### Escena 4 — La primera perturbación y el umbral de RoCoF

**Narración**

En el evento británico, la primera pérdida no tuvo una sola causa. Unos ciento cincuenta megavatios de generación distribuida dejaron de aportar potencia tras una protección por desplazamiento vectorial. Casi al mismo tiempo, Hornsea uno redujo su generación y una unidad de vapor de Little Barford se desconectó. En conjunto, las pérdidas iniciales superaron los mil ciento treinta megavatios en alrededor de un segundo.

La frecuencia cayó con una rapidez superior a cero coma ciento veinticinco hercios por segundo. Ese es el umbral de RoCoF que importa para nuestra historia: una tasa, no un valor de frecuencia. Ofgem estimó que entre trescientos cincuenta y cuatrocientos treinta megavatios adicionales de generación distribuida se dispararon por protecciones antiguas sensibles a esa rapidez de cambio.

**Dirección visual**

Una línea de tiempo con tres capas separadas: vector shift ≈150 MW; Hornsea 1 −737 MW; Little Barford vapor −244 MW. Después, una banda marcada `RoCoF > 0.125 Hz/s` y una anotación «350–430 MW adicionales estimados». La voz no debe leer cada cifra de la pantalla.

**Fidelidad**: los 150 MW no son RoCoF; vector shift responde a desplazamiento angular/fase de tensión. Los 350–430 MW son una estimación, no una medición exacta. Las pérdidas iniciales >1,130 MW son la suma de 150+737+244, pero no sumar esa suma con el rango estimado como si fuera una única medición simultánea. El umbral se expresa en Hz/s.

### Escena 5 — La caída se frena… y después vuelve a caer

**Narración**

La frecuencia no siguió cayendo sin interrupción. La respuesta automática frenó la primera caída cerca de cuarenta y nueve coma uno hercios, alrededor de veinticinco segundos después de la falla. Luego se recuperó parcialmente y alcanzó una meseta cercana a cuarenta y nueve coma dos hercios.

Pero aproximadamente un minuto después de la perturbación, una turbina de gas de Little Barford perdió otros doscientos diez megavatios. La frecuencia volvió a descender. Cerca de cuarenta y nueve hercios se registró además una reducción neta de generación de unos doscientos megavatios, cuya causa exacta no pudo identificarse con certeza.

Cuando la frecuencia cayó por debajo de cuarenta y ocho coma ocho hercios, se activó el esquema automático de desconexión de demanda, LFDD.

**Dirección visual**

La curva cronológica debe tener cuatro fases explícitas: caída inicial; frenado alrededor de 49.1 Hz; recuperación/meseta alrededor de 49.2 Hz; segundo descenso después de la pérdida de GT1A de 210 MW y la reducción adicional alrededor de 49 Hz. Solo entonces aparece la línea umbral de 48.8 Hz y se ilumina LFDD.

**Fidelidad**: los tiempos y valores son los reportados por Ofgem. La reducción cercana a 200 MW alrededor de 49 Hz tiene causa no identificada con precisión; no atribuirla categóricamente a una unidad específica.

### Escena 6 — LFDD mira el valor, no la pendiente

**Narración**

Aquí aparecen dos mecanismos que no debemos confundir. RoCoF responde a la rapidez con que cambia la frecuencia. LFDD se activa cuando la frecuencia cruza un umbral de valor: cuarenta y ocho coma ocho hercios.

El informe final de Ofgem registra ochocientos noventa y dos megavatios de demanda neta desconectada en las redes locales. El informe técnico contemporáneo de ESO recoge novecientos treinta y un megavatios reportados por los operadores de distribución. Son cifras con bases de registro distintas; no se suman ni se sustituyen una por otra.

Y hay otra diferencia: el sistema de transmisión observó una reducción neta mucho menor, porque también se perdió generación distribuida. Demanda desconectada y generación que deja de producir no son la misma magnitud.

**Dirección visual**

Separar en tres paneles no aditivos: (1) RoCoF `Hz/s`; (2) LFDD `48.8 Hz`; (3) dos registros publicados: `892 MW netos, Ofgem final` y `931 MW reportados por DNO, ESO técnico`. Añadir una nota secundaria sobre ≈350 MW observados desde transmisión y la interpretación de generación distribuida adicional. Nunca utilizar una barra apilada que sugiera sumas.

**Fidelidad**: 892 MW corresponde a demanda neta desconectada en redes locales en el informe final de Ofgem; 931 MW corresponde al valor de demanda reportado por DNO en el informe técnico ESO. El ≈350 MW visto desde transmisión es otra base de observación. No confundir estos valores ni presentarlos como mediciones equivalentes.

### Escena 7 — Leer la curva también exige mirar el ruido

**Narración**

La curva de frecuencia cuenta una historia, pero las mediciones reales no son una línea perfecta. Cada lectura puede contener ruido. Si usamos una ventana demasiado corta, la estimación de la pendiente puede reaccionar a fluctuaciones pequeñas. Si usamos una ventana demasiado amplia, la respuesta puede llegar tarde y ocultar un cambio rápido.

Por eso estimar una tasa de cambio exige equilibrar resolución temporal y sensibilidad al ruido. No existe una ventana universal que sea óptima para todos los sensores, señales y sistemas de protección.

**Dirección visual**

Usar la misma señal de frecuencia, ahora con puntos de muestreo y ruido sintético añadido. Comparar una ventana corta y una larga: la primera produce una pendiente más nerviosa; la segunda suaviza, pero retrasa la respuesta. Rotular «señal sintética para explicar el muestreo»; no insertar datos COVID ni fechas ajenas al evento.

**Fidelidad**: los datos de ruido son sintéticos. No mostrar un intervalo óptimo numérico ni un mínimo de 0.02 s sin un modelo reproducible con parámetros y fuente. El promedio móvil es un suavizado de ventana, no la derivada instantánea.

### Escena 8 — La pendiente también permite leer un costo

**Narración**

La misma idea sirve para estudiar una decisión. En el Laboratorio dos se modela el costo de operar una bomba como `J(q)=0,4q²+50/q`. Su derivada es `J'(q)=0,8q−50/q²`: indica cómo cambia el costo cuando modificamos el caudal.

En `q=2`, la pendiente vale menos diez coma nueve; cerca de ese punto, aumentar el caudal reduce el costo. En `q=5`, vale dos; allí, aumentarlo eleva el costo. Esa lectura del signo es una parte de la decisión, no la solución completa.

En el laboratorio definirás el intervalo de caudal admisible, compararás la búsqueda numérica del mínimo con la condición de primer orden y observarás cómo cambian la decisión y el costo al variar los parámetros del modelo. La recomendación deberá respetar las restricciones y explicar qué información haría falta para usarla en una planta real.

**Dirección visual**

Transformar la señal de frecuencia en la curva `J(q)`. Mostrar dos tangentes: una descendente en q=2 con J′(2)=−10.9 y otra ascendente en q=5 con J′(5)=2. No revelar aún el punto mínimo. El cursor recorre la curva y deja la pregunta de optimización.

**Fidelidad**: utilizar los valores del Laboratorio 2. No asignar unidades físicas que el laboratorio no especifica. No anticipar el valor óptimo de V005.

### Escena 9 — La pregunta correcta depende de lo que cambia

**Narración**

Una frecuencia puede estar baja y recuperándose; otra puede estar cerca de su valor habitual y cayendo con rapidez. Una pendiente no es el valor de una señal: describe cómo cambia.

En el Laboratorio dos usarás esa lectura para analizar el costo de operación de una bomba, comparar métodos de búsqueda y justificar un caudal dentro de un intervalo admisible. La derivada convierte la pendiente en información para decidir; los datos y las restricciones determinan si esa decisión tiene sentido en la aplicación.

**Dirección visual**

Volver a la curva de frecuencia y superponer una tangente en dos momentos: caída pronunciada y meseta. Terminar con la misma línea visual de V005, donde la pendiente se interpreta como cambio del costo.

**Fidelidad**: cierre conceptual sin introducir una nueva aplicación ni un nuevo método.

## Cierre editorial y de documentación

- El ID y la unidad operativa se conservan como aparecen en el catálogo; el rótulo de unidad no necesita pronunciarse en la voz.
- La biblia de voz identifica a Andrés como voz aprobada; la ficha histórica que menciona Kokoro `em_alex` se conserva como antecedente no vigente. No se graba ni sintetiza voz en esta etapa.
- La escena 5 y la 6 separan cronología y mecanismos para evitar una pared de cifras.
- No se modifica el máster piloto ni se producen escenas nuevas, animatics o renders.
