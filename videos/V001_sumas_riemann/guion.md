# Guion narrativo — V001

## 1. Hook: el medidor no cuenta energía

**Narración**

Un medidor muestra que ahora estás consumiendo cierta potencia. Pero la factura no cobra “lo que pasa ahora”: cobra la energía que se acumuló durante horas. ¿Cómo se convierte una lectura de kilovatios en kilovatios-hora? Imagina que el medidor solo nos deja mirar una vez cada hora. ¿Qué sumarías? Y, si miráramos más seguido, ¿qué cambiaría?

**Visual**

Un medidor de potencia late mientras una casa enciende cargas. Una cinta de pulsos entra a un contador de energía: cada lectura añade un bloque; se forma un acumulador. La cámara atraviesa el contador hacia una curva de potencia.

## 2. Identidad del curso y la idea

**Narración**

Unidad tres de Matemáticas Aplicadas. La idea que vamos a construir es sencilla de decir y poderosa de usar: dividir el tiempo, medir una tasa en cada tramo, multiplicar por el ancho del tramo y sumar. La integral definida aparece cuando refinamos esa suma y hacemos que los intervalos se vuelvan pequeños.

**Visual**

Cortinilla sonora original. La energía acumulada se convierte en una curva. Un rectángulo ilumina el primer intervalo; se repite hasta formar una escalera bajo la curva. El rótulo de curso queda ligado a la transformación.

## 3. De una tasa medida a una cantidad acumulada

**Narración**

En el eje horizontal está el tiempo; en el vertical, la potencia. Un kilovatio durante una hora entrega un kilovatio-hora. En cada tramo, multiplicamos la potencia por su duración: altura por ancho. Las lecturas izquierda y derecha dan estimaciones distintas. Al estrechar los intervalos, los rectángulos siguen mejor la curva. En el límite, el área bajo ella es la energía transferida.

**Visual**

La gráfica se dibuja grande en el centro; los rectángulos ocupan claramente el área y se ven desde ambos lados. Las sumas izquierda y derecha se construyen por pasos; quedan como trazas comparables. Una sucesión de particiones densas llena la silueta hasta revelar la integral junto al área.

## 4. La condición inicial: no todo empieza en cero

**Narración**

Ahora cambiemos de objeto. Un tanque ya contiene agua y recibe un caudal que varía con el tiempo. La integral mide cuánto volumen entró. Para saber cuánto hay al final, añadimos ese cambio al volumen inicial. Tres tanques reciben el mismo flujo, pero terminan con niveles distintos porque comenzaron en puntos distintos.

**Visual**

Un tanque transparente recibe gotas que se convierten en una columna de flujo y luego en volumen. Se duplican tres tanques con el mismo caudal y niveles iniciales diferentes; la subida es igual en los tres. El esquema (V_f=V_0+\text{cambio}) aparece al lado de los niveles, sin cubrirlos.

## 5. Una estructura, varios fenómenos

**Narración**

La misma operación cuenta otras historias. Acumular velocidad da desplazamiento. La tasa de una bomba de infusión se convierte en dosis administrada. En una población, nacimientos menos muertes forman la tasa neta; su integral da el cambio. Cada caso tiene unidades y quizá una condición inicial. La pregunta se repite: ¿qué cantidad se acumula?

**Visual**

Un vehículo avanza y deja una marca de distancia; una gráfica de velocidad crece al lado y su área coloreada llena un odómetro. Corte motivado por la curva a una bolsa de infusión: gotas visibles caen y el total administrado avanza. Luego, puntos de nacimientos y muertes entran o salen de una población; el contador muestra el cambio neto. Cada escena usa movimientos y formas propios.

## 6. El ejemplo del laboratorio

**Narración**

Probemos una función concreta: equis al cuadrado más uno, desde menos uno hasta dos. Con seis rectángulos, el ancho es medio. Muestreando a la izquierda, la suma da cinco coma tres siete cinco; a la derecha, seis coma ocho siete cinco. La integral exacta vale seis, entre ambas. Donde la curva sube, una suma queda corta y la otra se pasa.

**Visual**

Parábola centrada y grande, seis rectángulos anchos, bordes claramente alineados a la izquierda y a la derecha en dos pasadas. Los valores se iluminan al terminar cada suma. Se conservan por un instante ambos conjuntos como huellas; la curva los une y aparece la integral exacta.

## 7. ¿Cuántos rectángulos bastan?

**Narración**

Más rectángulos suelen reducir el error, aunque exigen más cálculo. En el ejemplo de potencia, con seis intervalos la suma izquierda queda por debajo y la derecha por encima de trescientos cincuenta y cuatro coma seis kilovatios-hora. Al aumentar ene, ambas se acercan. En ingeniería preguntamos: ¿qué precisión necesitamos y cuánto cálculo podemos asumir?

**Visual**

Vuelve el medidor eléctrico. Las particiones pasan de seis a doce, veinticuatro y más; cada aproximación anterior queda en un rastro tenue. Dos estimadores se cierran alrededor del valor exacto. Un control de precisión baja el error mientras el costo de muestreo sube.

## 8. Cierre: integral, partida y laboratorio

**Narración**

Quédate con tres ideas. La integral convierte una tasa en cambio acumulado; el ancho de los intervalos controla la aproximación; y el valor inicial también cuenta. En el Laboratorio de la Unidad tres compararás sumas izquierda y derecha, ajustarás ene y añadirás la condición inicial. Antes de programar, mueve el simulador: ¿qué se aproxima y qué permanece igual?

**Visual**

El contador de energía, el tanque, el vehículo y la infusión vuelven como pequeñas escenas animadas conectadas por una corriente de luz. La corriente llena una última gráfica. Aparece una pausa de exploración del simulador y una pregunta final, sin diapositiva ni subtítulos.
