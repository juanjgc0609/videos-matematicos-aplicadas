# V020 — Encontrar la dirección que organiza los datos

**Curso:** Matemáticas Aplicadas III · **Unidad:** 3  
**ID curricular:** `VID-MAIII-U3-03`  
**Locución estimada:** 844 palabras; 5.82 min a 145 palabras/min; aproximadamente 6.23 min con 7 % de pausas. No incluye retenciones visuales y no equivale a duración final del video.
**Bloque:** covarianza, correlación, PCA, SVD, reducción de dimensión, validación y distancia de Mahalanobis  
**Material:** Cuaderno 11; Laboratorio 3; `simulador_pca.html`; Entrega 7.  
**Estado:** guion escrito; sin voz, animatic ni render.

## Pregunta narrativa

Cuando una nube de datos se alarga en una dirección, ¿qué nos está diciendo esa dirección y qué información perdemos al proyectar todo sobre ella? El episodio sigue una misma nube desde su geometría hasta una decisión de reducción dimensional y sus límites.

## Escena 1 — La nube tiene una dirección favorita

**Narración**

Imagina que cada punto de esta nube representa una observación con dos características. Los puntos no llenan el plano por igual: parecen formar una elipse inclinada. Si tuviéramos que resumir toda la nube con una sola dirección, ¿cuál elegirías?

Podríamos escoger el eje horizontal, el vertical o una diagonal. Pero no queremos elegir a ojo. Buscamos una dirección que conserve la mayor variación posible cuando proyectemos los datos sobre ella. Esa pregunta es el punto de partida del análisis de componentes principales.

**Dirección visual**

Mostrar una nube sintética de dos variables, sin ejes con unidades físicas inventadas. La nube debe ser alargada y diagonal. Dibujar tres direcciones candidatas de proyección; al proyectar, los puntos dejan sombras sobre cada eje. La dirección más informativa se descubre después, no se ilumina desde el primer cuadro.

## Escena 2 — Primero, el centro; después, la variación conjunta

**Narración**

Antes de buscar direcciones, quitamos el desplazamiento medio de cada variable. Centrar significa restar a cada columna su media; no significa cambiar la escala ni borrar la dispersión. Así la nube queda referida a su centro, y podemos estudiar cómo varían juntas las características.

La matriz de covarianza reúne esa información. Su diagonal contiene las varianzas; fuera de la diagonal aparecen las covarianzas. Una covarianza positiva indica que las variables tienden a desviarse en el mismo sentido. Su magnitud, sin embargo, depende de las unidades: no podemos comparar directamente cualquier covarianza como si fuera una medida universal.

**Dirección visual**

La nube se traslada hasta que su centro coincide con el origen, sin cambiar su forma. Luego mostrar la matriz de covarianza como un mapa de cuatro entradas: dos varianzas y dos covarianzas iguales por simetría. No cambiar la nube al centrarla salvo por la traslación.

## Escena 3 — Correlación: la asociación en una escala común

**Narración**

Si cambiamos una variable de metros a milímetros, su varianza y su covarianza cambian de escala. La correlación normaliza la covarianza mediante las desviaciones estándar y queda entre menos uno y uno. Permite comparar la intensidad y el signo de una asociación lineal sin conservar las unidades originales.

En el experimento del cuaderno, la correlación muestral entre las dos variables es aproximadamente cero coma ochenta y cinco. Es una asociación lineal positiva marcada, pero no demuestra que una variable cause la otra. Tampoco significa que todos los puntos estén sobre una recta.

**Dirección visual**

Mantener la nube y mostrar la correlación como un número conectado a la inclinación elíptica. Cambiar las unidades de un eje y demostrar que la nube se reescala, mientras la correlación no cambia. Evitar representar correlación como causalidad o como una medida de cualquier dependencia no lineal.

## Escena 4 — De la pregunta geométrica a un problema de máximo

**Narración**

Tomemos una dirección unitaria y proyectemos cada punto centrado sobre ella. La varianza de esas proyecciones puede escribirse como una forma cuadrática: la dirección multiplicada por la matriz de covarianza y por la misma dirección.

Queremos maximizar esa cantidad, pero una dirección podría hacerse arbitrariamente grande si no fijáramos su longitud. Por eso imponemos que tenga norma uno. La condición de máximo, obtenida con un multiplicador de Lagrange, conduce a una ecuación de valores propios. La primera componente principal es la dirección propia asociada al mayor valor propio.

Ahora la diagonal inclinada deja de ser una elección visual: es la dirección que maximiza la varianza proyectada bajo la restricción de longitud unitaria.

**Dirección visual**

Animar el vector unitario sobre la elipse de covarianza. Mostrar la longitud de las proyecciones cambiar al girar la dirección. Solo después introducir el problema `max wᵀ S w` sujeto a `wᵀw=1`, y revelar la condición `S w = λ w`. El multiplicador debe surgir de la restricción geométrica, no aparecer como fórmula aislada.

## Escena 5 — La dirección principal y lo que conserva

**Narración**

En la muestra sintética reproducible del cuaderno, la primera componente explica aproximadamente el noventa y tres por ciento de la varianza total; la segunda explica el siete por ciento restante. Al proyectar sobre la primera dirección, conservamos la mayor parte de la variación medida en esta muestra.

Pero reducir dos coordenadas a una no es gratis. Los puntos dejan de ser idénticos a los originales: perdemos la componente perpendicular. La proporción de varianza explicada resume cuánta dispersión se conserva, mientras que el error de reconstrucción mide cuánto nos alejamos al reconstruir los puntos desde la dimensión reducida.

**Dirección visual**

Mostrar la nube real del experimento semillado, su eje principal y las proyecciones sobre esa recta. Reconstruir cada punto como su proyección; los segmentos perpendiculares revelan la información perdida. Presentar 93.04 % de varianza explicada y error relativo de reconstrucción de rango uno ≈0.2638, aclarando que no son la misma magnitud.

## Escena 6 — La SVD llega a la misma dirección desde los datos

**Narración**

Hay otra ruta para obtener las componentes. En lugar de formar primero la matriz de covarianza y diagonalizarla, podemos aplicar la descomposición en valores singulares a la matriz de datos ya centrada.

Los vectores singulares derechos dan las direcciones principales; los cuadrados de los valores singulares, divididos por el número apropiado de grados de libertad, se relacionan con los valores propios de la covarianza. Esta conexión no es una coincidencia: la matriz de covarianza se construye precisamente con el producto de la matriz centrada por su traspuesta.

Calcular la SVD directamente puede ser numéricamente preferible cuando formar la covarianza elevaría el número de condición al cuadrado. Diagonalización y SVD están relacionadas, pero no deben confundirse como si fueran la misma operación sobre cualquier matriz.

**Dirección visual**

Dividir la pantalla en dos rutas: `S = Xcᵀ Xc/(m−1)` seguido de diagonalización; y `Xc = U Σ Vᵀ` seguido de vectores singulares derechos. Ambas rutas deben converger visualmente en la misma primera dirección, salvo el signo arbitrario del vector. La animación debe indicar que la equivalencia es entre PCA y la SVD de la matriz centrada.

## Escena 7 — Centrar no es lo mismo que estandarizar

**Narración**

¿Qué ocurre si las variables están en escalas muy distintas? Centrar elimina la media; estandarizar también divide cada variable por su desviación estándar. Esto puede ser apropiado si las unidades son arbitrarias o si queremos dar peso comparable a cada característica. Pero puede ser incorrecto si las escalas contienen información física importante.

En el mismo experimento, la primera componente explica alrededor del noventa y tres por ciento al trabajar con las variables centradas; después de estandarizar, la proporción cambia ligeramente y la dirección pasa a ponderar por igual las escalas. No existe una opción universalmente correcta: debemos justificar qué geometría queremos analizar.

**Dirección visual**

Mostrar lado a lado la nube centrada y la nube estandarizada, con escalas explícitas. En el conjunto del cuaderno, los valores propios de la covarianza son aproximadamente 3.3194 y 0.2483; las proporciones, 93.04 % y 6.96 %. Para la matriz de correlación, las proporciones son aproximadamente 92.53 % y 7.47 %. Aclarar que la comparación es para esta muestra concreta.

## Escena 8 — Una componente no es una explicación causal

**Narración**

PCA organiza la variabilidad; no descubre por sí sola las causas. Hasta ahora trabajamos con una muestra sintética de ciento ochenta observaciones y dos variables para construir la geometría de las componentes principales.

Ahora pasamos a un **segundo conjunto de datos, independiente del primero**, con doscientas cuarenta observaciones y cuatro variables. Aquí el objetivo ya no es dibujar una elipse: es evaluar una reducción de dimensión sin filtrar información del conjunto reservado. Primero dividimos los datos; después ajustamos centrado, escalamiento y PCA solo con entrenamiento, y aplicamos esa transformación a validación y prueba.

La distancia de Mahalanobis mide qué tan lejos está una observación considerando las escalas y correlaciones. Un umbral basado en chi-cuadrado es solo aproximado bajo normalidad multivariada y una covarianza suficientemente bien estimada. Una componente principal sigue siendo una dirección de variación, no una causa.

**Dirección visual**

Hacer una transición de experimento explícita: retirar el plano 2D y mostrar la tarjeta «Nuevo conjunto: 240×4; rng=120». No reutilizar los puntos, las medias ni los valores propios del conjunto 180×2. Presentar partición 144/48/48 (random_state=12), pipeline ajustado solo en entrenamiento, proyección a dos componentes y evaluación posterior. En Mahalanobis, mostrar elipsoides y una nota visible: umbral χ² solo aproximado bajo normalidad multivariada y estimación fiable de covarianza.

## Notas de fidelidad y límites

- El experimento de Cuaderno 11 usa `rng=np.random.default_rng(14)`, media `[1,-1]`, covarianza generadora `[[2.5,1.6],[1.6,1.4]]`, muestra de 180 observaciones. Resultados de esta realización: media muestral ≈[0.88947,−1.02615]; covarianza muestral `[[2.23209,1.46869],[1.46869,1.33567]]`; correlación ≈0.85060; valores propios ≈[3.31944,0.24832]; varianza explicada ≈[0.93040,0.06960]; dirección PC1 ≈[−0.80371,−0.59503] (el signo global es arbitrario); error relativo Frobenius de rango uno ≈0.26382.
- Para la matriz estandarizada/correlación, las proporciones son aproximadamente 0.92530 y 0.07470. La estandarización cambia el problema; no debe aplicarse automáticamente.
- El experimento de validación del cuaderno usa `rng=120`, 240×4, partición 144/48/48 con `random_state=12`, `StandardScaler` y PCA de dos componentes ajustados solo con entrenamiento. Las proporciones de varianza explicada en entrenamiento son aproximadamente [0.38926,0.27236], acumulado 0.66162.
- PCA explica varianza lineal, no causalidad ni importancia física. El signo de los vectores propios/singulares es arbitrario; si hay valores propios repetidos, la base dentro del subespacio puede no ser única.
- La distancia de Mahalanobis requiere covarianza invertible o pseudoinversa/regularización. La referencia a umbral χ² solo es aproximada bajo normalidad multivariada y parámetros estimados adecuadamente.
- En validación, todos los pasos aprendidos (imputación, centrado, escalado, PCA) se ajustan únicamente en entrenamiento.
- El conjunto es sintético y reproducible; el laboratorio vigente es una plantilla `TODO`, no un dataset real institucional.
