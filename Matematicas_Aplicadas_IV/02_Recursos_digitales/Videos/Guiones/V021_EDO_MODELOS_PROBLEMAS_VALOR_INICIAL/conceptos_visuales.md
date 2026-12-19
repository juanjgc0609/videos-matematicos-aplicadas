# Conceptos visuales — V021 — La ley del cambio no es la trayectoria

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas:

## E01
- **Ancla de voz:** Un componente electrónico acaba de salir de una prueba. El sensor marca ochenta grados y el ambiente está a veintidós. Si mañana r
- **Idea visual:** Abrir con un termograma muy simple de un componente y un termómetro en 80 °C; el ambiente queda marcado en 22 °C. Congelar la lectura inicial. Mostrar dos trayectorias posibles que parten del mismo punto pero responden a parámetros distintos, sin adjudicarles todavía una ley. La pregunta aparece antes de que entre la ecuación. No usar sombreado de temperatura espacial: el modelo es de una sola temperatura de estado.
- **Inferencia matemática:** La condición inicial fija el estado de partida, pero la ley de cambio determina la evolución.
- **Datos/fórmulas:** Componente en prueba; T0=80 °C; Ta=22 °C; parámetros k distintos como comparación conceptual.

## E02
- **Ancla de voz:** La variable de estado es la temperatura T, el tiempo es la variable independiente y la constante k mide qué tan rápido responde el
- **Idea visual:** Construir el diagrama variable→estado→ley. La flecha de cambio apunta hacia abajo si T>Ta y hacia arriba si T<Ta. Introducir gradualmente dT/dt=−k(T−Ta), k>0. Mostrar unidades: si t está en minutos, k se mide en min⁻¹. Separar visualmente variable, parámetro y condición inicial.
- **Inferencia matemática:** La forma del lado derecho codifica el mecanismo: el cambio apunta hacia el equilibrio y su magnitud depende de la distancia a él.
- **Datos/fórmulas:** dT/dt=−k(T−Ta), k>0; T(0)=T0.

## E03
- **Ancla de voz:** La ecuación por sí sola no indica desde qué temperatura empieza la prueba. Una familia de soluciones reúne todos los movimientos c
- **Idea visual:** Mostrar una familia de curvas solución para la misma ley; resaltar una curva al fijar T(0)=80. Poner la condición inicial como una chincheta sobre el campo. Escribir y'=f(t,y), y(t0)=y0, y luego adaptar a T. Nota visual breve: “ley + estado inicial → trayectoria”. No reexplicar el procedimiento de separación de variables.
- **Inferencia matemática:** Un problema de valor inicial contiene la ley y el estado inicial; ambos son parte del modelo.
- **Datos/fórmulas:** y′=f(t,y), y(t0)=y0.

## E04
- **Ancla de voz:** Cada punto del plano tiempo–estado tiene asociada una pendiente. El campo de direcciones dibuja muchas de esas pendientes a la vez
- **Idea visual:** Construir un campo de segmentos en el plano (t,T). Resaltar la recta horizontal T=Ta. Animar pequeñas curvas tangentes al campo desde distintos valores iniciales. No unir segmentos arbitrariamente: cada curva debe seguir la dirección local. Mostrar que soluciones que comienzan por encima o debajo se aproximan a Ta.
- **Inferencia matemática:** El campo permite leer tendencias cualitativas y equilibrios sin calcular una fórmula explícita.
- **Datos/fórmulas:** T′=−k(T−Ta); equilibrio T=Ta.

## E05
- **Ancla de voz:** Para entender por qué la ley importa, comparemos ahora dos modelos matemáticos. En uno, la tasa disminuye cuando el estado se acer
- **Idea visual:** Cortar del modelo térmico a un panel de contraste explícitamente rotulado “otro modelo, no el mismo componente”: y′=y², y(0)=1. Dibujar la curva y=1/(1−t), acercándose a una asíntota vertical en t=1. Mantener el primer modelo como trayectoria acotada en miniatura. La comparación es conceptual; no atribuir y′=y² al componente electrónico.
- **Inferencia matemática:** La existencia puede limitarse a un intervalo máximo; una solución puede experimentar explosión en tiempo finito.
- **Datos/fórmulas:** y′=y², y(0)=1; y(t)=1/(1−t), t<1.

## E06
- **Ancla de voz:** La existencia pregunta si hay al menos una solución que satisface el problema. La unicidad pregunta si hay una sola. Un criterio s
- **Idea visual:** Mostrar dos puertas distintas: “¿existe?” y “¿es única?”. Colocar las hipótesis como sello de garantía local, y luego hacer zoom a la trayectoria y′=y² que se aproxima a t=1. Mostrar “local no significa global”. No presentar el teorema como equivalencia ni como condición necesaria en toda formulación.
- **Inferencia matemática:** Continuidad y condición Lipschitz local son hipótesis suficientes para existencia y unicidad local; no aseguran existencia global.
- **Datos/fórmulas:** f continua y localmente Lipschitz en y ⇒ existencia y unicidad local.

## E07
- **Ancla de voz:** La solución matemática responde a las hipótesis que elegimos. En el enfriamiento supusimos ambiente constante y coeficiente de tra
- **Idea visual:** Volver al componente. Mostrar tres etiquetas de supuestos: Ta constante, k constante, temperatura uniforme. Desactivar una a una y marcar “el modelo cambia”. Evitar mostrar una simulación 3D de gradientes internos, porque la EDO de una sola variable no los describe.
- **Inferencia matemática:** La solución exacta o numérica solo es válida dentro del modelo y sus supuestos.
- **Datos/fórmulas:** Supuestos del modelo de enfriamiento; no añadir parámetros ausentes.

## E08
- **Ancla de voz:** Un solo estado basta para algunos procesos. En otros, conocer la posición sin conocer la velocidad no determina el movimiento; nec
- **Idea visual:** El componente se transforma en un esquema de masa–resorte pequeño. Mostrar x(t) y v(t) como dos lecturas de estado; no desarrollar aún matriz A ni autovalores (eso pertenece al video U2-01). Cerrar con una trayectoria en el plano estado, rotulada “próximo bloque: sistemas”.
- **Inferencia matemática:** El estado debe contener la información suficiente para determinar la evolución dentro del modelo.
- **Datos/fórmulas:** X=(x,v) como anticipo; sin derivar todavía el sistema matricial.

## Lenguaje técnico
- Manim para las representaciones matemáticas y cuantitativas.
- Motion graphics para esquemas, flujos, decisiones y objetos de contexto.
- Blender solo si el volumen 3D es necesario para comprender un fenómeno; no se usa como ambientación gratuita.
- No se han creado escenas ni animaciones en esta etapa.