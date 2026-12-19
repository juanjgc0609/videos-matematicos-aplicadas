# V001 — La integral: sumar lo que cambia

## Dirección general

Duración objetivo: aproximadamente seis minutos; se permite una extensión breve si ayuda a explicar con calma y dejar tiempo de lectura. Voz Andrés, curiosa, interpretativa y con energía clara; sin susurrar ni correr. Sin subtítulos ni presentador. Las fórmulas se renderizan con LaTeX real y se anclan al instrumento, curva o medida que explican. El hilo narrativo es una pregunta: cuando solo medimos una tasa cambiante, ¿cómo reconstruimos el total y cómo sabemos si nuestra aproximación basta?

El syllabus oficial ubica la integración en la Unidad 3: operadores integrales, tasas de cambio y condiciones iniciales. La secuencia combina una intuición inicial, la construcción cuidadosa de particiones y rectángulos, y tres ejemplos que ponen a prueba ideas distintas: elección de n, condición inicial y tasas que suben y bajan. Las aplicaciones y cifras heredadas son referencias complementarias, no el temario oficial; validarlas con los Cuadernos Colab oficiales o con el profesor. El movimiento, las unidades y las cifras deben sincronizarse con la narración; incluir pausas breves de predicción.

## 1. Un viaje fácil… hasta que deja de serlo

**Narración**

Un auto viaja a cuarenta kilómetros por hora durante dos horas. Si esa lectura no cambia, multiplicamos cuarenta por dos: ochenta kilómetros. Cuando el límite avanza, el área bajo la línea crece junto con el odómetro. Pero si la velocidad cambia, el área ya no es un rectángulo. ¿Cómo sumamos el recorrido? Esa pregunta nos lleva al viaje real. El odómetro suma cada tramo: cuarenta kilómetros por hora durante una hora son cuarenta kilómetros. La altura fija produce incrementos iguales.

**Visual y ritmo**

Un auto recorre el cuadro; la lectura se fija en 40 km/h mientras un reloj avanza dos horas. En la gráfica se dibuja primero la velocidad constante. Un límite móvil recorre el eje temporal y va llenando el área debajo de la línea mientras un odómetro marca el acumulado. La base es el tiempo y la altura es la velocidad. La línea se curva al preguntar por el viaje real. No mantener el auto a 60 km/h: 40 unifica la escala con el ejemplo que sigue.

## 2. Medimos tasas; los totales se acumulan

**Narración**

En Matemáticas Aplicadas queremos responder algo concreto: si medimos qué tan rápido cambia una cantidad, ¿cómo reconstruimos cuánto cambió en total? Un medidor eléctrico muestra potencia, pero la energía sigue acumulándose. Un caudalímetro indica cuánta agua entra por hora, no cuánta hay en el tanque. El velocímetro da rapidez, no el recorrido completo; y una tasa de nacimientos menos muertes ayuda a entender cómo cambia una población. En todos los casos medimos una tasa y buscamos el totalizador. Volvamos al auto. Durante dos horas, la velocidad sube de veinte a cuarenta kilómetros por hora. El modelo la representa con veinte más cinco por el tiempo al cuadrado. Si congelamos la lectura inicial, calculamos cuarenta kilómetros; si usamos la final todo el viaje, ochenta. Ninguna cuenta describe lo que pasó entre esos extremos. ¿Cuál se acercará más? Potencia y energía; caudal y volumen: cada pareja conecta una tasa con un acumulado. La integral une ambas lecturas.

**Visual y ritmo**

La aguja del velocímetro se convierte, con el mismo giro, en un medidor de potencia y luego en un caudalímetro. Los totalizadores quedan en «¿cuánto?» y una pequeña marca indica «inicio». Vuelve el auto y aparece centrada la curva `v(t)=20+5t^2`, `0\le t\le2`, con ejes y unidades. Se iluminan dos rectángulos de ancho dos horas: 20×2=40 km y 40×2=80 km. Pausa predictiva de 3 s, sin música; luego enfocar las dos horas como un intervalo demasiado ancho.

## 3. Cortar el tiempo para estimar el viaje

**Narración**

Probemos con cuatro intervalos iguales. Las dos horas se dividen en tramos de media hora. En cada tramo, usamos una lectura de velocidad como si se mantuviera constante: así una curva se convierte en rectángulos, y cada rectángulo significa velocidad por tiempo, es decir, kilómetros. En el primero, veinte kilómetros por hora durante media hora son diez kilómetros. Después, las alturas cambian con la velocidad. Si usamos la lectura al comienzo de cada tramo, la suma da cuarenta y ocho coma setenta y cinco kilómetros; con las lecturas del final, cincuenta y ocho coma setenta y cinco. Mira los bordes: como la curva aumenta, los rectángulos izquierdos dejan pedacitos sin contar y los derechos se pasan. El recorrido verdadero queda entre ambas sumas. ¿Cómo lo estrechamos?

**Visual y ritmo**

Una regla de tiempo se divide en cuatro; los cortes se pliegan sobre el eje horizontal de la gráfica. Los rectángulos se construyen uno por uno y quedan unidos al eje y a su intervalo. Mostrar `\Delta t=0.5\,\mathrm h` y `20\,\frac{\mathrm{km}}{\mathrm h}\times0.5\,\mathrm h=10\,\mathrm{km}`; las unidades se cancelan al iluminar el primer bloque. Alternar suma izquierda azul y derecha naranja. Al oír «¿Cómo acercamos ambas?», mantener la narración aprobada y responder visualmente con una tercera construcción: transformar cada altura al centro del subintervalo, marcar esos cuatro puntos y mostrar `M_4=0.5\,\mathrm h[v(0.25)+v(0.75)+v(1.25)+v(1.75)]≈53.125 km`. Más adelante, en el laboratorio, nombrar y explicar oralmente las reglas izquierda, derecha y punto medio. Mantener la curva visible y los títulos despejados; la respuesta visual es un rótulo didáctico, no subtitulado.

## 4. La brecha se encoge

**Narración**

La diferencia entre las sumas es diez kilómetros: la columna que forman los excesos derechos sobre los izquierdos. Su base es media hora; su altura, veinte kilómetros por hora, la diferencia entre velocidades final e inicial. Si duplicamos los intervalos, la brecha baja a cinco; con dieciséis queda en dos coma cinco y con treinta y dos, en uno coma veinticinco. Cada franja representa mejor un tramo pequeño. Aquí las sumas se acercan porque la curva siempre crece. Si la tasa sube y baja, las dos estimaciones no necesariamente encierran el total; tendremos que mirar la forma. Al duplicar las partes, cada rectángulo cubre menos tiempo y sigue mejor la curva.

**Visual y ritmo**

Las cuatro diferencias entre rectángulos derechos e izquierdos se deslizan y encajan como una columna; su contorno queda marcado y rotulado `\Delta t\,[v(2)-v(0)]`. Después n=8, 16, 32 adelgazan esa misma columna. Una regla inferior pasa de `[48.75, 58.75]` a intervalos progresivamente estrechos. Conservar una huella tenue de las particiones anteriores; cambiar el ritmo y el tipo de movimiento, sin destellos repetidos.

## 5. El nombre: integral definida

**Narración**

Ya construimos la idea, así que ahora podemos nombrarla. Partimos el tiempo, elegimos una velocidad representativa en cada intervalo, multiplicamos por su ancho y sumamos. Al refinar la partición, delta t disminuye y los rectángulos siguen mejor la curva. El límite de esas sumas es la integral definida: la acumulación de una tasa entre un instante inicial y uno final. Mira avanzar b: el área se llena poco a poco y el totalizador crece con ella. Cada franja aporta velocidad por tiempo; las unidades se reducen a kilómetros. Para el viaje de cero a dos horas, el resultado exacto es ciento sesenta tercios, unos cincuenta y tres coma treinta y tres kilómetros. La integral surgió porque necesitábamos sumar una tasa cambiante. Y una curva que sube y baja nos obligará a revisar otra intuición. Los límites marcan inicio y final; la integral suma los cambios entre ambos y conserva las unidades.

**Visual y ritmo**

Solo después de la transformación visual aparece `\int_0^2 v(t)\,dt=\lim_{n\to\infty}\sum_{i=1}^{n}v(\xi_i)\,\Delta t`. Señalar en orden la tasa, el ancho, la suma y el límite; el símbolo integral se forma desde la sigma mientras se pronuncia «integral». La regla cierra en `160/3\approx53.33\,\mathrm{km}`. No usar «desplazamiento» aquí: este ejemplo de velocidad positiva calcula distancia recorrida.

## 6. Caso de la red: ¿cuántas mediciones bastan?

**Narración**

En un edificio, la potencia se mide en kilovatios: indica qué tan rápido se consume energía. La energía acumulada se mide en kilovatios-hora. Sumamos potencia por tiempo. En este modelo ilustrativo, la potencia pasa de cuarenta a setenta kilovatios entre las seis y el mediodía. Con seis rectángulos, la suma izquierda da trescientos treinta y ocho coma nueve kilovatios-hora; la derecha, trescientos sesenta y ocho coma nueve. El incremento exacto es trescientos cincuenta y cuatro coma seis. Con veintiséis intervalos, el error baja del uno por ciento. ¿Por qué no medir a cada instante? Más muestras afinan la suma, pero cuestan recursos. Elegimos la resolución que basta para la decisión. La izquierda usa la potencia al inicio de cada hora; la derecha, al final. La brecha indica qué se gana al medir más seguido.

**Visual y ritmo**

La gráfica pasa a un edificio con un medidor; un reloj recorre 6:00–12:00 y cada hora aporta una franja al totalizador. Rotular el caso como «modelo ilustrativo; no son mediciones reales». Mantener la convención de sumas y cambiar de seis a veintiséis intervalos para mostrar la mejora del error. Las cifras provienen del ejemplo complementario heredado; no atribuirlas al syllabus ni a los cuadernos oficiales.

## 7. Caso del tanque: ¿cuánto había al comienzo?

**Narración**

Durante seis horas el caudal disminuye, pero sigue siendo positivo: todavía entra agua. Por eso el volumen sube, cada vez más despacio. El área bajo la curva del caudal es el volumen añadido: unos sesenta y tres coma seis metros cúbicos en este modelo. Como la tasa decrece, la suma izquierda se pasa y la derecha se queda corta; con seis intervalos dan sesenta y seis coma tres y sesenta y uno coma uno metros cúbicos. Pero saber cuánto entró no nos dice cuánto hay al final. También necesitamos el volumen inicial. Si partimos de cincuenta metros cúbicos, acabamos cerca de ciento trece coma seis. Desde veinte, el total es ochenta y tres coma seis; desde ochenta, ciento cuarenta y tres coma seis. El mismo cambio se suma a niveles distintos. La integral da el cambio acumulado; la condición inicial fija desde dónde comenzamos. El nivel final suma el volumen inicial con todo lo que entra. Una misma cantidad añadida puede dejar niveles distintos.

**Visual y ritmo**

Tres tanques muestran distintas condiciones iniciales y reciben el mismo incremento proporcional a 63.6 m³. Después, mantener un tanque pequeño visible junto a la curva: mientras q(t) desciende de 14 a 8.8 m³/h, el nivel sube porque el caudal permanece positivo. Rotular «curva esquemática» y «modelo ilustrativo»; no atribuir las cifras heredadas al material oficial.

## 8. Caso de población: ¿siempre queda el exacto entre las sumas?

**Narración**

Aquí hay una sorpresa: las sumas izquierda y derecha no siempre dejan el valor exacto entre ellas. Imagina una tasa poblacional que aumenta, alcanza un máximo y después disminuye. Con seis intervalos, la suma izquierda da unos ciento uno coma cinco individuos; la derecha, ciento siete coma cuatro. El cambio exacto del modelo es cerca de ciento nueve: ambas quedaron por debajo. El pico ocurre entre lecturas y los huecos no se cancelan. Antes de afirmar cuál suma queda arriba, mira la forma de la tasa. Si partimos de doscientos cincuenta individuos, el cambio nos lleva a cerca de trescientos cincuenta y nueve. Integrar calcula el cambio; el valor inicial da la cantidad final.

**Visual y ritmo**

La curva sube y cae. Franjas faltantes y sobrantes se rayan con patrones distintos; unas rellenan a otras, pero quedan huecos visibles. Una regla numérica ubica 101.5 y 107.4 a un lado de 109, corrigiendo la idea de que ambas sumas siempre rodean el valor.

## 9. La misma estructura; tu laboratorio

**Narración**

Electricidad, agua, movimiento y población: tasas distintas, una estructura común. La cantidad final es la inicial más lo acumulado. Llévate la idea al laboratorio: para equis al cuadrado más uno, entre menos uno y dos, seis rectángulos usan ancho de medio. La suma izquierda da unos cinco coma cuatro; el valor exacto es seis; la derecha, unos seis coma nueve. El punto medio toma la altura de la función en el centro de cada tramo. Así comparamos tres aproximaciones: izquierda, derecha y punto medio. Si duplicas las partes, ¿qué pasa con el ancho y la brecha entre sumas? Compruébalo en el simulador: medimos, partimos, sumamos y decidimos si basta la precisión.

**Visual y ritmo**

Mostrar tres tarjetas con estructura constante: tasa, flecha de acumulación y cantidad final. Usar energía, tanque y población como recapitulación. En el laboratorio, explicar en voz las tres reglas: izquierda, derecha y punto medio. Conservar sus sumas y el valor exacto en una misma composición: `L_6=5.375`, `M_6=5.9375`, `\int_{-1}^{2}(x^2+1)\,dx=6`, `R_6=6.875`. En la gráfica, transformar las alturas de izquierda a derecha y luego a las muestras en el centro de cada subintervalo; marcar estos puntos sobre la curva. Cerrar con `Q(b)=Q(a)+\int_a^b r(t)\,dt` y `Q_0=Q(a)`. Invitar al laboratorio y al Cuaderno Colab 12, sin sumar ejemplos opcionales nuevos.

## Verificación matemática y datos que se muestran

- Viaje inicial: `40 km/h × 2 h = 80 km`. Es un viaje distinto al modelo de velocidad variable.
- Núcleo: `v(t)=20+5t^2 km/h`, `0≤t≤2 h`, con t en horas; positiva, creciente y continua.
- Para n=4, `Δt=0.5 h`; izquierda `48.75 km`, derecha `58.75 km`; valor exacto `160/3≈53.333 km`.
- Punto medio para el mismo viaje y n=4: `0.5[v(0.25)+v(0.75)+v(1.25)+v(1.75)]=53.125 km`.
- En el laboratorio `f(x)=x²+1`, `[-1,2]`, n=6: izquierda `5.375`, punto medio `5.9375`, exacto `6`, derecha `6.875`.
- La brecha entre sumas en esta función creciente es `Δt·[v(2)-v(0)]`; para n=4, 8, 16, 32 da 10, 5, 2.5 y 1.25 km.
- Demanda eléctrica: el material complementario heredado da, para n=6, 338.9 y 368.9 kWh, valor exacto 354.6 kWh, y n=26 para error inferior a 1 %. Cifras y función requieren cotejo con el Cuaderno Colab oficial antes de atribuirlas al curso.
- Tanque: el material complementario da 63.6 m³ de entrada con V₀=50 m³ y V(6)=113.6 m³; con V₀=20 y 80 produce 83.6 y 143.6 m³. n=6: izquierda 116.3 m³, derecha 111.1 m³. Cifras pendientes de verificación oficial; la fórmula exacta q(t) no está especificada.
- Población: exacto 109 individuos; con n=6, izquierda 101.5 y derecha 107.4; ambas quedan por debajo.
- El material complementario usa `r(t)=15+5√t mg/h` en infusión y `v(t)=0.5t(12−t) m/s` para el vehículo. Son ejemplos opcionales pendientes de verificación; no confundir mg/h con mL/h.
- Colab 12: para `x²+1` en `[-1,2]`, con n=6 y `Δx=0.5`, suma izquierda 5.375, exacto 6, derecha 6.875.

## Flujo de revisión

Este corte incorpora la crítica didáctica y una revisión externa de fotogramas. Los casos de edificio, tanque y población son modelos ilustrativos heredados, no ejemplos verificados como datos oficiales. La revisión visual del animatic precede la producción de voz. No generar el máster final ni subir la versión a GitHub antes de que el usuario revise el corte y dé su retroalimentación.
