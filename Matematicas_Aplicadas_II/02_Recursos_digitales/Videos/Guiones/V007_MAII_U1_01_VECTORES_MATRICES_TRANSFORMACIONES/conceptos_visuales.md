# Conceptos visuales — V007

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 01 — La cuadrícula no siempre se mueve igual

- **Estado inicial:** La cuadrícula inicial es regular; aún no aparecen fórmulas.
- **Acción:** Una cuadrícula cartesiana ocupa toda la pantalla. La regla no lineal Tα(x,y)=(x,y+0.25x²) se activa: las líneas horizontales se arquean en parábolas, mientras las verticales permanecen verticales. Se conserva el mismo dominio y se muestra una línea recta antes y su imagen después. La cámara no gira; la deformación del espacio es el movimiento protagonista.
- **Qué debe inferirse:** La curvatura de algunas imágenes de rectas revela que la regla no es lineal.
- **Fidelidad:** Este mapa es un ejemplo didáctico no lineal. No afirmar que toda transformación no lineal curva todas las rectas ni que toda deformación física sea un mapa de este tipo.

### Escena 02 — Una prueba más fuerte que la apariencia

- **Estado inicial:** La cuadrícula de la escena anterior permanece congelada.
- **Acción:** Se resaltan los puntos (1,0) y (2,0). Dos rutas parten del origen: “duplicar entrada” y “duplicar salida”. Llegan a alturas distintas; la diferencia queda marcada con una llave vertical. Luego aparece la condición formal, después de la evidencia.
- **Qué debe inferirse:** La linealidad exige preservar toda combinación lineal: T(αu+βv)=αT(u)+βT(v).
- **Fidelidad:** Un solo contraejemplo basta para refutar linealidad. No presentar esta comprobación particular como prueba universal de no linealidad sin fijar el vector.

### Escena 03 — No lineal no significa siempre curvo

- **Estado inicial:** La escena conserva la misma cuadrícula y el mismo encuadre.
- **Acción:** La cuadrícula inicial reaparece. Se aplica primero una traslación rígida: todas las líneas conservan dirección y paralelismo, pero el origen se mueve. En un panel se contrasta con la deformación parabólica anterior. Se dibujan dos etiquetas: “afín, no lineal como aplicación vectorial” y “no lineal que curva rectas”.
- **Qué debe inferirse:** La condición T(0)=0 será una consecuencia inmediata de la linealidad.
- **Fidelidad:** La traslación preserva rectas y paralelismo; puede enviar una recta a otra recta. No afirmar que toda aplicación no lineal deforma curvando líneas.

### Escena 04 — Qué significa ser lineal

- **Estado inicial:** La traslación anterior se retira; queda el plano centrado en el origen.
- **Acción:** Una suma de dos vectores se construye con paralelogramo antes y después de aplicar T. Después se escala un vector y se compara con la escala de su imagen. La cuadrícula se mantiene sobre el mismo sistema de coordenadas; aparecen las propiedades una a una, no como lista inicial.
- **Qué debe inferirse:** La suma y el escalamiento se preservan; esa es la definición operativa de linealidad.
- **Fidelidad:** La conservación de rectas se formula para transformaciones lineales; una recta puede colapsar en un punto si la transformación es singular.

### Escena 05 — Dos vectores bastan para determinar el plano

- **Estado inicial:** El origen y la cuadrícula lineal están visibles; aparecen las flechas base.
- **Acción:** Se resaltan e₁=(1,0) y e₂=(0,1). La transformación lleva e₁ a (2,1) y e₂ a (1,3). Un vector genérico aparece como x₁e₁+x₂e₂ y su imagen como la misma combinación de las dos flechas imagen. La matriz se ensambla columna por columna.
- **Qué debe inferirse:** La matriz no es una colección arbitraria: cada columna describe la imagen de un vector base.
- **Fidelidad:** Las columnas son las imágenes de la base canónica. Mantener explícito que el vector de entrada tiene dos componentes.

### Escena 06 — La misma cuadrícula: girar, estirar, inclinar

- **Estado inicial:** La misma cuadrícula y escala se conservan para que los cambios sean comparables.
- **Acción:** La cuadrícula original se transforma continuamente mediante controles visuales discretos, siempre desde el mismo estado inicial: rotación; escalamiento anisótropo; cizalla; reflexión; proyección sobre el eje x. En cada una, un círculo unitario y una pareja de vectores se mantienen como referencias para comparar ángulos, longitudes y dimensión.
- **Qué debe inferirse:** Las transformaciones lineales no son una única clase de deformación: sus invariantes dependen de la matriz.
- **Fidelidad:** Una rotación preserva longitudes y áreas; escala cambia longitudes/áreas; cizalla no preserva ángulos en general; reflexión invierte orientación; proyección reduce rango.

### Escena 07 — El determinante mide cuánto espacio sobrevive

- **Estado inicial:** El paralelogramo queda visible y medible.
- **Acción:** Se sombrea el cuadrado de área uno y su paralelogramo imagen. Se muestra el determinante 5 y el área transformada. Después se usa la proyección de la escena anterior para aplastar el cuadrado en un segmento; se distinguen “pérdida de área” y “pérdida de una dirección”.
- **Qué debe inferirse:** det(A)≠0 equivale a invertibilidad en matrices cuadradas; det(A)=0 implica pérdida de dimensión.
- **Fidelidad:** El determinante es factor de área con signo en R². No usar det pequeño como sustituto del número de condición.

### Escena 08 — El orden de las reglas importa

- **Estado inicial:** La cuadrícula de la escena anterior se duplica sin cambiar escalas.
- **Acción:** Se duplican dos copias idénticas de la cuadrícula. Ruta A: D y luego C. Ruta B: C y luego D. Las figuras finales se superponen y se revela la diferencia. Las matrices no aparecen hasta que el ojo observa que las formas no coinciden.
- **Qué debe inferirse:** La composición conserva linealidad, pero el orden de las transformaciones importa.
- **Fidelidad:** CDx significa C(Dx): primero D, después C. Mostrar los productos calculados en el orden indicado.

### Escena 09 — Combinar estados y transformarlos son dos operaciones

- **Estado inicial:** Las imágenes base y la transformación A siguen visibles.
- **Acción:** Dos flechas se combinan mediante suma de paralelogramo y escala. El vector resultante cruza la cuadrícula transformada y llega a (20,25). Al margen se muestran las tres normas de u=(3,4): 7, 5 y 4; no se sobrecarga la acción central.
- **Qué debe inferirse:** La notación matricial reúne operaciones distintas sin borrar su significado.
- **Fidelidad:** Ejemplo algebraico sin unidades físicas. No confundir similitud coseno con correlación estadística, que se aborda en V008.

### Escena 10 — Antes de mover la cuadrícula, predice

- **Estado inicial:** La cuadrícula final es regular y los controles de matriz aparecen apagados.
- **Acción:** Vuelve la cuadrícula inicial, ahora con una matriz configurable. Se resaltan cuatro preguntas como predicciones; la animación no resuelve el experimento, deja un estado inicial para el simulador.
- **Qué debe inferirse:** La transferencia exige formular una conjetura antes de observar la salida.
- **Fidelidad:** El video prepara el simulador; no lo sustituye ni presenta sus controles como resultados ya observados.

## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- No fijar segundos, FPS, cámaras, encuadres finales o transiciones técnicas antes de la voz aprobada.
