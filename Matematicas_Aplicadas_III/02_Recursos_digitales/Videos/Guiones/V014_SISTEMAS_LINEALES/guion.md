# V014 — Cuando una solución no merece confianza

**Curso:** Matemáticas Aplicadas III · **Unidad:** 1  
**ID curricular:** `VID-MAIII-U1-01`  
**Bloque:** sistemas lineales, rango, solución y sensibilidad  
**Locución estimada:** 847 palabras; 5.84 min a 145 palabras/min; aproximadamente 6.25 min con 7 % de pausas. No incluye retenciones visuales y no equivale a duración final del video.
**Material de referencia:** Cuaderno 1; Laboratorio 1; `simulador_condicionamiento.html`; Entrega 1.  
**Estado:** guion escrito; no hay voz, animatic ni render.

## Pregunta narrativa

¿Cómo puede un sistema producir un residuo prácticamente cero y, aun así, entregar una solución que se aleja de la verdadera? El episodio sigue una misma idea: resolver no equivale todavía a confiar.

## Escena 1 — La respuesta parece perfecta

**Narración**

Tres sensores reciben mezclas de tres señales desconocidas. No vemos directamente las señales originales: solo observamos tres lecturas, una por sensor. El modelo nos dice cómo se combinan. Si conocemos esa combinación, podemos intentar reconstruir lo que entró.

La computadora entrega tres números. Los sustituimos en el modelo, y las lecturas se reproducen casi exactamente. El residuo es diminuto. Parece que el problema está resuelto.

Pero hay una pregunta más incómoda: ¿eso demuestra que recuperamos bien las señales originales? Antes de responder, quédate con esta diferencia. Una solución puede reproducir los datos y, sin embargo, ser muy sensible a pequeñas perturbaciones.

**Dirección visual**

Abrir con tres señales de entrada ocultas que se mezclan en tres canales. No representar sensores reales ni unidades físicas: es un modelo esquemático. Aparecen las tres lecturas y una solución calculada; el residuo se contrae hasta verse casi nulo. Congelar antes de revelar la pregunta. Mantener los mismos tres canales durante las escenas 2–4.

## Escena 2 — Del sistema directo al problema inverso

**Narración**

En el sentido directo, la operación es sencilla: tomamos un vector de entrada, lo transformamos mediante una matriz y obtenemos un vector de salida. En símbolos, la relación es A por x igual a b.

La matriz describe cómo se mezclan las componentes. El vector x contiene lo que queremos conocer y b reúne las observaciones. El problema inverso recorre el camino al revés: a partir de b y del modelo A, buscamos x.

La dificultad no está solamente en hacer las cuentas. Primero debemos preguntar si existe una solución, si es única y si los datos permiten determinarla de manera estable. Son tres preguntas diferentes.

**Dirección visual**

Mostrar el flujo x → A → b y luego invertir la cámara o la dirección de las flechas para plantear la reconstrucción. Separar las etiquetas «existencia», «unicidad» y «sensibilidad» en tres preguntas, no como una lista decorativa. La matriz permanece como objeto central.

## Escena 3 — Un pivote que obliga a cambiar de fila

**Narración**

Dejemos por un momento el esquema de los tres sensores. Ahora usamos un ejemplo numérico independiente del Cuaderno 1. La matriz tiene tres filas y tres columnas, y su primera entrada es cero. Si empezáramos la eliminación dividiendo por ese elemento, nos detendríamos antes de comenzar.

Pero el sistema sí tiene solución. Al intercambiar filas, aparece un pivote útil. La factorización PLU registra ese intercambio y separa el cálculo en dos sistemas triangulares: primero resolvemos hacia adelante y después hacia atrás.

En este ejemplo, el vector original es uno, dos y menos uno; las observaciones resultan tres, tres y uno. La sustitución confirma la solución. No necesitamos calcular la inversa explícita: resolvemos el sistema utilizando la estructura de la matriz.

**Dirección visual**

TRANSICIÓN 1 — rotular brevemente «Ejemplo numérico del Cuaderno 1; no es la matriz del esquema de sensores». Sustituir el flujo conceptual por la matriz exacta A=[[0,2,1],[1,1,0],[2,0,1]], x=[1,2,−1], b=[3,3,1]. Animar intercambio de filas, pivoteo y factorización A=P L U. Mantener la convención de SciPy `A=P@L@U`. Después de mostrar la sustitución, congelar el ejemplo y preparar el salto a rango.

## Escena 4 — ¿Hay solución, una sola o muchas?

**Narración**

El número de ecuaciones y el número de incógnitas dan pistas, pero no deciden por sí solos la compatibilidad. Un sistema con más ecuaciones que incógnitas puede tener solución exacta; uno con menos ecuaciones puede ser incompatible. Lo decisivo es la relación entre las columnas, el rango y el vector observado.

El rango cuenta cuántas direcciones independientes aporta la matriz. Si faltan direcciones, distintas entradas pueden producir la misma salida, o puede que una salida ni siquiera pertenezca al espacio que la matriz puede generar.

Por eso la forma escalonada y los pivotes no son solo un procedimiento: revelan qué información está disponible y qué parte del problema no puede determinarse.

**Dirección visual**

Comparar una imagen columna completa con una imagen de rango reducido: una salida queda dentro del espacio generado y otra fuera. No mostrar «m > n = incompatible» ni «m < n = infinitas soluciones» como reglas automáticas. La animación debe vincular rango con direcciones independientes.

## Escena 5 — Hilbert: otro sistema, otra pregunta

**Narración**

Ahora cambiamos de ejemplo una segunda vez. Dejamos atrás el sistema pequeño del cuaderno y construimos deliberadamente una matriz de Hilbert de orden doce. No representa los sensores de la apertura: es una prueba numérica diseñada para estudiar sensibilidad.

Generamos las observaciones desde un vector conocido cuyas doce componentes valen uno. La computadora devuelve un residuo relativo cercano a una diez elevado a menos dieciséis. Parece una respuesta perfecta. Sin embargo, la solución calculada se aparta de la verdadera en alrededor de un trece por ciento.

No es una contradicción. El residuo mide qué tan bien la solución calculada satisface las ecuaciones. El error hacia delante mide qué tan cerca está de la solución verdadera. Cuando la matriz está muy mal condicionada, ambas cantidades pueden contar historias muy distintas.

**Dirección visual**

TRANSICIÓN 2 — mostrar un rótulo de capítulo «Caso numérico deliberadamente mal condicionado: Hilbert 12». No transformar visualmente la matriz 3×3 anterior en Hilbert 12 como si fuera el mismo sistema; hacer un corte de experimento. Mostrar x_true=1₁₂, b=H₁₂x_true. Dos indicadores independientes: residuo relativo ≈1.15×10⁻¹⁶ y error relativo hacia delante ≈0.12894; κ₂(H₁₂)≈1.64×10¹⁶. Etiquetar los valores como resultados de doble precisión y ejemplo numérico.

## Escena 6 — Qué significa estar mal condicionado

**Narración**

El número de condición resume cuánto puede amplificarse una perturbación relativa, en el peor caso, al resolver el problema. No es el error de esta ejecución ni una predicción exacta para cualquier perturbación; es una medida de sensibilidad del problema.

En el simulador puedes acercar dos columnas de una matriz hasta que casi apunten en la misma dirección. Cuando eso ocurre, distinguir sus contribuciones se vuelve difícil. Una pequeña variación en los datos puede provocar un cambio mucho mayor en la solución.

El método numérico importa, pero no puede fabricar información que el problema no contiene. Una factorización estable ayuda a calcular mejor; no transforma un problema intrínsecamente sensible en uno bien condicionado.

**Dirección visual**

Conectar la escena de Hilbert con el control ε del simulador: dos columnas casi alineadas, una perturbación δ en el vector b y el cambio de solución. Usar escala logarítmica para comparar órdenes de magnitud. La animación no debe sugerir que el número de condición es igual al error observado.

## Escena 7 — Tres diagnósticos, tres preguntas

**Narración**

Antes de confiar en una solución, conviene separar tres diagnósticos. El rango pregunta si hay información suficiente para determinar las incógnitas. El residuo pregunta qué tan bien la solución reproduce las ecuaciones observadas. El condicionamiento pregunta cuánto puede cambiar la solución si cambian ligeramente los datos.

Ninguno sustituye a los otros. Un residuo pequeño no demuestra que la solución sea precisa; una matriz invertible no garantiza que invertirla sea numéricamente seguro; y un número de condición alto no significa que toda ejecución vaya a fallar de la misma manera.

Resolver un sistema es el comienzo del análisis, no su conclusión.

**Dirección visual**

Tres paneles coordinados con una misma solución: rango, residuo y κ. Mostrar una pregunta concreta en cada panel. Evitar un tablero cargado de fórmulas; la voz introduce cada diagnóstico antes de que aparezca su expresión.

## Escena 8 — De la solución a la confianza

**Narración**

En el Laboratorio 1 no basta con pulsar un botón y copiar una respuesta. Tendrás que modificar una perturbación, observar cómo cambia la solución y explicar qué evidencia permite confiar —o no— en ella.

La próxima vez que un programa te entregue muchos decimales, no preguntes solamente si el residuo es pequeño. Pregunta también cuánta información había en el sistema y qué tan sensible es la respuesta.

**Dirección visual**

Regresar al modelo de tres señales de la apertura. La respuesta final aparece acompañada de los tres diagnósticos; no aparece una etiqueta binaria de «correcto/incorrecto». Cerrar con la pregunta transferible, dejando el simulador como invitación a explorar.

---

## Notas de fidelidad

- El sistema 3×3 es el ejemplo del Cuaderno 1. `b = [3, 3, 1]` se obtiene de la matriz y del vector verdadero indicados.
- El sistema de Hilbert de orden 12 usa `x_real = ones(12)`. En doble precisión se obtiene κ₂ ≈ 1.6426×10¹⁶, residuo relativo ≈ 1.1461×10⁻¹⁶ y error relativo ≈ 0.12894. Las cifras pueden variar levemente por biblioteca/plataforma.
- La matriz de Hilbert es un ejemplo de condicionamiento, no una aplicación física.
- La factorización sigue la convención `A = P @ L @ U` de `scipy.linalg.lu`.
- No afirmar que el número de ecuaciones determina compatibilidad por sí solo.
