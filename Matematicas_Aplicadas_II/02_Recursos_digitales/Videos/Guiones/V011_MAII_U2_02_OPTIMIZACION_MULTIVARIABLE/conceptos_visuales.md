# Conceptos visuales — V011

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 01 — Un paso puede mejorar o empeorar la decisión

- **Estado inicial:** Contornos elípticos y punto inicial sin trayectoria.
- **Acción:** Se ve un mapa de curvas de nivel de f(x,y)=4(x−1)²+(y+1)². El punto inicial (2.8,1.7) se ilumina. Dos trayectorias salen de él: paso α=.12 llega a (1.072,1.052), paso α=.28 salta a (−1.232,.188) y cae en una curva de nivel de mayor valor. Los números aparecen al final, tras ver las trayectorias.
- **Qué debe inferirse:** Un tamaño de paso razonable puede reducir la función; uno demasiado grande puede aumentarla.
- **Fidelidad:** Ejemplo exacto del Cuaderno 7. Ambos pasos parten del mismo punto y utilizan el mismo gradiente inicial.

### Escena 02 — El gradiente indica hacia dónde bajar

- **Estado inicial:** Punto inicial y contornos de la escena 1.
- **Acción:** Sobre el mismo mapa de contornos, se dibujan muchas direcciones posibles desde un punto. Una comparación de productos escalares destaca la mayor subida y la dirección opuesta. Después se muestra un valle alargado para anticipar zigzag.
- **Qué debe inferirse:** El descenso de gradiente es una sucesión de pasos guiados por información local.
- **Fidelidad:** El gradiente define máximo crecimiento local; no garantiza que cualquier paso finito reduzca la función.

### Escena 03 — El algoritmo necesita dirección y tamaño de paso

- **Estado inicial:** La comparación de dos tamaños de paso de escena 1.
- **Acción:** El mismo gradiente genera tres longitudes de flecha. Una apenas se mueve, otra llega a una zona inferior, y otra salta al otro lado del valle. El punto y la escala se mantienen constantes; se muestra f(x_k) junto a cada paso.
- **Qué debe inferirse:** El método define la dirección; una búsqueda lineal decide si el paso es aceptable.
- **Fidelidad:** No sugerir que existe un único α óptimo para cualquier función o punto. El ejemplo numérico de escena 1 muestra una instancia concreta.

### Escena 04 — Armijo convierte “avanzar bastante” en una condición

- **Estado inicial:** Una trayectoria con salto grande.
- **Acción:** Se propone un paso grande en el mapa. Una tarjeta compara reducción real y reducción exigida; el paso se rechaza. α se reduce y una segunda trayectoria se acepta. En la pantalla queda una pequeña secuencia de intentos, no un bucle de código.
- **Qué debe inferirse:** La búsqueda lineal acepta un paso con reducción suficiente y rechaza uno insuficiente.
- **Fidelidad:** Armijo requiere una dirección de descenso, con ∇fᵀp<0. No fijar c o factor de reducción como universal del curso si la implementación no los especifica.

### Escena 05 — La curvatura clasifica el terreno

- **Estado inicial:** Curvas de nivel de la función cuadrática del cuaderno.
- **Acción:** Tres superficies aparecen con el mismo punto estacionario: cuenco, cúpula y silla. En cada una se dibujan cortes en dos direcciones y los signos de curvatura. Luego el Hessiano se relaciona con los valores propios.
- **Qué debe inferirse:** Gradiente cero identifica candidatos; Hessiano clasifica la curvatura local.
- **Fidelidad:** Criterio local para funciones C². No afirmar mínimo global sin convexidad u otro argumento global.

### Escena 06 — Newton usa la curvatura para escoger el paso

- **Estado inicial:** El Hessiano y los cortes de curvatura de escena 5.
- **Acción:** Se construye un cuenco cuadrático local sobre la superficie. El punto de mínimo del modelo se conecta con la solución del sistema Hs=−grad. Se compara el paso de Newton con el paso de gradiente en una elipse alargada.
- **Qué debe inferirse:** Newton utiliza la curvatura explícita; su calidad depende de la validez del modelo local.
- **Fidelidad:** Este es Newton para minimizar una función escalar; no confundir con Newton para resolver F(x)=0, que usa el Jacobiano del sistema.

### Escena 07 — BFGS aprende la curvatura mientras avanza

- **Estado inicial:** Contornos de un valle estrecho y una trayectoria inicial.
- **Acción:** Se muestra el valle de Rosenbrock. Una trayectoria de BFGS aprende el giro del valle con pasos sucesivos; el camino no se compara con una carrera universal, sino con una línea base de descenso simple bajo las mismas condiciones.
- **Qué debe inferirse:** BFGS aproxima curvatura a partir de información de primer orden.
- **Fidelidad:** Rosenbrock del Cuaderno 8. No mostrar cifras de iteraciones como ranking sin fijar tolerancias e implementaciones.

### Escena 08 — ¿De dónde salen los multiplicadores de Lagrange?

- **Estado inicial:** Curvas de nivel de f y una recta factible.
- **Acción:** En el plano aparecen círculos concéntricos de f=x²+y² centrados en el origen y la recta x+y=1. Un círculo crece hasta tocar la recta en un único punto; una recta tangente muestra que las curvas comparten dirección tangente. Se dibujan los dos gradientes, perpendiculares a sus respectivas curvas, y se revela que son paralelos.
- **Qué debe inferirse:** Los multiplicadores salen de la tangencia: el gradiente del objetivo queda normal a la región factible.
- **Fidelidad:** Ejemplo geométrico ilustrativo. La condición exige regularidad ∇g≠0 y es necesaria para candidatos interiores regulares, no una garantía automática de mínimo global.

### Escena 09 — Con desigualdades, importa qué borde está activo

- **Estado inicial:** El punto (2,1), segmento factible y curvas de distancia.
- **Acción:** Se dibuja el segmento factible entre (0,1) y (1,0), el punto objetivo (2,1) y círculos de distancia creciente. El primer contacto ocurre en (1,0), donde una cota está activa. Se ilumina la complementariedad como “holgura × multiplicador = 0”.
- **Qué debe inferirse:** Las restricciones no son un pie de página: pueden determinar que el óptimo se encuentre en un borde.
- **Fidelidad:** Ejemplo de SLSQP en Cuaderno 8. KKT requiere hipótesis de regularidad; en problemas convexos las condiciones adecuadas pueden certificar optimalidad global.

### Escena 10 — El algoritmo propone; el modelo y las condiciones justifican

- **Estado inicial:** Las cuatro escenas principales se alinean como resumen visual.
- **Acción:** Se reúnen cuatro capas: contornos y trayectoria de descenso, elipse de curvatura, círculo tangente a la restricción y marcador en el borde. La pantalla termina con un checklist corto: objetivo, variables, restricciones, candidato, verificación.
- **Qué debe inferirse:** Una decisión óptima solo tiene sentido respecto del modelo, las restricciones y los criterios de validación.
- **Fidelidad:** No presentar algoritmo como certificación de un óptimo global. Separar salida computacional de argumento matemático.

## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- No fijar segundos, FPS, cámaras, encuadres finales o transiciones técnicas antes de la voz aprobada.
