# Conceptos visuales — V027 — Ajustar parámetros no significa descubrir la verdad

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas:

## E01
- **Ancla de voz:** Dos compartimentos intercambian una sustancia. En el primero, la cantidad disminuye porque transfiere parte al segundo. En el segu
- **Idea visual:** Dibujar dos compartimentos conectados por un flujo; una flecha sale de x1 hacia x2 y otra representa la pérdida desde x2. Aparecen puntos de observación temporales para ambos estados. Pregunta: “¿podemos recuperar las tasas a partir de estas curvas?”
- **Inferencia matemática:** La calibración invierte el problema: las observaciones se conocen y los parámetros del modelo son desconocidos.
- **Datos/fórmulas:** x1′=−k12 x1; x2′=k12 x1−k2 x2; X(0)=(1,0).

## E02
- **Ancla de voz:** El primer compartimento sigue una caída exponencial porque pierde material a una tasa proporcional a su cantidad. El segundo recib
- **Idea visual:** Mostrar el sistema y señalar dónde aparece cada parámetro. Trazar x1(t) y x2(t) en paneles distintos. Usar los valores verdaderos del experimento sintético solo en un panel oculto, que se revela después. La forma de las curvas se genera integrando el modelo, no dibujándolas a mano.
- **Inferencia matemática:** Los parámetros deben estar conectados con mecanismos distintos y con estados realmente observados.
- **Datos/fórmulas:** k12=.45, k2=.18 como valores generadores del experimento sintético; no son mediciones reales.

## E03
- **Ancla de voz:** Para cada par de parámetros, resolvemos el sistema y obtenemos una trayectoria predicha. En cada instante comparamos esa predicció
- **Idea visual:** Mostrar un punto observado y la predicción del modelo; aparece un segmento residual. Repetir en cada tiempo y en ambos compartimentos. Apilar los residuos como vector. Después mostrar la superficie de costo en el plano (k12,k2) y el punto mínimo; no confundir esa superficie de parámetros con el espacio de estados.
- **Inferencia matemática:** La calibración minimiza una función de residuos; el mínimo numérico no demuestra que los parámetros sean únicos o identificables.
- **Datos/fórmulas:** r_i(θ)=x_model(t_i;θ)−x_i^obs; min_θ ½||r(θ)||².

## E04
- **Ancla de voz:** El Jacobiano describe cuánto cambia cada residuo cuando modificamos cada parámetro. Una columna corresponde a la sensibilidad fren
- **Idea visual:** En el espacio de residuos, mostrar dos columnas del Jacobiano. Primero separadas, luego casi paralelas. Animar una perturbación pequeña en k12 y otra en k2 y comparar cómo se mueven las predicciones. Introducir SVD del Jacobiano solo como diagnóstico geométrico, no como un índice universal de incertidumbre.
- **Inferencia matemática:** La identificabilidad local depende de si los datos distinguen las direcciones de cambio de los parámetros.
- **Datos/fórmulas:** J_r(θ)=∂r/∂θ; valores singulares y condición local.

## E05
- **Ancla de voz:** En este modelo hay una prueba clara. La ecuación del primer compartimento depende de k doce, pero no de k dos. Si solo medimos x u
- **Idea visual:** Congelar x1(t) y cambiar k2 varias veces: la curva x1 no se mueve. Mostrar x2(t) sí cambia. En una matriz de sensibilidad, la columna de k2 para observaciones solo de x1 es cero. Este es un caso de no identificabilidad estructural respecto de ese diseño de observación, no solo de ruido grande.
- **Inferencia matemática:** La identificabilidad exige que el parámetro afecte a las observaciones disponibles de manera distinguible.
- **Datos/fórmulas:** Observando solo x1(t), ∂x1/∂k2=0; k2 no se identifica a partir de x1.

## E06
- **Ancla de voz:** El cuaderno genera cincuenta y una instancias temporales entre cero y diez, añade ruido reproducible a ambos estados y reserva cad
- **Idea visual:** Reproducir exactamente semilla 2026, 51 tiempos, ruido normal σ=.008 y máscara de validación `índice mod 5 = 0`. Mostrar los puntos de entrenamiento, los de validación y dos trayectorias ajustadas. Separar los residuos por estado. No llamar a esta validación “extrapolación futura”: los puntos están intercalados en el intervalo.
- **Inferencia matemática:** Una partición reservada evalúa el ajuste fuera de los datos usados para calibrar, pero aquí no es una prueba temporal futura.
- **Datos/fórmulas:** θ_true=(.45,.18); θ_hat≈(.49601,.18402); RMSE train≈.02043; valid≈.01797.

## E07
- **Ancla de voz:** El Jacobiano del ajuste tiene dos valores singulares claramente distintos, aunque en este ejemplo no son tan extremos como para ju
- **Idea visual:** Mostrar valores singulares aproximados 8.81 y 3.45, condición local 2.55. A continuación, dibujar dos patrones de residuos: ruido sin estructura y residuo con tendencia. Aclarar que la segunda figura es ilustrativa, no una salida medida del cuaderno.
- **Inferencia matemática:** La calibración debe acompañarse de sensibilidad, residuos, hipótesis de ruido e incertidumbre.
- **Datos/fórmulas:** singular values J≈(8.81,3.45); condición local≈2.55, particular de esta realización.

## E08
- **Ancla de voz:** En el Laboratorio 3 y en el proyecto integrado, calibrarás modelos dinámicos y reservarás datos para comprobarlos. La pregunta fin
- **Idea visual:** Cerrar con una secuencia: modelo→parámetros→simulación→residuos→Jacobiano→validación. La última imagen muestra la curva predicha y puntos reservados, con la pregunta “¿qué evidencia faltaría para confiar?”.
- **Inferencia matemática:** La confianza en un modelo requiere estructura, identificabilidad, validación e interpretación de incertidumbre.
- **Datos/fórmulas:** RA6; Laboratorio 3; Cuaderno 16; Entrega 5; simulador_calibracion_dinamica.html.

## Lenguaje técnico
- Manim para las representaciones matemáticas y cuantitativas.
- Motion graphics para esquemas, flujos, decisiones y objetos de contexto.
- Blender solo si el volumen 3D es necesario para comprender un fenómeno; no se usa como ambientación gratuita.
- No se han creado escenas ni animaciones en esta etapa.