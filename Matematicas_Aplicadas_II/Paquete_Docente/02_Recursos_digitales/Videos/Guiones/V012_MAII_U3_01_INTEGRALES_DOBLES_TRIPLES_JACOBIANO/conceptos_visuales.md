# Conceptos visuales — V012

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 01 — De una curva a una superficie de pequeños aportes

- **Estado inicial:** Región plana R sin partición.
- **Acción:** Una región rectangular se cubre con celdas. Sobre cada celda aparece una pequeña columna de altura f(x,y); los prismas se suman y el volumen aproximado se acerca a una superficie acumulada. La figura mantiene área y altura visualmente diferenciadas.
- **Qué debe inferirse:** La integral doble suma contribuciones sobre área, no a lo largo de una línea.
- **Fidelidad:** La integral doble puede representar volumen bajo una superficie o una cantidad distribuida; el significado de f y dA depende del modelo.

### Escena 02 — Refinar la malla y acumular

- **Estado inicial:** Rectángulo R con una superficie suave.
- **Acción:** Una partición 2×2 se refina a 4×4 y 8×8. Los prismas cambian de altura según f=x²+y². La suma se compara con el valor exacto mediante una cifra que se aproxima; los rectángulos de la región se mantienen fijos.
- **Qué debe inferirse:** Una integral iterada calcula la misma acumulación usando primero una variable y luego la otra.
- **Fidelidad:** Resultado exacto 4/3. No interpretar la suma finita como exacta; el punto de muestra influye en la aproximación.

### Escena 03 — Cuando la región no es un rectángulo

- **Estado inicial:** Plano xy sin límites integrales.
- **Acción:** Se construye el triángulo con tres bordes. Una línea vertical se desliza desde x=0 a π/2 y muestra cómo el segmento interior va de y=0 a y=x. Se resaltan por separado el límite exterior y el interior.
- **Qué debe inferirse:** Los límites de integración son una descripción geométrica de la región.
- **Fidelidad:** Integral de 1 = área de la región. Mantener el dominio cerrado y los límites no negativos.

### Escena 04 — Cambiar el orden sin cambiar la región

- **Estado inicial:** Triángulo D idéntico al final de la escena anterior.
- **Acción:** Se mantiene un contorno fijo del triángulo y se cambia la familia de cortes: primero líneas verticales y luego horizontales. Los límites antiguos se apagan y los nuevos aparecen en la misma región. Una superposición muestra que ambas sumas cubren exactamente el mismo dominio.
- **Qué debe inferirse:** Cambiar el orden significa cambiar la descripción de la región, no cambiar la región.
- **Fidelidad:** Las dos expresiones corresponden a la misma región. Fubini requiere integrabilidad apropiada; no intercambiar límites sin reescribir el dominio.

### Escena 05 — En coordenadas polares, el área pequeña no mide lo mismo

- **Estado inicial:** Disco de radio 2 y una celda polar destacada.
- **Acción:** Una celda pequeña en el plano r–θ se transforma en un sector anular. Se amplía la pieza y se muestra el lado radial dr y el arco r dθ. La celda se aproxima por un rectángulo local; aparece el factor r.
- **Qué debe inferirse:** El Jacobiano mide la escala local de área inducida por el cambio de variables.
- **Fidelidad:** Polares con r≥0 y θ en [0,2π) para el disco. El valor absoluto del Jacobiano es r.

### Escena 06 — En tres dimensiones, la celda se vuelve volumen

- **Estado inicial:** Malla cúbica y función de altura/colores.
- **Acción:** Una caja unidad se discretiza en pequeños voxels; cada voxel contribuye. Después la caja se transforma visualmente en cilindro y esfera con etiquetas de coordenadas, manteniendo la idea de volumen local.
- **Qué debe inferirse:** Una integral triple acumula cantidades sobre volumen mediante sumas de pequeños voxels.
- **Fidelidad:** El valor 61/6 corresponde al integrando y dominio indicados. No atribuirle masa física sin densidad/unidades.

### Escena 07 — Cilíndricas y esféricas reorganizan el volumen

- **Estado inicial:** Caja, cilindro y esfera del final de la escena anterior.
- **Acción:** Dos pequeños volúmenes diferenciales se construyen físicamente: sector cilíndrico y cuña esférica. Se etiqueta la convención angular φ desde el eje z; una mini brújula indica qué ángulo es polar y cuál azimutal.
- **Qué debe inferirse:** Los Jacobianos reflejan cuánto cambia el elemento de volumen en cada sistema de coordenadas.
- **Fidelidad:** Usar la convención estándar: φ polar desde eje z; θ azimutal en el plano xy. Si se usa otra convención, debe declararse.

### Escena 08 — El Jacobiano es la versión local del cambio de escala

- **Estado inicial:** Una pequeña celda de coordenadas y su imagen.
- **Acción:** Una transformación curva se aproxima cerca de un punto por su linealización. Una celda pequeña se convierte en paralelogramo y luego en una caja deformada en 3D. El determinante se resalta como cociente entre áreas o volúmenes locales.
- **Qué debe inferirse:** El Jacobiano generaliza los factores r y ρ²sinφ.
- **Fidelidad:** T debe ser suficientemente regular e invertible en la región, salvo conjuntos de medida nula según el teorema utilizado. Usar valor absoluto.

### Escena 09 — Elegir coordenadas también es parte de resolver

- **Estado inicial:** Las tres geometrías aparecen en un tríptico.
- **Acción:** Se muestran tres regiones y tres descripciones: rectángulo, triángulo y disco/esfera. Cada una se conecta a una estrategia adecuada. El episodio termina con una región sin resolver y una pregunta: ¿qué sistema simplifica de verdad sus límites?
- **Qué debe inferirse:** El estudiante debe justificar la representación antes de evaluar la integral.
- **Fidelidad:** No ofrecer una regla mecánica universal; la decisión depende de dominio, integrando y objetivo.

## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- No fijar segundos, FPS, cámaras, encuadres finales o transiciones técnicas antes de la voz aprobada.
