# V011 — Encontrar el mejor punto: descenso de gradiente, curvatura y restricciones

**Identificador curricular:** `VID-MAII-U2-02`  
**Curso:** Matemáticas Aplicadas II · Unidad 2  
**Cuadernos:** Cuadernos 6–7 — Extremos, optimización multivariable, Newton, Armijo, BFGS, Lagrange, KKT y SLSQP  
**Laboratorio de preparación:** Laboratorio 2 — Geometría, gradiente y optimización  
**Simulador asociado:** `simulador_optimizacion_multivariable.html`  
**Resultado de aprendizaje:** RA4

## Propósito conceptual
Comprender cómo se formula y resuelve un problema de optimización multivariable: geometría de niveles, descenso de gradiente y selección de paso, Hessiano, Newton, BFGS y restricciones mediante Lagrange/KKT.

## Pregunta narrativa central
¿Cómo pasamos de una función con muchas entradas a una decisión justificable, y cómo cambian las condiciones cuando la solución debe respetar restricciones?

## Criterio de narración
La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador deben abrir pausas reales de predicción en una etapa posterior de voz/edición; no se fijan segundos en esta fase. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

## Guion dialogado y dirección visual

### Escena 01. Un paso puede mejorar o empeorar la decisión

**Intención narrativa:** Abrir con el mismo problema del cuaderno y una predicción cuantitativa.

**Narración:**

«Imagina que un modelo tiene dos parámetros y queremos reducir su función de pérdida. Empezamos en el punto (2.8, 1.7). Con un paso de tamaño 0.12, la función baja de 20.25 a 4.23144. Parece un avance enorme. Pero si usamos un paso de 0.28 desde exactamente el mismo punto, el valor sube a 21.33864: empeoramos. La dirección de descenso no basta. También debemos decidir cuánto avanzar. ¿Cómo construimos esa decisión sin tantear a ciegas?»

**Dirección visual conceptual:**

Se ve un mapa de curvas de nivel de f(x,y)=4(x−1)²+(y+1)². El punto inicial (2.8,1.7) se ilumina. Dos trayectorias salen de él: paso α=.12 llega a (1.072,1.052), paso α=.28 salta a (−1.232,.188) y cae en una curva de nivel de mayor valor. Los números aparecen al final, tras ver las trayectorias.

**Formulación matemática / datos:**

f=4(x−1)²+(y+1)². f(2.8,1.7)=20.25. α=.12: x₁=(1.072,1.052), f=4.23144. α=.28: x₁=(−1.232,.188), f=21.33864.

**Fidelidad y límites:**

Ejemplo exacto del Cuaderno 7. Ambos pasos parten del mismo punto y utilizan el mismo gradiente inicial.

### Escena 02. El gradiente indica hacia dónde bajar

**Intención narrativa:** Derivar la dirección de descenso a partir de curvas de nivel.

**Narración:**

«En cada punto, el gradiente apunta hacia el crecimiento más rápido. Por eso, su opuesto es la dirección de descenso más rápido entre todas las direcciones unitarias. En un mapa de curvas de nivel, el gradiente es perpendicular al contorno. La flecha de descenso cruza los niveles hacia valores menores. Pero la geometría también importa: en un valle estrecho, la dirección más empinada puede apuntar de lado a lado y producir zigzags.»

**Dirección visual conceptual:**

Sobre el mismo mapa de contornos, se dibujan muchas direcciones posibles desde un punto. Una comparación de productos escalares destaca la mayor subida y la dirección opuesta. Después se muestra un valle alargado para anticipar zigzag.

**Formulación matemática / datos:**

p_k=−∇f(x_k); D_uf=∇f·u, ||u||=1.

**Fidelidad y límites:**

El gradiente define máximo crecimiento local; no garantiza que cualquier paso finito reduzca la función.

### Escena 03. El algoritmo necesita dirección y tamaño de paso

**Intención narrativa:** Explicar la actualización y el problema de elegir α.

**Narración:**

«La actualización es sencilla de escribir: el siguiente punto es el actual menos el tamaño de paso multiplicado por el gradiente. Pero α controla cuánto confiamos en la información local. Si es demasiado pequeño, avanzamos lentamente. Si es demasiado grande, podemos cruzar el valle o incluso aumentar el objetivo. Una constante elegida una sola vez puede funcionar en una región y fallar en otra. Por eso los métodos prácticos revisan el paso.»

**Dirección visual conceptual:**

El mismo gradiente genera tres longitudes de flecha. Una apenas se mueve, otra llega a una zona inferior, y otra salta al otro lado del valle. El punto y la escala se mantienen constantes; se muestra f(x_k) junto a cada paso.

**Formulación matemática / datos:**

x_(k+1)=x_k−α_k∇f(x_k).

**Fidelidad y límites:**

No sugerir que existe un único α óptimo para cualquier función o punto. El ejemplo numérico de escena 1 muestra una instancia concreta.

### Escena 04. Armijo convierte “avanzar bastante” en una condición

**Intención narrativa:** Explicar búsqueda lineal/backtracking y la condición suficiente.

**Narración:**

«La búsqueda lineal de Armijo prueba un paso y pregunta si la disminución obtenida es suficiente respecto de lo que predice la pendiente local. Si no lo es, reduce α y vuelve a probar. No es una penalización ni un fracaso del algoritmo: es un mecanismo para evitar confiar demasiado en una aproximación local. La condición exige que la función nueva no supere la actual más una fracción controlada de la disminución predicha.»

**Dirección visual conceptual:**

Se propone un paso grande en el mapa. Una tarjeta compara reducción real y reducción exigida; el paso se rechaza. α se reduce y una segunda trayectoria se acepta. En la pantalla queda una pequeña secuencia de intentos, no un bucle de código.

**Formulación matemática / datos:**

f(x+αp)≤f(x)+cα∇f(x)ᵀp, 0<c<1, p=−∇f(x).

**Fidelidad y límites:**

Armijo requiere una dirección de descenso, con ∇fᵀp<0. No fijar c o factor de reducción como universal del curso si la implementación no los especifica.

### Escena 05. La curvatura clasifica el terreno

**Intención narrativa:** Introducir Hessiano y criterios de extremos locales.

**Narración:**

«El gradiente puede ser cero en un mínimo, un máximo o una silla. Para distinguirlos necesitamos mirar la curvatura en más de una dirección. El Hessiano reúne las segundas derivadas. Si todos sus valores propios son positivos, la superficie se curva hacia arriba en todas las direcciones: tenemos un mínimo local estricto. Si todos son negativos, un máximo local estricto. Si hay signos distintos, aparece una silla. Si alguno es cero, el criterio puede no decidir.»

**Dirección visual conceptual:**

Tres superficies aparecen con el mismo punto estacionario: cuenco, cúpula y silla. En cada una se dibujan cortes en dos direcciones y los signos de curvatura. Luego el Hessiano se relaciona con los valores propios.

**Formulación matemática / datos:**

H_f(x*) simétrico. Definido positivo: mínimo local estricto; definido negativo: máximo local estricto; indefinido: punto silla.

**Fidelidad y límites:**

Criterio local para funciones C². No afirmar mínimo global sin convexidad u otro argumento global.

### Escena 06. Newton usa la curvatura para escoger el paso

**Intención narrativa:** Mostrar derivación de Newton para minimización y sus límites.

**Narración:**

«Podemos ir más allá de seguir solo la pendiente. Cerca del punto, aproximamos la función por un modelo cuadrático: valor actual, término lineal y curvatura. El mínimo de ese modelo satisface un sistema lineal cuyo lado derecho es el gradiente negativo y cuya matriz es el Hessiano. Ese es el paso de Newton para optimización. Si el Hessiano es definido positivo, el paso es de descenso. Si es indefinido o casi singular, el paso puede ser inadecuado y hacen falta salvaguardas, como regiones de confianza o modificaciones de curvatura.»

**Dirección visual conceptual:**

Se construye un cuenco cuadrático local sobre la superficie. El punto de mínimo del modelo se conecta con la solución del sistema Hs=−grad. Se compara el paso de Newton con el paso de gradiente en una elipse alargada.

**Formulación matemática / datos:**

f(x+s)≈f(x)+∇fᵀs+½sᵀHs; Hs=−∇f.

**Fidelidad y límites:**

Este es Newton para minimizar una función escalar; no confundir con Newton para resolver F(x)=0, que usa el Jacobiano del sistema.

### Escena 07. BFGS aprende la curvatura mientras avanza

**Intención narrativa:** Explicar cuasi-Newton y el valle de Rosenbrock como ejemplo.

**Narración:**

«Calcular y almacenar un Hessiano exacto puede ser costoso. Un método cuasi-Newton como BFGS construye una aproximación a la curvatura usando cómo cambian la posición y el gradiente entre iteraciones. En el valle estrecho de Rosenbrock, las curvas de nivel forman una garganta curva. El método no conoce de antemano toda la curvatura: la va aprendiendo a partir de la información acumulada. En el curso también se mencionan momentum y Nesterov como extensiones para modificar la trayectoria del descenso; no reemplazan el análisis de paso ni garantizan acelerar cualquier problema. No es un método ganador universal: el desempeño depende del problema, del escalamiento y de la búsqueda lineal.»

**Dirección visual conceptual:**

Se muestra el valle de Rosenbrock. Una trayectoria de BFGS aprende el giro del valle con pasos sucesivos; el camino no se compara con una carrera universal, sino con una línea base de descenso simple bajo las mismas condiciones.

**Formulación matemática / datos:**

f(x,y)=100(y−x²)²+(1−x)²; BFGS aproxima la matriz Hessiana inversa a partir de diferencias de gradientes y desplazamientos.

**Fidelidad y límites:**

Rosenbrock del Cuaderno 8. No mostrar cifras de iteraciones como ranking sin fijar tolerancias e implementaciones.

### Escena 08. ¿De dónde salen los multiplicadores de Lagrange?

**Intención narrativa:** Derivar geométricamente la condición de Lagrange, no presentarla como fórmula mágica.

**Narración:**

«Hasta aquí podíamos movernos libremente. Pero ¿qué pasa si solo son válidos los puntos de una curva o superficie? Imagina que queremos minimizar la distancia al origen, pero debemos permanecer sobre la recta x+y=1. La región factible es esa recta. En el punto óptimo, moverse a lo largo de la recta no puede disminuir más la función. Por eso la curva de nivel de la función objetivo toca la restricción sin cruzarla: ambas tienen la misma dirección tangente. Sus normales, los gradientes, deben ser paralelos. De ahí aparece la ecuación de Lagrange: el gradiente del objetivo es un múltiplo del gradiente de la restricción.»

**Dirección visual conceptual:**

En el plano aparecen círculos concéntricos de f=x²+y² centrados en el origen y la recta x+y=1. Un círculo crece hasta tocar la recta en un único punto; una recta tangente muestra que las curvas comparten dirección tangente. Se dibujan los dos gradientes, perpendiculares a sus respectivas curvas, y se revela que son paralelos.

**Formulación matemática / datos:**

g(x,y)=x+y−1=0. En el óptimo regular: ∇f=λ∇g. Para f=x²+y²: (2x,2y)=λ(1,1) y x+y=1 ⇒ (x*,y*)=(0.5,0.5), λ=1.

**Fidelidad y límites:**

Ejemplo geométrico ilustrativo. La condición exige regularidad ∇g≠0 y es necesaria para candidatos interiores regulares, no una garantía automática de mínimo global.

### Escena 09. Con desigualdades, importa qué borde está activo

**Intención narrativa:** Introducir KKT, complementariedad y el ejemplo SLSQP del Cuaderno 8.

**Narración:**

«Las restricciones reales suelen incluir desigualdades: una variable no puede ser negativa, un recurso no puede superar un límite. En el óptimo algunas restricciones quedan activas y otras no. Las condiciones KKT incorporan factibilidad, estacionariedad, multiplicadores con signo y complementariedad: una restricción que no está tocando el borde tiene multiplicador cero. En el ejemplo del cuaderno buscamos el punto del segmento x+y=1, con x e y no negativos, más cercano a (2,1). La solución cae en el extremo (1,0): la cota y≥0 está activa; junto con x+y=1 fuerza x=1. No se ha añadido una cota superior nueva: el extremo aparece por la combinación de restricciones.»

**Dirección visual conceptual:**

Se dibuja el segmento factible entre (0,1) y (1,0), el punto objetivo (2,1) y círculos de distancia creciente. El primer contacto ocurre en (1,0), donde una cota está activa. Se ilumina la complementariedad como “holgura × multiplicador = 0”.

**Formulación matemática / datos:**

Minimizar (x−2)²+(y−1)², sujeto a x+y=1, x≥0, y≥0. Solución (1,0). KKT: factibilidad primal/dual, estacionariedad y complementariedad.

**Fidelidad y límites:**

Ejemplo de SLSQP en Cuaderno 8. KKT requiere hipótesis de regularidad; en problemas convexos las condiciones adecuadas pueden certificar optimalidad global.

### Escena 10. El algoritmo propone; el modelo y las condiciones justifican

**Intención narrativa:** Cerrar con síntesis y transferencia al laboratorio.

**Narración:**

«Descenso de gradiente usa la pendiente y necesita un tamaño de paso. Newton incorpora curvatura; BFGS la aproxima. Cuando existen restricciones, la geometría de Lagrange y las condiciones KKT describen qué debe cumplir un candidato. Herramientas como SLSQP ayudan a calcular, pero su mensaje de éxito no sustituye la comprobación de restricciones, gradiente y sensibilidad. En el Laboratorio 2 no basta con reportar un punto: tendrás que explicar por qué es una buena decisión para el modelo que formulaste.»

**Dirección visual conceptual:**

Se reúnen cuatro capas: contornos y trayectoria de descenso, elipse de curvatura, círculo tangente a la restricción y marcador en el borde. La pantalla termina con un checklist corto: objetivo, variables, restricciones, candidato, verificación.

**Formulación matemática / datos:**

Descenso: x_{k+1}=x_k−α_k∇f. Lagrange: ∇f=λ∇g. KKT para desigualdades.

**Fidelidad y límites:**

No presentar algoritmo como certificación de un óptimo global. Separar salida computacional de argumento matemático.

## Continuidad entre escenas
El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

## Alcance de esta versión
Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; no fijan cámara definitiva, keyframes, segundos de animación ni técnica de producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
