# V027 — Ajustar parámetros no significa descubrir la verdad

**Curso:** Matemáticas Aplicadas IV · **Unidad:** U3  
**ID curricular estable:** `VID-MAIV-U3-03`  
**RA:** RA6  
**Bloque:** Calibración de modelos dinámicos: parámetros, sensibilidad y validación  
**Material:** Cuaderno 16: calibración, Jacobiano de residuos, identificabilidad, sensibilidad, incertidumbre y validación  
**Laboratorio:** Laboratorio 3 — Equilibrios no lineales y calibración  
**Colabs:** Colab 5 — Calibración dinámica; Proyecto integrado  
**Simulador:** simulador_calibracion_dinamica.html  
**Estado:** guion escrito; no hay voz, escena animada ni render en esta entrega.

## Pregunta narrativa

Si dos parámetros pueden producir trayectorias parecidas, ¿cómo sabemos si los datos realmente permiten distinguirlos?

## Propósito didáctico

Construir la calibración dinámica como problema inverso, explicar residuos, mínimos cuadrados no lineales, Jacobiano de sensibilidad, identificabilidad, entrenamiento/validación e incertidumbre sin vender el optimizador como garantía de verdad.

## Escena 1 — Tenemos trayectorias, pero no conocemos sus parámetros

**Narración**

Dos compartimentos intercambian una sustancia. En el primero, la cantidad disminuye porque transfiere parte al segundo. En el segundo, la cantidad aumenta por esa transferencia y disminuye por una pérdida propia. Podemos medir ambas cantidades a lo largo del tiempo, pero no conocemos las dos tasas que controlan el proceso. El problema ya no es simular hacia adelante: es reconstruir parámetros a partir de observaciones.

**Dirección visual para futura producción**

Dibujar dos compartimentos conectados por un flujo; una flecha sale de x1 hacia x2 y otra representa la pérdida desde x2. Aparecen puntos de observación temporales para ambos estados. Pregunta: “¿podemos recuperar las tasas a partir de estas curvas?”

**Qué debe comprenderse**

La calibración invierte el problema: las observaciones se conocen y los parámetros del modelo son desconocidos.

**Formulación/datos que se mostrarán**

`x1′=−k12 x1; x2′=k12 x1−k2 x2; X(0)=(1,0).`

## Escena 2 — Primero construimos el modelo dinámico

**Narración**

El primer compartimento sigue una caída exponencial porque pierde material a una tasa proporcional a su cantidad. El segundo recibe esa transferencia y a la vez pierde material a su propia tasa. Las constantes k doce y k dos no son números decorativos: representan mecanismos distintos. Si una medición observa solo el primer compartimento, ¿qué información podría decirnos sobre la pérdida del segundo? Todavía no ajustemos nada; primero veamos qué parámetros aparecen en cada ecuación.

**Dirección visual para futura producción**

Mostrar el sistema y señalar dónde aparece cada parámetro. Trazar x1(t) y x2(t) en paneles distintos. Usar los valores verdaderos del experimento sintético solo en un panel oculto, que se revela después. La forma de las curvas se genera integrando el modelo, no dibujándolas a mano.

**Qué debe comprenderse**

Los parámetros deben estar conectados con mecanismos distintos y con estados realmente observados.

**Formulación/datos que se mostrarán**

`k12=.45, k2=.18 como valores generadores del experimento sintético; no son mediciones reales.`

## Escena 3 — El optimizador compara observaciones y predicciones

**Narración**

Para cada par de parámetros, resolvemos el sistema y obtenemos una trayectoria predicha. En cada instante comparamos esa predicción con los datos observados; la diferencia es un residuo. Juntamos todos los residuos de ambos estados en un vector y buscamos los parámetros que minimizan la suma de sus cuadrados. Como el modelo depende de los parámetros de forma no lineal, usamos mínimos cuadrados no lineales.

**Dirección visual para futura producción**

Mostrar un punto observado y la predicción del modelo; aparece un segmento residual. Repetir en cada tiempo y en ambos compartimentos. Apilar los residuos como vector. Después mostrar la superficie de costo en el plano (k12,k2) y el punto mínimo; no confundir esa superficie de parámetros con el espacio de estados.

**Qué debe comprenderse**

La calibración minimiza una función de residuos; el mínimo numérico no demuestra que los parámetros sean únicos o identificables.

**Formulación/datos que se mostrarán**

`r_i(θ)=x_model(t_i;θ)−x_i^obs; min_θ ½||r(θ)||².`

## Escena 4 — La sensibilidad está en el Jacobiano de residuos

**Narración**

El Jacobiano describe cuánto cambia cada residuo cuando modificamos cada parámetro. Una columna corresponde a la sensibilidad frente a k doce; otra, frente a k dos. Si ambas columnas apuntan casi en la misma dirección, cambios distintos de parámetros pueden producir efectos parecidos en los datos. Los valores singulares del Jacobiano muestran qué combinaciones de parámetros quedan bien determinadas y cuáles son difíciles de distinguir.

**Dirección visual para futura producción**

En el espacio de residuos, mostrar dos columnas del Jacobiano. Primero separadas, luego casi paralelas. Animar una perturbación pequeña en k12 y otra en k2 y comparar cómo se mueven las predicciones. Introducir SVD del Jacobiano solo como diagnóstico geométrico, no como un índice universal de incertidumbre.

**Qué debe comprenderse**

La identificabilidad local depende de si los datos distinguen las direcciones de cambio de los parámetros.

**Formulación/datos que se mostrarán**

`J_r(θ)=∂r/∂θ; valores singulares y condición local.`

## Escena 5 — Un parámetro puede ser invisible si no observamos el estado adecuado

**Narración**

En este modelo hay una prueba clara. La ecuación del primer compartimento depende de k doce, pero no de k dos. Si solo medimos x uno, ningún ajuste podrá recuperar k dos a partir de esos datos: cambiarlo no modifica la trayectoria observada. El optimizador podría devolver un número, pero ese número no estaría determinado por la evidencia. Observar también el segundo compartimento aporta la información que falta.

**Dirección visual para futura producción**

Congelar x1(t) y cambiar k2 varias veces: la curva x1 no se mueve. Mostrar x2(t) sí cambia. En una matriz de sensibilidad, la columna de k2 para observaciones solo de x1 es cero. Este es un caso de no identificabilidad estructural respecto de ese diseño de observación, no solo de ruido grande.

**Qué debe comprenderse**

La identificabilidad exige que el parámetro afecte a las observaciones disponibles de manera distinguible.

**Formulación/datos que se mostrarán**

`Observando solo x1(t), ∂x1/∂k2=0; k2 no se identifica a partir de x1.`

## Escena 6 — La validación pregunta qué ocurre con datos que no ajustamos

**Narración**

El cuaderno genera cincuenta y una instancias temporales entre cero y diez, añade ruido reproducible a ambos estados y reserva cada quinta observación para validación. Los parámetros se estiman con los restantes. En esta realización, el ajuste recupera tasas cercanas a los valores generadores y los errores de entrenamiento y validación son del mismo orden. Eso es evidencia favorable, no una garantía de que el modelo sea verdadero.

**Dirección visual para futura producción**

Reproducir exactamente semilla 2026, 51 tiempos, ruido normal σ=.008 y máscara de validación `índice mod 5 = 0`. Mostrar los puntos de entrenamiento, los de validación y dos trayectorias ajustadas. Separar los residuos por estado. No llamar a esta validación “extrapolación futura”: los puntos están intercalados en el intervalo.

**Qué debe comprenderse**

Una partición reservada evalúa el ajuste fuera de los datos usados para calibrar, pero aquí no es una prueba temporal futura.

**Formulación/datos que se mostrarán**

`θ_true=(.45,.18); θ_hat≈(.49601,.18402); RMSE train≈.02043; valid≈.01797.`

## Escena 7 — Un ajuste pequeño todavía necesita incertidumbre y diagnóstico

**Narración**

El Jacobiano del ajuste tiene dos valores singulares claramente distintos, aunque en este ejemplo no son tan extremos como para justificar llamarlo severamente mal condicionado. La incertidumbre de los parámetros requiere supuestos sobre el ruido y el diseño experimental. También hay que inspeccionar residuos en el tiempo: si dejan una estructura sistemática, puede faltar un mecanismo en el modelo. Menor error no significa automáticamente mayor verdad.

**Dirección visual para futura producción**

Mostrar valores singulares aproximados 8.81 y 3.45, condición local 2.55. A continuación, dibujar dos patrones de residuos: ruido sin estructura y residuo con tendencia. Aclarar que la segunda figura es ilustrativa, no una salida medida del cuaderno.

**Qué debe comprenderse**

La calibración debe acompañarse de sensibilidad, residuos, hipótesis de ruido e incertidumbre.

**Formulación/datos que se mostrarán**

`singular values J≈(8.81,3.45); condición local≈2.55, particular de esta realización.`

## Escena 8 — Calibrar es contrastar el modelo con evidencia nueva

**Narración**

En el Laboratorio 3 y en el proyecto integrado, calibrarás modelos dinámicos y reservarás datos para comprobarlos. La pregunta final no es solo qué parámetros minimizan el costo. Es si los datos permiten identificarlos, si los residuos respaldan el modelo y si la predicción se mantiene en observaciones que no participaron en el ajuste. Un optimizador encuentra una solución al problema que escribimos; no decide si escribimos el problema correcto.

**Dirección visual para futura producción**

Cerrar con una secuencia: modelo→parámetros→simulación→residuos→Jacobiano→validación. La última imagen muestra la curva predicha y puntos reservados, con la pregunta “¿qué evidencia faltaría para confiar?”.

**Qué debe comprenderse**

La confianza en un modelo requiere estructura, identificabilidad, validación e interpretación de incertidumbre.

**Formulación/datos que se mostrarán**

`RA6; Laboratorio 3; Cuaderno 16; Colab 5; simulador_calibracion_dinamica.html.`

## Duración orientativa

Narración: **542 palabras**; locución continua aproximada de 3.74 min a 145 palabras/min. Con 7 % de pausas y retenciones, referencia aproximada: **4.00 min**. No equivale a duración de edición.
