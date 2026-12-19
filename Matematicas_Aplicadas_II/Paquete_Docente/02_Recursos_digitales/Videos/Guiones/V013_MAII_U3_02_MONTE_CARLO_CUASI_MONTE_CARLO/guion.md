# V013 — Integrar sin recorrer cada celda: Monte Carlo y cuasi-Monte Carlo

**Identificador curricular:** `VID-MAII-U3-02`  
**Curso:** Matemáticas Aplicadas II · Unidad 3  
**Cuadernos:** Cuaderno 12 — Monte Carlo, cuasi-Monte Carlo, densidades y esperanzas<br>
**Laboratorio de preparación:** Laboratorio 3 — Integración múltiple y Monte Carlo  
**Simulador asociado:** `simulador_integracion_multiple.html`  
**Resultado de aprendizaje:** RA5

## Propósito conceptual
Interpretar la integral como esperanza, construir estimadores Monte Carlo, cuantificar variabilidad, comprender la escala N⁻¹ᐟ² y comparar con cuasi-Monte Carlo/Sobol bajo presupuestos equivalentes.

## Pregunta narrativa central
¿Cómo estimamos una integral cuando una malla regular se vuelve demasiado costosa, y qué evidencia necesitamos para confiar en el promedio?

## Criterio de narración
La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador deben abrir pausas reales de predicción en una etapa posterior de voz/edición; no se fijan segundos en esta fase. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

## Guion dialogado y dirección visual

### Escena 01. Una malla que explota al aumentar la dimensión

**Intención narrativa:** Motivar Monte Carlo por costo de discretización y dimensión.

**Narración:**

«Para integrar una función sobre un cuadrado, una malla de cien divisiones por lado necesita diez mil celdas. En seis dimensiones, cien divisiones por coordenada exigirían un millón de millones de celdas. La idea de sumar pequeñas cajas sigue siendo válida, pero el costo crece demasiado rápido. ¿Podemos estimar la misma cantidad sin visitar todas las celdas?»

**Dirección visual conceptual:**

Una malla 2D se refina; el conteo de celdas crece cuadráticamente. El cuadrado se transforma en una secuencia de cubos y luego en un hipercubo simbólico con contador N^d; no se intenta dibujar literalmente seis dimensiones.

**Formulación matemática / datos:**

N^d celdas con N divisiones por coordenada y dimensión d.

**Fidelidad y límites:**

Ejemplo de costo combinatorio de una cuadratura tensorial uniforme; otras cuadraturas pueden explotar estructura y no comparten exactamente ese costo.

### Escena 02. Una integral puede convertirse en una esperanza

**Intención narrativa:** Derivar estimador Monte Carlo a partir de una variable uniforme.

**Narración:**

«Si el dominio es el cubo unidad y elegimos un punto al azar con distribución uniforme, el valor esperado de la función en ese punto coincide con su integral. La integral se convierte en una esperanza. Y una esperanza puede estimarse mediante un promedio de muestras. Ya no intentamos visitar todos los puntos de una rejilla: observamos una colección de puntos y promediamos lo que la función vale en ellos.»

**Dirección visual conceptual:**

Puntos uniformes aparecen sobre el cuadrado unidad. En cada punto se eleva una barra con altura f(u). Las alturas se reúnen en una suma y luego en un promedio. El dominio se extiende simbólicamente a d dimensiones sin fingir una visualización literal.

**Formulación matemática / datos:**

I=∫_[0,1]^d f(u)du=E[f(U)], U~Unif([0,1]^d); Î_N=(1/N)Σᵢ f(Uᵢ).

**Fidelidad y límites:**

La equivalencia se muestra para el cubo unidad y muestreo uniforme. Para otros dominios/distribuciones aparece una transformación o ponderación.

### Escena 03. El promedio tiene variabilidad

**Intención narrativa:** Explicar error estándar, tasa N⁻¹/² y no monotonía.

**Narración:**

«Dos corridas con el mismo número de muestras pueden producir promedios distintos. Si las evaluaciones tienen varianza finita y las muestras son independientes, el error estándar del promedio se estima con la desviación estándar muestral dividida por la raíz de N. Por eso la escala típica del error es uno sobre raíz de N. Si queremos reducirlo a la mitad, necesitamos aproximadamente cuadruplicar las muestras. El error estándar estima la variabilidad del estimador bajo el modelo de muestreo; no es automáticamente el error absoluto que observamos frente al valor exacto. Y hay un detalle esencial: una nueva muestra puede empeorar temporalmente la estimación. La convergencia no es una promesa de mejora en cada paso.»

**Dirección visual conceptual:**

Se ejecutan varias corridas independientes con N creciente. El promedio oscila alrededor de una línea de referencia; una banda típica se estrecha gradualmente sin descenso monótono. Se compara N, 4N y 100N.

**Formulación matemática / datos:**

SE(Î_N)≈s/√N; escala típica O(N⁻¹/²).

**Fidelidad y límites:**

La aproximación del error estándar requiere varianza finita y condiciones de muestreo apropiadas. No confundir error estándar con error absoluto verdadero.

### Escena 04. Un experimento bidimensional que podemos comprobar

**Intención narrativa:** Presentar un ejemplo con integral exacta, MC y SE.

**Narración:**

«Tomemos la función exponencial de x más y sobre el cuadrado unidad. Esta integral se puede calcular exactamente: el cuadrado de e menos uno, aproximadamente 2.95249. En una corrida reproducible con cien mil muestras pseudoaleatorias, el promedio es aproximadamente 2.94437, con error estándar estimado 0.00386. El valor exacto permite evaluar esta corrida; el algoritmo Monte Carlo no lo conoce de antemano.»

**Dirección visual conceptual:**

La superficie e^(x+y) se muestra sobre el cuadrado. Aparecen los puntos y sus alturas; luego se juntan en un promedio. Una regla horizontal indica el valor exacto y otra marca la estimación de la corrida.

**Formulación matemática / datos:**

I=(e−1)²≈2.95249244. Semilla 2026, N=100000: MC≈2.94436504; SE≈0.00386189.

**Fidelidad y límites:**

Una sola corrida reproducible; el error absoluto observado es ≈0.0081274. No usar el valor exacto como si fuese parte del algoritmo.

### Escena 05. Al transformar el dominio, vuelve el Jacobiano

**Intención narrativa:** Conectar Monte Carlo y cambio de variables de V012.

**Narración:**

«Si el dominio no es el cubo unidad, podemos transformar puntos desde un dominio sencillo hacia la región que queremos. Pero una transformación puede estirar unas zonas y comprimir otras. Para conservar la integral original debemos ponderar cada muestra por el valor absoluto del determinante Jacobiano. La misma geometría que apareció en el cambio de variables también aparece al diseñar un muestreo correcto.»

**Dirección visual conceptual:**

Se transforma una nube uniforme desde el cuadrado a una región curvada. La densidad visual de puntos cambia; después cada punto recibe un peso proporcional al Jacobiano y la suma ponderada recupera el peso del dominio original.

**Formulación matemática / datos:**

∫_D f(x)dx=∫_[0,1]^d f(T(u))|det DT(u)|du, para una parametrización adecuada.

**Fidelidad y límites:**

La transformación debe cubrir el dominio con las hipótesis necesarias; no basta con deformar puntos sin corregir escala.

### Escena 06. Cuasi-Monte Carlo organiza los puntos

**Intención narrativa:** Presentar baja discrepancia y secuencias Sobol con comparación justa.

**Narración:**

«El muestreo pseudoaleatorio puede dejar huecos y formar agrupaciones. Cuasi-Monte Carlo utiliza puntos de baja discrepancia, diseñados para cubrir el dominio de manera más uniforme. Las secuencias de Sobol son un ejemplo. No son simplemente números aleatorios más rápidos: su distribución está estructurada. En problemas suficientemente regulares pueden mejorar la precisión para el mismo número de evaluaciones, aunque no existe una mejora universal para toda función o dimensión.»

**Dirección visual conceptual:**

Dos paneles muestran el mismo número de puntos sobre el mismo cuadrado: una nube pseudoaleatoria y una secuencia Sobol. Se comparan huecos y agrupaciones con la misma escala, sin acelerar una nube ni ocultar puntos.

**Formulación matemática / datos:**

Puntos pseudoaleatorios frente a secuencia de baja discrepancia; igual N, dominio e integrando.

**Fidelidad y límites:**

Sobol no debe llamarse simplemente “más uniforme en todo caso”; la ventaja depende de regularidad, dimensión, transformación y función.

### Escena 07. Una comparación reproducible en seis dimensiones

**Intención narrativa:** Mostrar el resultado del Cuaderno 12 con cautela estadística.

**Narración:**

«En seis dimensiones, usemos el mismo integrando, el mismo cubo y sesenta y cinco mil quinientas treinta y seis evaluaciones. El valor exacto es aproximadamente 0.06379689. En esta corrida pseudoaleatoria, Monte Carlo da 0.06427264; la corrida Sobol aleatorizada da 0.06379710. La segunda quedó mucho más cerca en este experimento. Pero una realización no demuestra una superioridad universal. Para estudiar la variabilidad de Sobol aleatorizado necesitamos varias réplicas independientes.»

**Dirección visual conceptual:**

Dos estimaciones aparecen sobre una recta numérica con el exacto. Se mantienen constantes integrando, dimensión, dominio y N. El resultado Sobol está muy cerca; un rótulo explícito dice “una realización reproducible, no una garantía general”.

**Formulación matemática / datos:**

I=(1−e⁻¹)^6≈0.063796887676. Semilla 2026, N=65536: MC≈0.064272643892; SE≈0.000195741530; Sobol scrambled≈0.063797103868.

**Fidelidad y límites:**

No tratar el SE de MC como intervalo formal del resultado Sobol. Una sola corrida Sobol no proporciona por sí sola una estimación convencional de incertidumbre.

### Escena 08. Una densidad conjunta también se integra

**Intención narrativa:** Conectar integración múltiple, marginales y esperanza.

**Narración:**

«Una integral múltiple también puede representar probabilidad. Sobre el cuadrado unidad, la función p(x,y)=x+y es una densidad conjunta válida: es no negativa y su integral total vale uno. Si integramos respecto de y obtenemos la marginal de x; si integramos respecto de x, la de y. Y al ponderar por la variable correspondiente obtenemos su esperanza. La integral conecta geometría con probabilidades y promedios.»

**Dirección visual conceptual:**

Una superficie de densidad aparece sobre el cuadrado unidad. Se integra en una dirección y la proyección forma una marginal; se repite en la otra. Finalmente se representa el centro de masa probabilístico como esperanza.

**Formulación matemática / datos:**

p(x,y)=x+y, 0≤x,y≤1; p_X(x)=x+1/2; p_Y(y)=y+1/2; E[X]=E[Y]=7/12.

**Fidelidad y límites:**

La densidad integra uno. No confundir este ejemplo probabilístico con la matriz de covarianza del Cuaderno 3.

### Escena 09. Elegir entre cuadratura, Monte Carlo y cuasi-Monte Carlo

**Intención narrativa:** Cerrar con criterios de selección en lugar de ranking.

**Narración:**

«Monte Carlo no es la respuesta automática a toda integral de alta dimensión. Si hay pocas variables, una función suave y límites sencillos, la cuadratura adaptativa puede ser más eficiente. Si la dimensión crece o la geometría dificulta una malla, Monte Carlo y cuasi-Monte Carlo pueden ser alternativas. La elección depende de la dimensión, regularidad, dominio, varianza, presupuesto y tolerancia. En el Laboratorio 3 tendrás que explicar no solo qué número obtuviste, sino por qué el método elegido ofrece evidencia suficiente.»

**Dirección visual conceptual:**

Se muestran tres problemas y una decisión razonada: baja dimensión y función suave → cuadratura; dimensión mayor y varianza finita → MC; integrando regular con estructura favorable → evaluar QMC. No hay podio de métodos.

**Formulación matemática / datos:**

Comparar costo, regularidad, dimensión, error y presupuesto de evaluaciones.

**Fidelidad y límites:**

No dar una regla universal por dimensión sin considerar integrando y dominio.

## Continuidad entre escenas
El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

## Alcance de esta versión
Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; no fijan cámara definitiva, keyframes, segundos de animación ni técnica de producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
