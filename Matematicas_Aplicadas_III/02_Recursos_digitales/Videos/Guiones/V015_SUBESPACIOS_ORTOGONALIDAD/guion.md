# V015 — Qué información sobrevive a una transformación

**Curso:** Matemáticas Aplicadas III · **Unidad:** 1  
**ID curricular:** `VID-MAIII-U1-02`  
**Bloque:** subespacios, bases, independencia, ortogonalidad, proyecciones y QR  
**Locución estimada:** 822 palabras; 5.67 min a 145 palabras/min; aproximadamente 6.07 min con 7 % de pausas. No incluye retenciones visuales y no equivale a duración final del video.
**Material:** Cuadernos 2 y 3; Laboratorio 2; `simulador_proyecciones_ajuste.html`; Entregas 2 y 3.

## Pregunta narrativa

Una transformación puede reducir un espacio y hacer que distintas entradas produzcan la misma salida. ¿Cómo describimos qué información conserva, qué información pierde y cómo construimos una representación estable de lo que sí permanece?

## Escena 1 — Tres dimensiones entran; una dirección sale

**Narración**

Imagina que un sistema recibe tres cantidades independientes, pero solo entrega dos mediciones. No basta con contar entradas y salidas. Lo decisivo es saber qué direcciones del espacio puede distinguir el sistema.

En este ejemplo, las dos filas de la matriz son múltiplos entre sí. Aunque la salida tiene dos coordenadas, ambas se mueven siempre en la misma dirección. La imagen completa no llena el plano: queda sobre una recta.

Eso significa que el sistema comprime información. Hay cambios en la entrada que no alteran la salida. Antes de calcular una solución, necesitamos describir esa geometría.

**Dirección visual**

Mostrar una nube o retícula en R³ que se proyecta mediante A hacia R². La imagen se contrae a la recta generada por (1,3). No representar la transformación como una reducción física del espacio: indicar que es el mapa lineal definido por la matriz.

## Escena 2 — Los cuatro subespacios responden preguntas distintas

**Narración**

Antes de nombrarlos, hagamos cuatro preguntas. ¿Qué salidas puede producir la transformación? ¿Qué entradas se pierden porque terminan en cero? ¿Qué combinaciones de columnas describen las direcciones de entrada? ¿Qué relaciones entre las ecuaciones de salida son redundantes?

Para la matriz del cuaderno, las dos filas son proporcionales y el rango es uno. La imagen de A es la recta generada por (1,3). El núcleo contiene las entradas que la matriz envía al vector cero; aquí tiene dos dimensiones y puede describirse mediante dos direcciones independientes: (2,1,0) y (2,0,1).

Los espacios columna y núcleo izquierdo viven en R²; los espacios fila y núcleo viven en R³. No son cuatro nombres para lo mismo: cada uno describe qué información llega, qué se pierde y qué relaciones son redundantes.

**Dirección visual**

Dividir la pantalla en dos dominios espaciales que nunca se mezclan: a la izquierda R³ (entrada), a la derecha R² (salida). Presentar las cuatro preguntas una a una, con 3 s de retención después de cada una. Luego revelar: C(A) en R², N(A) en R³, C(Aᵀ) en R³, N(Aᵀ) en R². Mostrar bases concretas y dimensiones; no colocar un vector de R³ dentro del mismo sistema de ejes de R².

## Escena 3 — Rango, independencia y bases

**Narración**

Una base es un conjunto de direcciones suficientes para describir todo un subespacio sin redundancia. Si una columna puede construirse como combinación de otras, no añade una dirección nueva.

El rango cuenta cuántas columnas independientes —equivalentemente, cuántas filas independientes— tiene la matriz. El teorema rango-nulidad completa la cuenta: rango más dimensión del núcleo es el número de columnas. Para el núcleo izquierdo, el rango más su dimensión es el número de filas.

La independencia no es una propiedad decorativa. Determina cuánta información nueva aporta cada vector y si las coordenadas de una representación son únicas.

**Dirección visual**

Construir una base a partir de columnas: primero tres flechas, luego mostrar que una es combinación de las otras y retirarla sin cambiar el subespacio generado. Dejar visible la relación rango–nulidad con dimensiones 1+2=3 y 1+1=2 del ejemplo.

## Escena 4 — La ortogonalidad separa lo explicable de lo que queda

**Narración**

Cuando buscamos la parte de un vector que pertenece a un subespacio, la proyección ortogonal elige el punto más cercano. La diferencia entre el vector original y su proyección es el residuo, y ese residuo es perpendicular al subespacio.

Esta propiedad transforma un problema geométrico en una condición algebraica. Si Q contiene columnas ortonormales que forman una base del subespacio, la proyección se calcula como Q por Q transpuesta por el vector. El residuo queda fuera del subespacio, pero en una dirección ortogonal a todo lo que la base puede explicar.

No estamos borrando el residuo. Estamos separando la parte explicada de la parte que el modelo no puede representar.

**Dirección visual**

Mostrar un vector b, su proyección p y el residuo r=b−p. Dibujar un ángulo recto solo después de construir la perpendicularidad. Incluir brevemente `P=QQᵀ` y `Qᵀr=0` cuando la geometría ya esté visible.

## Escena 5 — Construir una base ortogonal

**Narración**

¿Y si los vectores que recibimos no son perpendiculares? El proceso de Gram–Schmidt construye una base ortogonal a partir de ellos. Toma el siguiente vector, le resta sus proyecciones sobre las direcciones ya construidas y conserva solo la parte nueva.

Después normaliza cada vector para que tenga longitud uno. El procedimiento no inventa dimensiones: reorganiza las direcciones del subespacio para que los cálculos sean más claros.

Observa qué ocurre cuando dos vectores de entrada se acercan a estar alineados. La parte que queda después de restar la proyección se vuelve muy pequeña. En aritmética finita, esa resta puede perder precisión y la ortogonalidad calculada puede deteriorarse.

**Dirección visual**

Usar el control de ángulo del simulador o una escena equivalente: dos vectores pasan de estar separados a casi paralelos. Mostrar el vector proyectado y el residuo ortogonal; cuando el ángulo tiende a cero, el residuo se contrae. No dibujar un vector residual de longitud cero como si siguiera definiendo una dirección.

## Escena 6 — QR: una base ortonormal y una matriz triangular

**Narración**

La factorización QR expresa una matriz como el producto de Q por R. Las columnas de Q son ortonormales: cada una tiene longitud uno y dos columnas distintas son perpendiculares. R es triangular superior; sus entradas guardan los coeficientes que permiten reconstruir A a partir de esa base.

Gram–Schmidt permite entender cómo se construye Q, pero el procedimiento clásico puede perder ortogonalidad cuando los vectores están casi alineados. El Gram–Schmidt modificado, una segunda pasada de reortogonalización y los reflectores de Householder ofrecen alternativas numéricas con propiedades de estabilidad distintas.

La idea no es memorizar nombres. Es comprender qué aporta la base ortonormal y por qué la forma de calcularla importa cuando los datos están cerca de la dependencia.

**Dirección visual**

Animar A→QR. Primero mostrar columnas de Q como vectores unitarios perpendiculares; mantener visible `QᵀQ=I`. Después revelar R como triangular superior y comprobar visualmente que QR reconstruye A. En un segundo panel, acercar dos columnas de entrada a la dependencia y comparar la pérdida de ortogonalidad entre Gram–Schmidt clásico, MGS con reortogonalización y Householder, usando resultados numéricos etiquetados. No afirmar que Q corrige el condicionamiento de A.

## Escena 7 — La conexión con ajustar datos

**Narración**

Ahora podemos anticipar lo que ocurrirá cuando los datos no quepan exactamente en un modelo. El mejor ajuste lineal será una proyección sobre el espacio columna de la matriz de diseño. El residuo será ortogonal a ese espacio.

Por eso las proyecciones y la ortogonalidad no son un tema separado de mínimos cuadrados. Son la geometría que explica por qué el ajuste tiene la propiedad que tiene. En el siguiente bloque veremos cómo esa geometría produce una solución y cómo elegimos una ruta numérica estable para calcularla.

**Dirección visual**

Hacer que el espacio columna se convierta en la familia de rectas o modelos que se ajustarán en V016. La misma idea de proyección debe persistir, pero ahora el vector b representa observaciones y la imagen representa los valores predichos.

## Escena 8 — Preparar la exploración

**Narración**

En el Laboratorio 2 y en las Entregas 2 y 3 vas a explorar bases, proyecciones, ortogonalidad y QR. Antes de mover un control, predice qué debería ocurrir si las columnas se acercan a depender unas de otras.

Después compara la predicción con el residuo, la ortogonalidad y la estabilidad de la base. La pregunta no es solo si una factorización funciona, sino qué información conserva y qué tan confiable es la representación que construimos.

**Dirección visual**

Cierre visual con las cuatro piezas conectadas: subespacio, proyección, residuo y factorización QR. La transición prepara el ajuste de datos sin presentar todavía las ecuaciones normales.

---

## Notas de fidelidad

- Matriz de los cuatro subespacios: `[[1,-2,-2],[3,-6,-6]]`; rango 1; bases verificables: `C(A)=span{(1,3)}`, `C(Aᵀ)=span{(1,-2,-2)}`, `N(A)=span{(2,1,0),(2,0,1)}`, `N(Aᵀ)=span{(-3,1)}`.
- Las dimensiones cumplen rango-nulidad en R³ y el teorema equivalente para el núcleo izquierdo en R².
- Gram–Schmidt clásico puede perder ortogonalidad en aritmética finita para vectores casi dependientes; no se afirma que siempre falle.
- QR se introduce como estructura geométrica y numérica. Householder se presenta como una alternativa más estable para factorización densa.
