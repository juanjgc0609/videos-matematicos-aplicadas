# V012 — Sumar una región, no una línea: integrales dobles, triples y Jacobianos

**Identificador curricular:** `VID-MAII-U3-01`  
**Curso:** Matemáticas Aplicadas II · Unidad 3  
**Cuadernos:** Cuadernos 8–10 — Integrales dobles rectangulares, regiones generales, cambio de orden, integrales triples y mapeos geométricos  
**Laboratorio de preparación:** Laboratorio 3 — Integración múltiple y Monte Carlo  
**Simulador asociado:** `simulador_integracion_multiple.html`  
**Resultado de aprendizaje:** RA5

## Propósito conceptual
Interpretar integrales dobles y triples como acumulación sobre regiones y volúmenes; construir límites, cambiar el orden de integración y comprender el Jacobiano en coordenadas polares, cilíndricas y esféricas.

## Pregunta narrativa central
¿Cómo acumulamos una cantidad distribuida sobre una región o un volumen, y cómo cambia la descripción cuando cambiamos de coordenadas?

## Criterio de narración
La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador deben abrir pausas reales de predicción en una etapa posterior de voz/edición; no se fijan segundos en esta fase. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

## Guion dialogado y dirección visual

### Escena 01. De una curva a una superficie de pequeños aportes

**Intención narrativa:** Abrir con acumulación en una región bidimensional.

**Narración:**

«En una integral de una variable sumábamos pequeñas contribuciones a lo largo de un intervalo. Ahora la cantidad está distribuida sobre una región del plano: puede ser densidad de masa, carga o una altura que queremos acumular. Ya no usamos pequeños segmentos, sino pequeñas celdas de área. Cada celda aporta aproximadamente el valor de la función en ella multiplicado por su área. Si la función representa densidad superficial, el producto es una pequeña masa; si representa altura, la suma aproxima volumen. La integral doble aparece cuando refinamos esa suma y el tamaño de las celdas tiende a cero bajo las condiciones de integrabilidad apropiadas.»

**Dirección visual conceptual:**

Una región rectangular se cubre con celdas. Sobre cada celda aparece una pequeña columna de altura f(x,y); los prismas se suman y el volumen aproximado se acerca a una superficie acumulada. La figura mantiene área y altura visualmente diferenciadas.

**Formulación matemática / datos:**

∬_R f(x,y)dA ≈ Σᵢⱼ f(xᵢ*,yⱼ*) ΔAᵢⱼ.

**Fidelidad y límites:**

La integral doble puede representar volumen bajo una superficie o una cantidad distribuida; el significado de f y dA depende del modelo.

### Escena 02. Refinar la malla y acumular

**Intención narrativa:** Mostrar suma de Riemann doble y un ejemplo rectangular.

**Narración:**

«Si dividimos la región en celdas más pequeñas, la suma representa mejor la variación de la función dentro de cada una. La precisión mejora al refinar la partición cuando se cumplen las condiciones de integrabilidad. En un rectángulo podemos organizar la suma en filas y columnas, y la integral se escribe como una integral iterada. La variable interior recorre una dirección mientras la exterior fija la posición de cada corte. Si las hipótesis de Fubini se cumplen, el cálculo iterado representa la misma integral doble; no es una aproximación distinta ni una nueva región. Probemos con una función sencilla para que el volumen no sea solo una imagen.»

**Dirección visual conceptual:**

Una partición 2×2 se refina a 4×4 y 8×8. Los prismas cambian de altura según f=x²+y². La suma se compara con el valor exacto mediante una cifra que se aproxima; los rectángulos de la región se mantienen fijos.

**Formulación matemática / datos:**

R=[−1,1]×[0,1], f=x²+y². ∬_R f dA = ∫₀¹∫₋₁¹(x²+y²)dxdy=4/3.

**Fidelidad y límites:**

Resultado exacto 4/3. No interpretar la suma finita como exacta; el punto de muestra influye en la aproximación.

### Escena 03. Cuando la región no es un rectángulo

**Intención narrativa:** Construir límites variables a partir de la geometría.

**Narración:**

«En una región general, los límites no son siempre constantes. Pensemos en el triángulo delimitado por y=0, y=x y x=π/2. Si recorremos primero en vertical, para cada x la variable y va desde cero hasta x. La figura determina los límites; no debemos inventarlos mirando solamente la fórmula. Dibujar la región antes de integrar suele ser la decisión más importante.»

**Dirección visual conceptual:**

Se construye el triángulo con tres bordes. Una línea vertical se desliza desde x=0 a π/2 y muestra cómo el segmento interior va de y=0 a y=x. Se resaltan por separado el límite exterior y el interior.

**Formulación matemática / datos:**

D={(x,y):0≤y≤x≤π/2}; ∬_D 1 dA=∫₀^{π/2}∫₀^x 1 dy dx=π²/8.

**Fidelidad y límites:**

Integral de 1 = área de la región. Mantener el dominio cerrado y los límites no negativos.

### Escena 04. Cambiar el orden sin cambiar la región

**Intención narrativa:** Mostrar inversión de Fubini con el mismo triángulo y límites correctos.

**Narración:**

«Ahora recorramos exactamente el mismo triángulo desde el otro sentido. En vez de fijar x y movernos verticalmente, fijamos y y avanzamos horizontalmente. Para cada y, x comienza en y y termina en π/2. El dibujo no cambia; cambian los límites y el orden de las integrales. Esa es la idea de Fubini: bajo las hipótesis adecuadas, distintas integrales iteradas calculan la misma integral doble.»

**Dirección visual conceptual:**

Se mantiene un contorno fijo del triángulo y se cambia la familia de cortes: primero líneas verticales y luego horizontales. Los límites antiguos se apagan y los nuevos aparecen en la misma región. Una superposición muestra que ambas sumas cubren exactamente el mismo dominio.

**Formulación matemática / datos:**

∫₀^{π/2}∫₀^x 1 dy dx = ∫₀^{π/2}∫_y^{π/2}1 dx dy = π²/8.

**Fidelidad y límites:**

Las dos expresiones corresponden a la misma región. Fubini requiere integrabilidad apropiada; no intercambiar límites sin reescribir el dominio.

### Escena 05. En coordenadas polares, el área pequeña no mide lo mismo

**Intención narrativa:** Derivar el Jacobiano polar desde la geometría local.

**Narración:**

«Un disco o una región circular se describe con más naturalidad usando radio y ángulo. Pero un pequeño rectángulo en las coordenadas r y θ no se transforma en un rectángulo del mismo tamaño en el plano: se convierte en un sector curvo. Su ancho radial es dr, y su longitud angular es aproximadamente r dθ. Por eso el área local es r dr dθ. El factor r no es un adorno de la fórmula: mide cómo cambia el área al cambiar de coordenadas.»

**Dirección visual conceptual:**

Una celda pequeña en el plano r–θ se transforma en un sector anular. Se amplía la pieza y se muestra el lado radial dr y el arco r dθ. La celda se aproxima por un rectángulo local; aparece el factor r.

**Formulación matemática / datos:**

dA=r dr dθ; |J|=r. Área del disco radio 2: ∫₀^{2π}∫₀² r dr dθ=4π.

**Fidelidad y límites:**

Polares con r≥0 y θ en [0,2π) para el disco. El valor absoluto del Jacobiano es r.

### Escena 06. En tres dimensiones, la celda se vuelve volumen

**Intención narrativa:** Extender la acumulación a integrales triples y coordenadas.

**Narración:**

«Si la cantidad está distribuida en un volumen, cada pequeña celda aporta densidad por volumen. Una integral triple acumula esas contribuciones. En una caja, los límites pueden ser constantes y la geometría sencilla. En otras regiones podemos usar coordenadas cilíndricas o esféricas. La elección no es cosmética: busca que los límites y la función se describan con menos complejidad.»

**Dirección visual conceptual:**

Una caja unidad se discretiza en pequeños voxels; cada voxel contribuye. Después la caja se transforma visualmente en cilindro y esfera con etiquetas de coordenadas, manteniendo la idea de volumen local.

**Formulación matemática / datos:**

∭_V f(x,y,z)dV. Ejemplo de caja unidad: ∭_[0,1]^3 (x+2y+3z)² dV=61/6.

**Fidelidad y límites:**

El valor 61/6 corresponde al integrando y dominio indicados. No atribuirle masa física sin densidad/unidades.

### Escena 07. Cilíndricas y esféricas reorganizan el volumen

**Intención narrativa:** Explicar Jacobianos r y ρ² sin convertirlo en lista de fórmulas.

**Narración:**

«En coordenadas cilíndricas, una capa angular y radial arrastra una longitud de arco r dθ y una altura dz; por eso aparece r. En coordenadas esféricas, el pequeño bloque tiene dos direcciones angulares y una radial: el volumen local lleva el factor ρ² sinφ, cuando φ se mide desde el eje z. Los factores cambian porque las coordenadas estiran el espacio de manera distinta en cada posición.»

**Dirección visual conceptual:**

Dos pequeños volúmenes diferenciales se construyen físicamente: sector cilíndrico y cuña esférica. Se etiqueta la convención angular φ desde el eje z; una mini brújula indica qué ángulo es polar y cuál azimutal.

**Formulación matemática / datos:**

Cilíndricas: dV=r dr dθ dz. Esféricas: dV=ρ² sinφ dρ dφ dθ, con φ desde +z.

**Fidelidad y límites:**

Usar la convención estándar: φ polar desde eje z; θ azimutal en el plano xy. Si se usa otra convención, debe declararse.

### Escena 08. El Jacobiano es la versión local del cambio de escala

**Intención narrativa:** Conectar el determinante Jacobiano con una transformación general.

**Narración:**

«En el plano, dos vectores pequeños que salen de un punto se transforman aproximadamente mediante la matriz Jacobiana. Esa matriz convierte un pequeño cuadrado en un paralelogramo local. El valor absoluto de su determinante mide el factor de área. En tres dimensiones, la misma idea mide el factor de volumen. Esa es la razón general por la que el cambio de variables multiplica el integrando por el Jacobiano absoluto.»

**Dirección visual conceptual:**

Una transformación curva se aproxima cerca de un punto por su linealización. Una celda pequeña se convierte en paralelogramo y luego en una caja deformada en 3D. El determinante se resalta como cociente entre áreas o volúmenes locales.

**Formulación matemática / datos:**

∫_D f(x)dx=∫_{D*} f(T(u)) |det DT(u)| du, bajo hipótesis de transformación apropiadas.

**Fidelidad y límites:**

T debe ser suficientemente regular e invertible en la región, salvo conjuntos de medida nula según el teorema utilizado. Usar valor absoluto.

### Escena 09. Elegir coordenadas también es parte de resolver

**Intención narrativa:** Cerrar con criterios de elección y transferencia al laboratorio.

**Narración:**

«Una buena integral empieza con una buena descripción de la región. Si los límites son simples en vertical, integra en ese orden; si son más sencillos en horizontal, invierte el orden. Si aparecen círculos, prueba polares. Si la simetría es cilíndrica o esférica, usa esas coordenadas y su Jacobiano. En el Laboratorio 3 tendrás que explicar por qué elegiste una región, un orden y un sistema de coordenadas; no solo calcular una cifra.»

**Dirección visual conceptual:**

Se muestran tres regiones y tres descripciones: rectángulo, triángulo y disco/esfera. Cada una se conecta a una estrategia adecuada. El episodio termina con una región sin resolver y una pregunta: ¿qué sistema simplifica de verdad sus límites?

**Formulación matemática / datos:**

Decisión según geometría: cartesiano, polar, cilíndrico o esférico; orden de integración guiado por la región.

**Fidelidad y límites:**

No ofrecer una regla mecánica universal; la decisión depende de dominio, integrando y objetivo.

## Continuidad entre escenas
El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

## Alcance de esta versión
Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; no fijan cámara definitiva, keyframes, segundos de animación ni técnica de producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
