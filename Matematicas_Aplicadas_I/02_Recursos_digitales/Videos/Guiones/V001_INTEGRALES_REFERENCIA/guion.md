# V001 — La integral: sumar lo que cambia

**Estado:** referencia de producción ya aprobada. Esta copia alinea el guion principal con el texto de voz vigente del máster.

**Fuente canónica de voz:** `narracion_aprobada_por_escena.md`, extraída de `voz_textos_revision.json`. Se conserva la narración y el montaje de las escenas 1–8; el texto de cierre se actualizó para describir el Laboratorio 3 vigente. El audio y la sincronía del cierre deben regenerarse antes de un nuevo corte. El antiguo `guion.md` divergente se conserva como `guion_borrador_pre_master_no_vigente.md` para trazabilidad y no debe utilizarse para grabar.

**Storyboard de producción:** `storyboard.yaml` (copia de `storyboard_original_fuente.yaml`, enriquecida con los modelos explícitos de potencia y caudal documentados desde el código fuente Manim).

---

# Narración aprobada — V001

Este texto se extrae de `voz_textos_revision.json`, que el README de producción identifica como narración vigente del máster final. Se conserva para consulta y continuidad; **no se edita ni se vuelve a sincronizar en esta entrega**.

## Escena 1 — Un viaje sencillo… hasta que la velocidad cambia

Un auto mantiene cuarenta kilómetros por hora durante dos horas. En una gráfica de velocidad contra tiempo, eso es una línea horizontal. El área debajo forma un rectángulo: cuarenta por dos, ochenta kilómetros. Fácil. Pero ¿qué pasa si la gráfica se curva y la velocidad cambia durante el viaje? Un solo rectángulo ya no representa bien todo el recorrido. ¿Cómo sumamos lo que queda bajo esa curva?

## Escena 2 — Una tasa y lo que se acumula

Esa pregunta abre la Unidad tres de Matemáticas Aplicadas. En la red, la potencia se acumula como energía; en un tanque, el caudal como volumen. Volvamos al auto: su velocidad pasa de veinte a cuarenta kilómetros por hora, según el modelo veinte más cinco por el tiempo al cuadrado. Si mantuviera veinte todo el viaje, recorrería cuarenta kilómetros; a cuarenta, ochenta. ¿El recorrido real queda más cerca de cuál?

## Escena 3 — Partir el tiempo para estimar

Dividamos las dos horas en cuatro tramos iguales: media hora cada uno. En cada tramo usamos una lectura de velocidad, como si fuera constante. Así aproximamos la curva con rectángulos: tiempo por velocidad. El primero recorre diez kilómetros. Las lecturas del comienzo suman cuarenta y ocho coma setenta y cinco; las del final, cincuenta y ocho coma setenta y cinco. Son dos estimaciones del mismo viaje. Como la curva crece, una deja huecos y la otra se pasa. ¿Cómo acercamos ambas?

## Escena 4 — Hacer más pequeños los tramos

Con cuatro tramos, la brecha es diez kilómetros. Los excesos de la derecha se apilan en una columna: media hora por veinte kilómetros por hora. Si dividimos cada tramo por la mitad, la brecha también se divide: de diez a cinco, y luego a dos coma cinco. Si la tasa sube y baja, izquierda y derecha ya no garantizan quedar a cada lado del total.

## Escena 5 — Ahora sí: la integral definida

En cada tramo multiplicamos una velocidad representativa por su ancho y sumamos. ¿Qué pasa cuando los tramos se vuelven diminutos? [PAUSA REAL] Las sumas se acercan a un mismo valor. Ese límite se llama integral definida. El símbolo resume el proceso: partir, aproximar y acumular. Mira avanzar el extremo final: el área bajo la curva crece con el recorrido. Kilómetros por hora por horas dan kilómetros. Entre cero y dos horas, el modelo da cincuenta y tres y un tercio kilómetros.

## Escena 6 — Potencia y energía

En la red, la potencia indica qué tan rápido se consume energía; el medidor acumula el total. En este modelo, pasa de cuarenta a setenta kilovatios entre las seis y el mediodía. Con seis intervalos de una hora, las sumas izquierda y derecha dan unos trescientos treinta y nueve y trescientos sesenta y nueve kilovatios-hora; el incremento exacto es cerca de trescientos cincuenta y cinco. Con veintiséis intervalos, el error baja del uno por ciento, a costa de más lecturas. ¿Cuántas bastan? El trapecio conecta dos lecturas con una recta; si el ancho cambia, cada tramo usa el suyo. Simpson ajusta una parábola a tres lecturas igualmente espaciadas. En esta curva suave y cuadrática, recupera el valor exacto. Ahora Simpson compuesto divide el intervalo en más tramos y ajusta una parábola por cada tres puntos. Mira cómo siguen la curva. Cambiemos a una señal con un pico estrecho entre lecturas: una parábola amplia puede pasarlo por alto. Al pasar de seis a doce intervalos, añadimos muestras y seguimos mejor el pico. No significa que Simpson falle: cualquier método depende de dónde medimos. Con picos o ruido, verifica si hay datos suficientes.

## Escena 7 — Caudal y volumen inicial

Mira el tanque. Durante seis horas, el caudal baja de catorce a ocho coma ocho metros cúbicos por hora, pero sigue positivo: el agua aún entra, cada vez más despacio. Este modelo añade unos sesenta y cuatro metros cúbicos. Si empezamos con cincuenta, termina cerca de ciento catorce; si empezamos con veinte, cerca de ochenta y cuatro. La misma cantidad se suma a cada condición inicial.

## Escena 8 — Una tasa que primero sube y luego baja

Pensemos en una población cuya tasa de crecimiento primero sube y luego baja. En ocho años, con seis intervalos de un año y cuatro meses, las sumas izquierda y derecha dan cerca de ciento dos y ciento siete individuos. El cambio exacto del modelo es alrededor de ciento nueve; ambas quedaron por debajo porque el pico ocurrió entre lecturas. [PAUSA REAL] ¿Cómo pudo pasar? En una curva que sube y baja, ninguna suma garantiza quedar a cada lado. Si empezamos con doscientos cincuenta individuos, terminamos cerca de trescientos cincuenta y nueve.

## Escena 9 — Del modelo al Laboratorio 3

Electricidad, agua, movimiento y población: tasas distintas, una estructura común. La cantidad final es la inicial más lo acumulado. En el Laboratorio tres aplicarás estas ideas a dos procesos. Primero estimarás la energía a partir de una potencia cambiante y compararás reglas de cuadratura con una referencia de alta precisión. Después estudiarás el enfriamiento de Newton: implementarás el método de Euler, compararás la trayectoria aproximada con la solución exacta y analizarás cómo el tamaño del paso afecta el error y la estabilidad. No basta con obtener una curva: justificarás qué método responde mejor a cada pregunta.


## Dirección visual y fórmulas de producción

Las indicaciones visuales canónicas permanecen en `storyboard.yaml` y en los archivos de escena Manim del repositorio audiovisual original. Dos modelos que antes faltaban en la ficha se han documentado desde el código fuente: potencia eléctrica del ejemplo de edificio y caudal del tanque. La documentación del cuerpo se conserva; solo se actualiza el cierre y requiere nueva grabación/sincronía.
