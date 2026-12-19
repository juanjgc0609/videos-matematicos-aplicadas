# Conceptos visuales — V013

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 01 — Una malla que explota al aumentar la dimensión

- **Estado inicial:** Cuadrado unidad dividido en celdas.
- **Acción:** Una malla 2D se refina; el conteo de celdas crece cuadráticamente. El cuadrado se transforma en una secuencia de cubos y luego en un hipercubo simbólico con contador N^d; no se intenta dibujar literalmente seis dimensiones.
- **Qué debe inferirse:** El crecimiento de costo con dimensión motiva métodos basados en muestreo.
- **Fidelidad:** Ejemplo de costo combinatorio de una cuadratura tensorial uniforme; otras cuadraturas pueden explotar estructura y no comparten exactamente ese costo.

### Escena 02 — Una integral puede convertirse en una esperanza

- **Estado inicial:** Puntos uniformes vacíos y una función escalar.
- **Acción:** Puntos uniformes aparecen sobre el cuadrado unidad. En cada punto se eleva una barra con altura f(u). Las alturas se reúnen en una suma y luego en un promedio. El dominio se extiende simbólicamente a d dimensiones sin fingir una visualización literal.
- **Qué debe inferirse:** Monte Carlo reemplaza una suma exhaustiva por un promedio de evaluaciones aleatorias.
- **Fidelidad:** La equivalencia se muestra para el cubo unidad y muestreo uniforme. Para otros dominios/distribuciones aparece una transformación o ponderación.

### Escena 03 — El promedio tiene variabilidad

- **Estado inicial:** Promedio y nube de alturas de la escena anterior.
- **Acción:** Se ejecutan varias corridas independientes con N creciente. El promedio oscila alrededor de una línea de referencia; una banda típica se estrecha gradualmente sin descenso monótono. Se compara N, 4N y 100N.
- **Qué debe inferirse:** Aumentar muestras reduce la escala típica del error, no garantiza mejora monótona de cada corrida.
- **Fidelidad:** La aproximación del error estándar requiere varianza finita y condiciones de muestreo apropiadas. No confundir error estándar con error absoluto verdadero.

### Escena 04 — Un experimento bidimensional que podemos comprobar

- **Estado inicial:** Cuadrado unidad con superficie exponencial.
- **Acción:** La superficie e^(x+y) se muestra sobre el cuadrado. Aparecen los puntos y sus alturas; luego se juntan en un promedio. Una regla horizontal indica el valor exacto y otra marca la estimación de la corrida.
- **Qué debe inferirse:** El estimador produce un resultado y el error estándar ofrece una medida de variabilidad muestral.
- **Fidelidad:** Una sola corrida reproducible; el error absoluto observado es ≈0.0081274. No usar el valor exacto como si fuese parte del algoritmo.

### Escena 05 — Al transformar el dominio, vuelve el Jacobiano

- **Estado inicial:** Nube uniforme sobre el cuadrado unidad.
- **Acción:** Se transforma una nube uniforme desde el cuadrado a una región curvada. La densidad visual de puntos cambia; después cada punto recibe un peso proporcional al Jacobiano y la suma ponderada recupera el peso del dominio original.
- **Qué debe inferirse:** El cambio de variables mantiene la integral si incorpora el Jacobiano.
- **Fidelidad:** La transformación debe cubrir el dominio con las hipótesis necesarias; no basta con deformar puntos sin corregir escala.

### Escena 06 — Cuasi-Monte Carlo organiza los puntos

- **Estado inicial:** Dominio de la escena anterior vacío para recibir las dos nubes.
- **Acción:** Dos paneles muestran el mismo número de puntos sobre el mismo cuadrado: una nube pseudoaleatoria y una secuencia Sobol. Se comparan huecos y agrupaciones con la misma escala, sin acelerar una nube ni ocultar puntos.
- **Qué debe inferirse:** Cuasi-Monte Carlo diseña cobertura; no convierte toda integral en un problema con error garantizado menor.
- **Fidelidad:** Sobol no debe llamarse simplemente “más uniforme en todo caso”; la ventaja depende de regularidad, dimensión, transformación y función.

### Escena 07 — Una comparación reproducible en seis dimensiones

- **Estado inicial:** La tabla de puntos de dos métodos de la escena anterior.
- **Acción:** Dos estimaciones aparecen sobre una recta numérica con el exacto. Se mantienen constantes integrando, dimensión, dominio y N. El resultado Sobol está muy cerca; un rótulo explícito dice “una realización reproducible, no una garantía general”.
- **Qué debe inferirse:** Comparación justa exige mismo problema y presupuesto; inferencia requiere réplicas o análisis adecuado.
- **Fidelidad:** No tratar el SE de MC como intervalo formal del resultado Sobol. Una sola corrida Sobol no proporciona por sí sola una estimación convencional de incertidumbre.

### Escena 08 — Una densidad conjunta también se integra

- **Estado inicial:** Superficie no normalizada que se eleva desde el cuadrado.
- **Acción:** Una superficie de densidad aparece sobre el cuadrado unidad. Se integra en una dirección y la proyección forma una marginal; se repite en la otra. Finalmente se representa el centro de masa probabilístico como esperanza.
- **Qué debe inferirse:** Las integrales múltiples pueden producir probabilidades y esperanzas.
- **Fidelidad:** La densidad integra uno. No confundir este ejemplo probabilístico con la matriz de covarianza del Cuaderno 3.

### Escena 09 — Elegir entre cuadratura, Monte Carlo y cuasi-Monte Carlo

- **Estado inicial:** Los tres métodos aparecen en paralelo.
- **Acción:** Se muestran tres problemas y una decisión razonada: baja dimensión y función suave → cuadratura; dimensión mayor y varianza finita → MC; integrando regular con estructura favorable → evaluar QMC. No hay podio de métodos.
- **Qué debe inferirse:** El mejor método depende de la estructura y de la evidencia que el problema requiere.
- **Fidelidad:** No dar una regla universal por dimensión sin considerar integrando y dominio.

## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- No fijar segundos, FPS, cámaras, encuadres finales o transiciones técnicas antes de la voz aprobada.
