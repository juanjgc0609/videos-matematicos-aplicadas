# V017 — Las direcciones que una matriz prefiere

**Curso:** Matemáticas Aplicadas III · **Unidad:** 2  
**ID curricular:** `VID-MAIII-U2-02` *(ID explícito en la matriz RA4; omitido del catálogo de videos)*  
**Bloque:** valores y vectores propios, diagonalización, formas cuadráticas, SVD y métodos espectrales  
**Locución estimada:** 882 palabras; 6.08 min a 145 palabras/min; aproximadamente 6.51 min con 7 % de pausas. No incluye retenciones visuales y no equivale a duración final del video.
**Material:** Cuadernos 6, 7 y 8; simulador `simulador_espectro_svd.html`; Entrega 5.

## Pregunta narrativa

Cuando una matriz transforma el espacio, ¿hay direcciones que permanecen alineadas? ¿Qué revelan esas direcciones sobre la dinámica de una transformación, la geometría de una forma cuadrática o la compresión de una imagen?

## Escena 1 — Una dirección que no cambia de rumbo

**Narración**

Dibuja un círculo y aplica una transformación lineal. En general, cada vector cambia de longitud y dirección. Pero hay algunas direcciones especiales: después de transformarse, siguen sobre la misma recta que antes.

No quedan necesariamente del mismo tamaño. Pueden crecer, encogerse o incluso invertir su sentido. Lo que conservan es la dirección como línea. Esas direcciones especiales permiten descubrir cómo actúa la matriz por dentro.

En lugar de mirar todas las flechas al mismo tiempo, vamos a buscar las pocas que cuentan la estructura de la transformación.

**Dirección visual**

Usar A=[[3,1],[1,2]] del Cuaderno 6. Transformar el círculo unitario en una elipse y mantener visibles los dos ejes propios. Rotular valores propios aproximados 1.382 y 3.618. La matriz es simétrica y definida positiva; no generalizar esta geometría a cualquier matriz.

## Escena 2 — Valores propios: modos que solo se escalan

**Narración**

La condición matemática es que A por un vector v sea igual a un número lambda por ese mismo vector. El vector no cambia de línea de acción; el número lambda indica cuánto se escala y con qué signo.

Para la matriz del ejemplo, aparecen dos direcciones ortogonales. Una se escala por aproximadamente uno coma tres ocho dos; la otra por tres coma seis uno ocho. Si repetimos la transformación, cada componente se multiplica una y otra vez por su valor propio. Una dirección puede dominar mientras la otra se vuelve relativamente pequeña.

Aquí aparece la idea de modo: una estructura que evoluciona con un factor propio cuando la matriz se aplica repetidamente.

**Dirección visual**

Mostrar `Av=λv` después de la intuición. Descomponer un vector inicial en los dos ejes propios y aplicar A sucesivamente. La escena debe mostrar el crecimiento relativo de los modos, no sugerir que cualquier vector sea un vector propio.

## Escena 3 — Diagonalizar es cambiar a coordenadas que desacoplan

**Narración**

Si una matriz tiene suficientes vectores propios linealmente independientes, podemos colocarlos como columnas de una matriz X. En esas coordenadas, la transformación queda representada por una matriz diagonal: cada componente se escala por separado.

Eso es diagonalizar. No hemos cambiado la transformación; hemos cambiado la manera de describirla para que sus direcciones independientes queden separadas.

Pero hay una advertencia. No toda matriz tiene suficientes vectores propios. El ejemplo más pequeño del cuaderno tiene un valor propio repetido, pero solo una dirección propia independiente. Su multiplicidad algebraica es dos y la geométrica es uno: no puede diagonalizarse.

**Dirección visual**

Animar la base original hacia la base propia y mostrar `A=XΛX⁻¹`. Después, introducir la matriz defectiva `[[0,1],[0,0]]`: dos raíces iguales del polinomio característico, una sola dirección propia. No representar la diagonalización como si siempre existiera.

## Escena 4 — Las formas cuadráticas también tienen ejes

**Narración**

Una forma cuadrática asigna un número a cada vector mediante x transpuesta A x, con A simétrica. Su superficie puede contener términos cruzados, como x por y, que hacen menos evidente su orientación.

El teorema espectral permite rotar las coordenadas hacia los ejes propios. En la nueva base, los términos cruzados desaparecen y la forma queda como una suma de cuadrados ponderados por los valores propios.

En el círculo unitario, el valor mínimo de esa forma es el menor valor propio y el máximo es el mayor. La matriz no solo tiene direcciones especiales: esas direcciones marcan los extremos geométricos de la forma.

**Dirección visual**

Mostrar una superficie inclinada con términos cruzados; rotar a ejes principales y revelar la forma canónica. En el círculo unitario, mover un punto y desplegar el valor de q(x); los extremos se alcanzan sobre los ejes propios. Mostrar los supuestos: matriz real simétrica y vector unitario.

## Escena 5 — Cuando entrada y salida no tienen la misma dimensión

**Narración**

Los valores propios necesitan una matriz cuadrada. Pero muchas transformaciones útiles llevan un espacio de una dimensión a otro: una imagen se representa como matriz, una tabla puede tener más filas que columnas y un conjunto de mediciones puede tener otra cantidad de salidas que de parámetros.

Para esas matrices generales tenemos la descomposición en valores singulares. Una matriz A puede escribirse como U por Sigma por V transpuesta. V organiza las direcciones de entrada, Sigma indica cuánto se estira cada dirección y U organiza las direcciones de salida.

La imagen geométrica es un círculo que se convierte en una elipse —o, en dimensiones mayores, en un elipsoide dentro del espacio de salida—. Las longitudes de sus ejes son los valores singulares.

**Dirección visual**

Usar el simulador 2×2 para alterar una matriz y observar el círculo unitario y su elipse transformada. Después pasar a una matriz rectangular esquemática. Separar los papeles de U, Sigma y V; no confundir valores singulares con valores propios de una matriz no simétrica.

## Escena 6 — Comprimir sin conservar todos los detalles

**Narración**

La SVD también permite aproximar una matriz por otra de rango menor. Si una imagen contiene patrones repetidos o estructura, parte de su información puede concentrarse en las primeras componentes singulares.

Al conservar solo las componentes más importantes, obtenemos una aproximación que usa menos información. Al aumentar el rango, la reconstrucción mejora y el error disminuye. No existe un número universal de componentes: depende de cuánto error podemos tolerar y de qué detalles son relevantes.

La misma idea sirve para entender factores latentes en una matriz de calificaciones, pero los datos faltantes requieren decisiones adicionales. Una aproximación matemática no debe confundirse con una recomendación real ni con una explicación causal.

**Dirección visual**

Mostrar la imagen sintética de baja estructura del Cuaderno 7 y sus reconstrucciones para rangos crecientes. En paralelo, una matriz pequeña de calificaciones centrada, con las celdas faltantes marcadas. Rotular la imputación cero como decisión didáctica específica del cuaderno, no como regla general de recomendación.

## Escena 7 — Aproximar el espectro sin perder de vista las hipótesis

**Narración**

Los discos de Gershgorin permiten localizar regiones donde deben estar los valores propios. El método de potencias busca una dirección dominante; una vez que tenemos una dirección aproximada, el cociente de Rayleigh ofrece una estimación del valor propio asociado. Para las matrices simétricas del ejemplo, esa estimación es real y queda entre los extremos espectrales.

Si buscamos un valor propio cercano a un número μ, pero sin tomar μ exactamente igual al valor propio, la iteración inversa con desplazamiento resuelve sistemas de la forma (A−μI)y=x y normaliza el resultado. Elegir μ cerca del valor buscado hace que la dirección asociada se amplifique, aunque el sistema debe seguir siendo resoluble. No hace falta formar la inversa explícita. La iteración QR, por su parte, aplica factorizaciones sucesivas: para la matriz simétrica del cuaderno, la forma tiende a ser diagonal; para una matriz real general, el objetivo es una forma de Schur real, que puede conservar bloques dos por dos.

Cada método tiene una pregunta y unas condiciones. Comprobamos el resultado con el residuo propio, no solo contando iteraciones.

**Dirección visual**

Tres actos visuales sin convertir la escena en un catálogo: (1) discos de Gershgorin encuadran el espectro; (2) una dirección de potencia se alinea con el modo dominante y el cociente de Rayleigh actualiza λ; luego una iteración inversa con desplazamiento muestra el solve `(A−μI)y=x` cerca del valor propio buscado; (3) QR sobre la tridiagonal simétrica del cuaderno converge a diagonal, mientras una tarjeta separada muestra que para matrices reales generales la forma de Schur puede ser cuasi triangular con bloques 2×2. Cerrar con `||Av−λv||`. No mostrar `A⁻¹` explícita ni prometer diagonalización universal.

## Escena 8 — De la estructura a la aplicación

**Narración**

En la Entrega 5 y en los cuadernos de la unidad vas a comparar diagonalización, valores singulares y aproximaciones de bajo rango. En el siguiente bloque, las mismas ideas espectrales volverán a aparecer con otra pregunta: ¿qué ocurre cuando queremos invertir una transformación que casi elimina ciertas direcciones?

Primero aprendimos a reconocer los modos de una matriz. Ahora veremos por qué esos modos pueden hacer que recuperar información sea un problema delicado.

**Dirección visual**

Cerrar con los valores singulares decrecientes de una matriz. Los mayores permanecen visibles; los pequeños se atenúan. La transición prepara el problema inverso de V018, sin adelantar la explicación de Tikhonov.

---

## Notas de fidelidad

- Para A=[[3,1],[1,2]], los valores propios son `(5±√5)/2 ≈ 1.381966, 3.618034`.
- La diagonalización general requiere n vectores propios linealmente independientes. El ejemplo `[[0,1],[0,0]]` tiene multiplicidad algebraica 2 y geométrica 1.
- El teorema espectral citado corresponde a matrices reales simétricas. Sus vectores propios pueden elegirse ortonormales.
- La SVD se aplica a matrices rectangulares y no debe confundirse con la diagonalización de una matriz cuadrada simétrica.
- Para la matriz tridiagonal simétrica del Cuaderno 8, los valores propios son aproximadamente 1.267949, 3 y 4.732051. Los discos de Gershgorin correspondientes tienen centros 4, 3 y 2, radios 1, 2 y 1. La diagonalización visual de QR corresponde a este caso simétrico. Para matrices reales generales, QR se relaciona con la forma de Schur real, no con una diagonalización garantizada.
- La escena 7 incorpora de forma conceptual el cociente de Rayleigh y la iteración inversa con desplazamiento del Cuaderno 8. No se prometen iteraciones ni cifras que no estén calculadas para un ejemplo específico.
- En compresión de imagen y recomendación, distinguir los datos sintéticos, la imputación y la interpretación; la SVD no descubre causalidad.
