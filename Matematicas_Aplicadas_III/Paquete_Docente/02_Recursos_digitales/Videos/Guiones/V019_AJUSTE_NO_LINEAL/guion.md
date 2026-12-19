# V019 — Una curva puede ajustarse y aun así no contar toda la historia

**Curso:** Matemáticas Aplicadas III · **Unidad:** 3  
**ID curricular:** `VID-MAIII-U3-02`  
**Locución estimada:** 913 palabras; 6.30 min a 145 palabras/min; aproximadamente 6.74 min con 7 % de pausas. No incluye retenciones visuales y no equivale a duración final del video.
**Bloque:** mínimos cuadrados no lineales, Jacobiano de residuos, Gauss–Newton, Levenberg–Marquardt, identificabilidad y diagnóstico  
**Material:** Cuaderno 10; Laboratorio 3 (plantilla, actividad de ajuste por concretar); Entrega 6. No se identifica un simulador específico para Gauss–Newton, Levenberg–Marquardt o identificabilidad; el simulador PCA corresponde exclusivamente a V020.  
**Estado:** guion escrito; sin voz, animatic ni render.

## Pregunta narrativa

¿Cómo puede un modelo seguir de cerca cinco observaciones y, aun así, determinar unos parámetros mejor que otros? El episodio sigue un ajuste exponencial desde un paso numérico que se excede hasta el diagnóstico de qué información contienen realmente los datos.

## Escena 1 — Cinco observaciones, tres parámetros

**Narración**

En mínimos cuadrados lineales ya vimos una geometría: el vector observado se proyecta sobre el espacio de modelos y el residuo queda perpendicular. Ahora la pregunta cambia. ¿Qué hacemos cuando los parámetros ya no aparecen linealmente en el modelo?

El Cuaderno 10 comienza con cinco observaciones de una respuesta que decae. Queremos describirlas con una amplitud, una tasa y un nivel de fondo. Es el **Experimento A: cinco observaciones**, que usaremos para estudiar ajuste e identificabilidad.

Una curva puede pasar muy cerca de los puntos y, aun así, dejar dudas sobre cuánto conocemos cada parámetro. ¿Cómo distinguimos un buen ajuste de una identificación precisa?

**Dirección visual**

Mostrar rótulo persistente «Experimento A · 5 observaciones» junto a t=[0,1,2,3,4] y y=[5.0,3.1,2.0,1.3,0.9]. No mostrar el experimento de 35 puntos todavía. La primera transición conecta con V016: el problema lineal se proyectaba sobre un espacio fijo; aquí el espacio tangente/Jacobiano depende del parámetro actual.

## Escena 2 — El modelo y sus parámetros

**Narración**

El cuaderno utiliza un modelo de decaimiento con nivel de fondo: una amplitud inicial multiplicada por una exponencial, más una constante. La amplitud controla cuánto puede caer la respuesta; la tasa de decaimiento controla la rapidez; y el nivel de fondo fija la asíntota a la que se aproxima.

La dificultad es que los parámetros aparecen dentro de la exponencial y no de forma lineal. No basta con resolver una ecuación lineal para cada uno. Debemos buscar una combinación de parámetros que haga pequeños los residuos: las diferencias entre lo que predice el modelo y lo que observamos.

La función objetivo suma los cuadrados de esos residuos. El factor de un medio se introduce por comodidad al derivar; no cambia el punto que minimiza el ajuste.

**Dirección visual**

Construir la curva desde tres controles conceptuales: amplitud, tasa y fondo. Mostrar que cambiar `a`, `k` o `c` altera partes diferentes de la curva. Después marcar cada observación con un segmento vertical hasta la curva: esos segmentos son los residuos. Introducir la función objetivo solo después de que el espectador vea las distancias que se quieren reducir.

## Escena 3 — La curva local se puede aproximar por una recta

**Narración**

Aunque el modelo completo sea no lineal, cerca de una elección actual de parámetros podemos aproximar cómo cambian los residuos mediante una expresión lineal. El Jacobiano reúne las sensibilidades: cada columna describe cómo varían los residuos cuando perturbamos uno de los parámetros.

La idea de Gauss–Newton nace aquí. En vez de resolver de una vez el problema no lineal, construimos un problema lineal local y calculamos un paso que reduzca los residuos aproximados. Después actualizamos los parámetros, volvemos a evaluar el modelo y repetimos.

No estamos reemplazando la curva exponencial por una recta para siempre. Estamos usando una recta como mapa local para decidir el siguiente movimiento.

**Dirección visual**

En el espacio de parámetros, no en el plano tiempo-respuesta, mostrar el punto actual y un pequeño plano tangente a la función de residuos. En paralelo, mostrar la curva exponencial que cambia al mover el punto. La linealización debe aparecer como una aproximación local que pierde fidelidad al alejarse, no como una identidad global.

## Escena 4 — Experimento B: cuando el paso de Gauss–Newton se excede

**Narración**

Ahora cambiamos de experimento para estudiar el comportamiento de un paso numérico. El **Experimento B** contiene treinta y cinco observaciones sintéticas, generadas con una semilla fija y una curva exponencial conocida. Partimos de una estimación inicial deliberadamente alejada.

Gauss–Newton construye un paso con el Jacobiano en el punto actual. En esta realización, el paso completo es demasiado agresivo: el costo pasa de aproximadamente cuatro coma cincuenta y nueve a más de cincuenta y dos.

No significa que Gauss–Newton siempre empeore el ajuste. Significa que una aproximación local no garantiza que un paso grande mejore la función no lineal real. Debemos evaluar el resultado después de movernos.

**Dirección visual**

Corte visual inequívoco y rótulo «Experimento B · 35 observaciones sintéticas · rng=13». No conservar los cinco puntos del Experimento A en el mismo gráfico. Mostrar t=linspace(0,4,35), generador `2.4e^(−0.75t)+0.35+ruido`, σ=0.04 y p₀=[1.2,0.25,0.1]. Animar el paso GN completo sobre la función objetivo real; indicadores 4.58812→52.9201. Aclarar que es un paso inicial concreto, no la convergencia final ni un comportamiento universal.

## Escena 5 — El mismo Experimento B, ahora con amortiguamiento

**Narración**

Con los mismos treinta y cinco puntos y el mismo punto inicial, Levenberg–Marquardt amortigua el desplazamiento. Añade un término que penaliza pasos demasiado grandes y adapta su intensidad según el acuerdo entre la predicción local y la reducción real del costo.

En esta realización, un paso con mu igual a cero coma uno reduce el costo de cuatro coma cincuenta y nueve a dos coma setenta y cuatro; con mu igual a uno, baja a aproximadamente cero coma cincuenta y cuatro. No significa que aumentar mu siempre mejore el resultado. El parámetro controla el compromiso entre un paso parecido a Gauss–Newton y uno más conservador.

**Dirección visual**

Mantener exactamente la escena/dataset del Experimento B; rotular «mismos 35 puntos y mismo p₀». Volver al mismo estado inicial antes de cada trayectoria; mostrar GN completo y LM con μ=0.1 y μ=1. Evaluar cada punto posterior en la función no lineal real. Costo inicial 4.58812; GN 52.9201; LM μ=0.1 → 2.74403; μ=1 → 0.54453. No dibujar un gradiente de μ monótono ni sugerir que el mayor amortiguamiento sea siempre superior.

## Escena 6 — Volvemos al Experimento A: ajustar no es identificar

**Narración**

Regresemos ahora al **Experimento A**, las cinco observaciones originales del cuaderno. El ajuste encuentra una amplitud aproximada de cuatro coma setenta, una tasa de cero coma cincuenta y uno y un fondo de cero coma veintinueve. El residuo es pequeño.

Pero la matriz Jacobiana permite una pregunta distinta: ¿los datos distinguen con claridad el efecto de cada parámetro? Si dos columnas del Jacobiano se parecen, cambiar un parámetro puede compensarse cambiando otro. Varias combinaciones producen curvas casi indistinguibles dentro del intervalo observado.

La SVD del Jacobiano revela esas direcciones de sensibilidad desigual. En este ejemplo, el cociente entre el mayor y el menor valor singular es aproximadamente veinte coma nueve: hay una dirección menos sensible que las demás, pero este número no demuestra una falta extrema de identificabilidad. El ajuste puede ser bueno sin que todos los parámetros estén determinados con la misma precisión.

**Dirección visual**

Regresar explícitamente al rótulo «Experimento A · 5 observaciones». No conservar la curva/costo de B en pantalla. Mostrar ajuste [4.702738,0.512038,0.294305], norma residual≈0.0221368 y valores singulares del Jacobiano [6.247545,1.373571,0.299021]. Señalar que esta condición local ≈20.89 depende de parametrización y escala; interpretarla como sensibilidad desigual moderada, no como falta extrema de identificabilidad. Comparar dos curvas cercanas solo si se generan con parámetros efectivamente calculados; no inventar intervalos de confianza.

## Escena 7 — Los residuos todavía tienen algo que decir

**Narración**

Un número pequeño de error no basta para declarar que el modelo describe bien el fenómeno. Si los residuos dibujan una tendencia, una oscilación o una estructura, quizá la forma exponencial sea insuficiente. Si aparece un valor atípico, el cuadrado puede darle una influencia desproporcionada; una pérdida robusta, como Huber, puede reducir esa influencia, pero solo cuando existe una razón para tratarlo como contaminación de medición.

También debemos revisar escalas, restricciones, punto inicial y criterios de terminación. En SciPy, Levenberg–Marquardt clásico no admite cotas y solo utiliza pérdida lineal; el método de región de confianza `trf` sí admite cotas y pérdidas robustas como Huber. No son nombres distintos para el mismo algoritmo ni se pueden intercambiar sin mirar las restricciones y la función de pérdida del problema.

**Dirección visual**

Mostrar tres paneles coordinados: curva y observaciones; residuos frente al tiempo; singular values del Jacobiano. Introducir un punto atípico solo como escenario conceptual rotulado, sin asignar cifras que no estén calculadas. Mostrar una comparación breve de residuos cuadrados y Huber, dejando claro que robustez no significa eliminar datos incómodos.

## Escena 8 — La respuesta debe incluir sus límites

**Narración**

El ajuste termina con una curva y unos parámetros, pero el análisis no termina ahí. Debemos informar el modelo, los datos utilizados, la inicialización, las restricciones, los residuos, el diagnóstico del Jacobiano y el criterio de validación.

Si los datos solo cubren una ventana corta, no debemos confiar automáticamente en la curva fuera de ella. Extrapolar una exponencial puede producir una historia convincente y equivocada. La pregunta final no es solamente qué parámetros encontró el algoritmo, sino qué parte de esos parámetros está realmente respaldada por las observaciones.

**Dirección visual**

Regresar a los puntos iniciales. Extender la curva hacia una región fuera del intervalo observado y desaturarla; la zona medida permanece destacada. Cerrar con una ficha de diagnóstico: ajuste, residuos, Jacobiano, restricciones y validación. La extrapolación debe aparecer como advertencia, no como predicción validada.

---

## Notas de fidelidad y límites

- El modelo es `h(t;a,k,c)=a exp(-k t)+c`; los parámetros representan amplitud, tasa de decaimiento y fondo. No asignar unidades físicas porque el cuaderno no fija unidades.
- El experimento de 35 puntos usa `rng=13`, `t=linspace(0,4,35)`, `ytrue=2.4 exp(-0.75 t)+0.35`, ruido normal `0.04`, punto inicial `[1.2,0.25,0.1]`. Un paso GN completo aumenta el costo desde 4.58812 hasta 52.9201. Pasos amortiguados: μ=0.1 da 2.74403 y μ=1 da 0.54453.
- El ejemplo de cinco observaciones usa `t=[0,1,2,3,4]`, `y=[5.0,3.1,2.0,1.3,0.9]`; ajuste `[a,k,c]≈[4.702738,0.512038,0.294305]`; norma residual ≈0.0221368; valores singulares de J ≈[6.247545,1.373571,0.299021]. La condición del Jacobiano ≈20.89 para este ajuste específico.
- No presentar el número de condición como medida universal de identificabilidad sin escalamiento y unidades comparables. Es un diagnóstico local y depende de parametrización y escalas.
- `method='lm'` en SciPy no admite cotas; `method='trf'` sí. Explicar la distinción si se muestran ambos.
- Huber/RANSAC son extensiones; no afirmar que corrigen un modelo mal especificado.
- Los datos son didácticos/sintéticos. El laboratorio activo contiene plantilla `TODO`; no afirmar que existe un conjunto experimental institucional concreto.
