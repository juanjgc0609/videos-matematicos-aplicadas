# V018 — Reconstruir lo que los datos ya no distinguen

**Curso:** Matemáticas Aplicadas III · **Unidad:** 3  
**ID curricular:** `VID-MAIII-U3-01`  
**Bloque:** problemas inversos, mal condicionamiento y regularización de Tikhonov  
**Locución estimada:** 884 palabras; 6.10 min a 145 palabras/min; aproximadamente 6.52 min con 7 % de pausas. No incluye retenciones visuales y no equivale a duración final del video.
**Material:** Cuaderno 9; Laboratorio 3; `simulador_regularizacion.html`; Entrega 6.

## Pregunta narrativa

Si el proceso de observación casi borra una parte de la información, ¿podemos recuperarla sin amplificar el ruido? La respuesta obliga a cambiar qué significa «mejor solución».

## Escena 1 — La inversión amplifica lo que apenas se midió

**Narración**

Imagina que dos componentes de una señal atraviesan un sistema. La primera sale casi intacta; la segunda queda reducida a una centésima de su tamaño. Después medimos la salida con un pequeño error.

Si queremos reconstruir la entrada, dividimos cada componente por el factor con que fue atenuada. En la dirección fuerte, el cálculo es inocuo. En la débil, el ruido también se divide por una centésima: se multiplica por cien.

La inversión ha recuperado una señal, pero también ha amplificado una perturbación. ¿Cómo distinguimos lo que realmente estaba en la entrada de lo que llegó por el ruido?

**Dirección visual**

Usar el sistema diagonal A=diag(1,0.01). Mostrar x verdadero [1,1], salida sin ruido [1,0.01] y salida observada [1,0.015] tras añadir ruido 0.005 en la componente débil. El ejemplo es sintético y determinista, no una medición física.

## Escena 2 — Qué hace inverso a un problema

**Narración**

En un problema directo conocemos el estado y predecimos lo que observaríamos. En uno inverso conocemos las observaciones e intentamos reconstruir el estado o la causa que las produjo.

En forma discreta, escribimos A por x aproximadamente igual a b. La matriz A representa el proceso de observación; x es lo desconocido; b son los datos; y el término de error reúne ruido y discrepancias del modelo.

Un problema está bien planteado si existe solución, es única y depende continuamente de los datos. Los problemas inversos pueden fallar en cualquiera de esas condiciones. Incluso cuando una solución única existe, puede ser tan sensible que pequeñas variaciones de b cambien mucho x.

**Dirección visual**

Mostrar el flujo estado → operador → observación y luego el intento de invertirlo. Separar las tres propiedades de Hadamard: existencia, unicidad y estabilidad respecto de los datos. Evitar afirmar que todo problema inverso es necesariamente imposible o inestable.

## Escena 3 — Los valores singulares revelan las direcciones débiles

**Narración**

La descomposición en valores singulares permite ver el problema por direcciones. Cada vector singular derecho representa una dirección de entrada; el valor singular correspondiente indica cuánto sobrevive al pasar por el operador.

Cuando un valor singular es grande, esa componente llega a la observación con fuerza. Cuando es pequeño, la información queda muy atenuada. Al invertir, dividiríamos por ese número pequeño y amplificaríamos también el ruido que haya caído en esa dirección.

En el ejemplo, los factores son uno y cero coma cero uno. La segunda dirección es cien veces más débil. Con una perturbación de cero coma cero cero cinco, la reconstrucción directa devuelve una segunda componente de uno coma cinco, aunque el valor verdadero era uno.

**Dirección visual**

Representar dos modos con barras de atenuación. Tras la inversión, amplificar solo la dirección débil y mostrar simultáneamente señal verdadera y perturbación. La animación debe distinguir atenuación física/modelada de ruido de medición.

## Escena 4 — La solución más pequeña no siempre es la más creíble

**Narración**

Si minimizamos únicamente el desacuerdo con los datos, la solución puede utilizar componentes enormes para explicar variaciones que en realidad son ruido. Necesitamos introducir una preferencia adicional: por ejemplo, evitar soluciones de norma demasiado grande o penalizar oscilaciones entre componentes vecinas.

La regularización de Tikhonov formaliza ese compromiso. Minimiza la suma de dos términos: el error de ajuste y una penalización sobre la solución. Un parámetro lambda controla cuánto pesa esa preferencia, y la matriz L define qué característica se penaliza.

Si L es la identidad, penalizamos la norma de x. Si L representa diferencias, penalizamos cambios entre componentes. La elección de L expresa una hipótesis sobre las soluciones que consideramos razonables.

**Dirección visual**

Construir una función objetivo con dos capas: fidelidad a los datos y penalización. Mostrar que L=I y una matriz de diferencias representan preferencias distintas. No presentar la regularización como una corrección neutral: introduce información previa.

## Escena 5 — Qué hace lambda a cada dirección

**Narración**

Para L igual a la identidad, cada componente singular queda multiplicada por un factor de filtrado: sigma dividido por sigma al cuadrado más lambda al cuadrado. Las direcciones bien observadas se conservan relativamente; las débiles se atenúan con mayor intensidad.

Volvamos al ejemplo. La solución sin regularizar reconstruye uno y uno coma cinco. Con lambda igual a cero coma cero cero cinco, la segunda componente baja a uno coma dos. Con lambda igual a cero coma cero dos, cae a cero coma tres.

Una regularización más fuerte reduce la norma de la solución, pero puede borrar parte de la señal verdadera. No existe un valor de lambda que sea mejor para todos los datos.

**Dirección visual**

Animar el control lambda y mantener tres curvas sincronizadas: solución, residuo y norma. Para el ejemplo del guion, mostrar `x̂=(1,1.5)` sin regularizar; con λ=0.005, `xλ≈(0.999975,1.2)`; con λ=0.02, `xλ≈(0.999600,0.3)`. No ocultar que el segundo caso ya está sobre-regularizado respecto del x verdadero sintético.

## Escena 6 — La curva L muestra el compromiso, no una respuesta automática

**Narración**

La pregunta ya no es solo qué valor reduce más el residuo. Un lambda pequeño deja pasar la amplificación en la dirección débil; uno grande puede suavizar tanto la solución que borra estructura verdadera.

Para visualizar el compromiso, construimos una curva L: para varios valores de lambda calculamos la norma del residuo y la norma de la solución regularizada. En este ejemplo didáctico usamos el mismo operador diagonal, el mismo vector observado y L igual a la identidad. Los puntos se generan con un cálculo reproducible propio para el video; no son una gráfica ya producida por el cuaderno.

El codo sugiere una región de compromiso, pero no elige lambda por sí solo. El principio de discrepancia necesita una estimación del ruido; la validación necesita datos reservados. Una decisión defendible declara el operador L, la malla de lambda, ambas normas y el criterio utilizado.

**Dirección visual**

La curva L se genera con el script `verificacion_numerica/generar_curva_l.py` y los datos `verificacion_numerica/curva_l.csv`. Usar L=I, A=diag(1,0.01), x_true=[1,1], ruido η=[0,0.005], b=[1,0.015] y nueve valores λ logarítmicos desde 10⁻⁴ hasta 1. Graficar en ejes log-log `||Axλ−b||₂` frente a `||xλ||₂`; animar el recorrido de puntos al aumentar λ y destacar visualmente el cambio de régimen. El codo se rotula como región orientativa, nunca como regla exacta. Separar en otro panel el principio de discrepancia y la validación; no atribuir la curva al output original del Cuaderno 9.

## Escena 7 — Sistemas grandes y gradiente conjugado

**Narración**

Cuando el sistema es muy grande y disperso, resolverlo mediante una factorización completa puede ser costoso. El cuaderno presenta el gradiente conjugado como extensión para matrices simétricas definidas positivas.

El método construye aproximaciones sucesivas utilizando direcciones conjugadas y puede resolver el sistema sin formar una inversa. Pero la condición de la matriz y las hipótesis importan: no debe aplicarse sin verificar que el operador cumple la estructura requerida.

El resultado también se comprueba con el residuo y el estado que reporta el algoritmo. Un mensaje de convergencia no sustituye la revisión de la tolerancia y del error relevante.

**Dirección visual**

Representar una cuadrática con contornos elípticos y la trayectoria del gradiente conjugado, con direcciones que evitan repetir trabajo. Rotularlo como extensión del cuaderno, no como parte central de Tikhonov ni como método universal para cualquier matriz.

## Escena 8 — Recuperar exige declarar qué estamos suponiendo

**Narración**

En el Laboratorio 3 explorarás cómo una pequeña dirección singular puede volver inestable una reconstrucción y cómo la regularización cambia el compromiso entre ajuste y estabilidad.

La solución regularizada no es simplemente «la verdadera». Es la solución que equilibra los datos con una hipótesis explícita. Para confiar en ella debemos decir qué penalizamos, cómo elegimos lambda y qué evidencia permite evaluar el resultado.

Reconstruir no consiste en invertir a ciegas. Consiste en reconocer qué información sobrevivió al proceso de observación y qué parte estamos incorporando como conocimiento previo.

**Dirección visual**

Regresar a los dos modos iniciales. Mostrar el modo débil atenuado, el ruido y la solución regularizada como tres capas distintas. Cerrar con los nombres de las decisiones: operador, penalización, lambda y criterio de selección.

---

## Notas de fidelidad

- Ejemplo sintético reproducible: `A=diag(1,0.01)`, `x_true=[1,1]`, `η=[0,0.005]`, `b=A x_true+η=[1,0.015]`. Inversión directa: `[1,1.5]`.
- Tikhonov con `L=I`: para λ=0.005, `xλ≈[0.999975,1.2]`; para λ=0.02, `xλ≈[0.999600,0.3]`.
- Mostrar residuo y error frente a la solución verdadera solo porque este ejemplo didáctico conoce x_true. En aplicaciones reales, x_true normalmente no está disponible.
- `L` y λ tienen significado de modelación; no presentarlos como botones arbitrarios.
- Curva L editorial reproducible (no salida ya implementada en el Cuaderno 9): `L=I`, `A=diag(1,0.01)`, `b=[1,0.015]`, `λ=logspace(-4,0,9)`. El archivo `verificacion_numerica/curva_l.csv` registra para cada λ las normas `||Axλ−b||₂` y `||xλ||₂`; el script que la genera permite regenerar la tabla. Los ejes de la curva se muestran log-log.
- Gradiente conjugado se limita a la extensión del Cuaderno 9 para matrices SPD. El control de `info`, tolerancia y residuo debe permanecer explícito.
