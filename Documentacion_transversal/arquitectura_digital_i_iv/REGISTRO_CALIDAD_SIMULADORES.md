# Registro de calidad de simuladores

Este registro conserva la evaluación por los nueve criterios de la rúbrica de reconstrucción. La primera ronda termina cuando cada criterio de cada simulador llega al menos a 4/5; la etiqueta de fase se mantiene en 4/5 hasta cubrir los 54. En la ronda siguiente se atienden las brechas registradas para llevar cada criterio a 5/5. La media de criterios se muestra como evidencia, pero no adelanta una herramienta a la fase cinco mientras tenga criterios por debajo de cinco. Las filas heredadas del CSV de triaje son estimaciones iniciales; las evaluaciones nuevas citan pruebas actuales.

## A3-C8 · Método de potencias y discos de Gershgorin

**Estado:** segunda ronda local completada; **5/5**.

| Criterio | Nota | Evidencia actual | Qué falta para 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Los retos reproducen dominancia negativa, componente dominante ausente y par complejo; los discos se recalculan con la matriz. | — |
| Corrección matemática | 5 | Pruebas de polinomio característico, Gershgorin real/complejo, normalización, residuo y parada en el núcleo; un caso con autovalores separados por 16 órdenes se coteja con una referencia mpmath de 60 dígitos. | — |
| Profundidad conceptual | 5 | Se contrastan dominancia por módulo, componente inicial y límites de Gershgorin. La guía aclara que la convergencia requiere módulo dominante único y proyección inicial no nula; distingue empate, matrices defectivas y qué sí/no garantiza Gershgorin. | — |
| Dinámica | 5 | Reproducción, pausa, paso, velocidad, reinicio, trayectoria y residuo por iteración. | — |
| Representaciones múltiples | 5 | Plano de estados, plano complejo con discos, expresión, métricas, tabla e historial semilog se derivan del mismo estado. | — |
| Tarea y retroalimentación | 5 | Los tres predicados se ejecutan contra el estado; feedback incorrecto distingue signo frente a módulo, componente dominante nula y par complejo; pistas graduadas. | — |
| Legibilidad | 5 | Canvas HiDPI, escalas y ejes identificados, leyendas y resúmenes dinámicos; inspección visual previa en escritorio y móvil confirmó lectura y ausencia de desbordamiento. | — |
| Robustez técnica | 5 | Sin dependencias externas; nueve autopruebas, controles en extremos, estados finitos, URL y construcción MyST. Autovalores reales calculados con fórmula estable y contrastados con referencia de alta precisión para escalas separadas. | — |
| Accesibilidad | 5 | Controles nativos, foco visible, avisos vivos, alternativas textuales para los tres canvas y movimiento reducido. Playwright recorrió 23 paradas de teclado en móvil sin errores ni overflow; la auditoría transversal valida los destinos de descripción. | — |

**Media revisada localmente:** 5,00/5. Ficha, harness, navegación por teclado y captura móvil revisados.

## A3-C12 · Circulación, flujo y teoremas integrales

**Estado:** segunda ronda local completada; **5/5**.

| Criterio | Nota | Evidencia actual | Qué falta para 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Los rangos separan giro, expansión, fuente vertical, orientación inversa y recorrido parcial/completo. Título, vistas y balances describen el mismo modelo. | — |
| Corrección matemática | 5 | Verificación independiente de rot F, div F, circulación, flujo plano y flujo del cilindro; nueve autopruebas, harness aprobado y dos casos mpmath persistidos a 50 dígitos comprobados contra la UI. | — |
| Profundidad conceptual | 5 | Distingue componente tangencial/normal y Green, Stokes y divergencia; incorpora hipótesis C¹, regularidad por tramos, orientabilidad, normal exterior y compatibilidad de orientación. | — |
| Dinámica | 5 | Reproducción, pausa, avance angular, acumulados, progreso en el borde y actualización de la cámara 3D. | — |
| Representaciones múltiples | 5 | Plano 2D, cilindro 3D, integrales acumuladas, tabla, ecuación y texto comparten el mismo estado. | — |
| Tarea y retroalimentación | 5 | Tres retos ejecutables con pistas graduales; los errores identifican el término que contradice la respuesta (circulación, flujo radial o flujo de tapas) y muestran su aporte numérico. El harness verifica aciertos y error radial. | — |
| Legibilidad | 5 | Ejes, marcas y relación x/y 1:1; leyendas con forma/color, HiDPI y cámara manipulable. Playwright comprobó 390 px de ancho sin overflow ni errores JS; captura inspeccionada confirma lectura de controles, vistas, tabla y resumen. | — |
| Robustez técnica | 5 | Sin CDN, modo único, cuadratura y costo medidos, pruebas de orientación, equivalencia, extremos, URL, cámara y reproducción. | — |
| Accesibilidad | 5 | Controles nativos, cámara por teclado, summaries dinámicos; el resumen 3D separa flujo lateral, tapa superior, tapa inferior y total. Harness confirma esos campos, estados revelados y movimiento reducido; auditoría estructural confirma descripciones enlazadas. | — |

**Media local revisada:** 5,00/5. Harness de nueve autopruebas, respuestas erróneas, estado compartible y animación; Playwright móvil sin overflow ni errores y captura inspeccionada.

## A1-C7 · Error, convergencia y estabilidad numérica

**Triaje inicial:** 2/5 heredado. **Primera ronda:** completa; puntuación independiente por criterio. La calificación de fase se mantiene en **4/5** hasta que todos los simuladores lleguen a este umbral.

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Bisección, Newton y Newton amortiguado resuelven la misma ecuación; bisección termina solo cuando su semilongitud certifica la tolerancia. | — |
| Corrección matemática | 5 | Error, error relativo y residuo diferenciados; orden empírico; derivada nula; intervalo y cota; referencia de √2. | — |
| Profundidad conceptual | 4 | Contrasta orden local, datos iniciales, garantía del intervalo, residuo y costo. | Añadir un segundo problema con raíz múltiple o no lineal para estudiar cómo cambian las hipótesis de convergencia. |
| Dinámica | 5 | Paso y reproducción sincronizan los tres métodos por iteración. | — |
| Representaciones múltiples | 5 | Error semilog, diagrama log–log, intervalo, fórmula, métricas y tabla usan los estados calculados. | — |
| Tarea y retroalimentación | 4 | Tres retos evaluados con predicados del modelo y pistas graduales. | Nombrar en el feedback incorrecto la predicción equivocada y la variable que la contradice. |
| Legibilidad | 4 | Ejes, pendientes de referencia, tolerancia, marcadores, resumen textual y diseño responsive. | Inspeccionar en navegador real el espacio de etiquetas y las escalas en pantallas pequeñas. |
| Robustez técnica | 5 | Harness headless: nueve autopruebas, cuatro controles, retos, reproducción, URL y cota certificada. | — |
| Accesibilidad | 4 | Controles nativos, foco visible, resumen textual dinámico, teclado y movimiento reducido. | Validar orden y avisos con lector de pantalla en un navegador real. |

**Media de criterios:** 4,56/5. **Fase de primera ronda:** 4/5 (cada criterio alcanza al menos 4). Las brechas de profundidad, feedback, inspección visual y lector de pantalla quedan registradas para la ronda de cinco.

## A4-C7 · Retratos de fase y clasificación traza–determinante

**Triaje inicial:** 2/5 heredado. **Primera ronda:** reconstrucción local, revisión independiente completa; nota de fase **4/5**.

### Auditoría del simulador anterior

- Usaba un motor compartido `data-mode` con dos controles y métricas genéricas; no mostraba matriz, autovalores ni plano traza–determinante.
- Clasificaba `det(A)=0` como nodo, aunque en esa frontera hay un autovalor cero y una recta de equilibrios.
- Agrupaba foco y centro, sin distinguir parte real no nula de autovalores imaginarios puros.
- Dependía de MathJax remoto.

### Evaluación independiente de la reconstrucción

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Clasificación y órbitas exactas corresponden a la familia; tres retos cubren fronteras principales y el estado anuncia cuando las trayectorias salen del marco visible. | — |
| Corrección matemática | 5 | Traza, determinante, discriminante, casos de frontera y `exp(At)` comprobados por revisión y autopruebas. | — |
| Profundidad conceptual | 4 | Relaciona `τ`, `δ`, `Δ`, autovalores, estabilidad y forma de órbita. | Comparar con una matriz adicional de distinta forma para discutir similitud y equivalencia de retratos. |
| Dinámica | 5 | Trayectorias exactas, avance temporal, reproducción, pausa y reinicio. | — |
| Representaciones múltiples | 5 | Retrato, plano traza–determinante, matriz, autovalores, estado e interpretación se actualizan juntos. | — |
| Tarea y retroalimentación | 5 | Tres retos sobre silla/frontera, centro/foco y raíz repetida; feedback erróneo identifica el papel de δ, τ o Δ según la inferencia. | — |
| Legibilidad | 5 | Canvas con marcas numéricas en fase y plano traza–determinante; Playwright a 390 px confirmó lectura y ausencia de overflow/errores. | — |
| Robustez técnica | 5 | Ocho autopruebas, incluyendo tres fronteras exactas y casi degeneradas; harness verifica trayectorias recortadas, controles extremos, retos y reproducción. | — |
| Accesibilidad | 5 | Controles nativos, foco visible, resúmenes descriptivos enlazados, y movimiento reducido. Playwright verificó nombres/roles/descripciones y 23 paradas por teclado en móvil sin error. | — |

**Media revisada:** 4,89/5. Queda en fase 4/5 por profundidad conceptual: solo muestra un representante matricial. Las mejoras de órbita, feedback, escala y fronteras sí pasan harness y navegador móvil.

**Brechas pendientes:** comparar otro representante matricial con los mismos invariantes espectrales y validar avisos/orden con lector de pantalla.

## A4-C6 · Sistemas diferenciales lineales de primer orden

**Triaje inicial:** 2/5 heredado. **Primera ronda:** reconstrucción local y revisión independiente completa; nota de fase **4/5**.

### Auditoría del simulador anterior

- Declaraba inestable el caso `Re(λ)=0` y el método de Euler hacía crecer artificialmente el radio en un centro.
- Deformaba las trayectorias por una escala 2,05:1; dos métricas eran genéricas.
- Repetía un script compartido con siete archivos y dependía de MathJax externo.

### Evaluación independiente de la reconstrucción

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | El modelo, solución, equilibrio y controles describen `X′=AX+b` para la familia declarada. | — |
| Corrección matemática | 5 | Solución exacta compleja, equilibrio afín, caso singular y residuo de la ecuación contrastados. | — |
| Profundidad conceptual | 4 | Separa acción homogénea, forzamiento y condición inicial. | Ampliar a una matriz de 2×2 fuera de la familia `aI+ωJ` para mostrar otros comportamientos lineales. |
| Dinámica | 5 | Avance y reproducción actualizan ambas vistas con el mismo estado temporal. | — |
| Representaciones múltiples | 5 | Campo y trayectoria en fase, curvas `x(t)`/`y(t)`, equilibrio, matriz y texto explicativo. | — |
| Tarea y retroalimentación | 4 | Tres retos sobre estabilidad homogénea, equilibrio afín y deriva singular, con pistas. | Explicar qué afirmación concreta de la respuesta incorrecta falla. |
| Legibilidad | 4 | Escala del plano adaptativa, leyenda, estado dinámico y resumen de gráficas. | Añadir marcas numéricas de tiempo y hacer revisión visual en navegador. |
| Robustez técnica | 4 | Cinco autopruebas, siete controles extremos, retos, paso y reproducción. | Probar más casos de la solución y continuidad numérica al aproximarse al caso `a=ω=0`. |
| Accesibilidad | 4 | Controles nativos, estados anunciados, resúmenes textuales y movimiento reducido. | Validar en lector de pantalla; incluir tendencia o extremos en el resumen de `x(t)` e `y(t)`. |

**Media de criterios:** 4,44/5. **Fase de primera ronda:** 4/5. La revisión confirmó `z(t)=e^{λt}z₀+β(e^{λt}−1)/λ` para `λ≠0` y `z(t)=z₀+tβ` para `λ=0`.

## A4-C9 · Estabilidad de sistemas lineales canónicos

**Triaje inicial:** 2/5 heredado. **Primera ronda:** reconstrucción local y revisión independiente completa; nota de fase **4/5**.

### Auditoría del simulador anterior

- Repetía el script genérico de otros cuadernos y compartía sus defectos de escala y visualización.
- No tenía una historia temporal para distinguir estabilidad de estabilidad asintótica ni mostraba el efecto del bloque de Jordan.

### Evaluación independiente de la reconstrucción

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Presenta los cuatro casos canónicos del cuaderno y sus soluciones correspondientes. | — |
| Corrección matemática | 5 | Soluciones y etiquetas de estabilidad correctas, incluido Jordan con λ=0 y centro con parte real cero. | — |
| Profundidad conceptual | 5 | Distingue acotación/convergencia y muestra el factor polinómico generalizado de Jordan. | — |
| Dinámica | 5 | Reproducción y paso actualizan el estado en ambas representaciones. | — |
| Representaciones múltiples | 5 | Retrato, norma logarítmica, autovalores, solución exacta y diagnóstico sincronizados. | — |
| Tarea y retroalimentación | 4 | Tres retos revisados contra la clasificación del caso y pistas graduales. | Dar una explicación del error específica a cada reto y opción elegida. |
| Legibilidad | 4 | Dos gráficos, rejilla, ejes y estados descriptivos; faltan marcas numéricas en los ejes y no hubo inspección visual de navegador. | Añadir marcas numéricas y revisar escalas/marcadores en tamaños real y móvil. |
| Robustez técnica | 4 | Nueve autopruebas cubren las cuatro fórmulas y el harness recorre familias, extremos y reproducción. | Añadir regresiones explícitas para sistema diagonal con λ=0 y caso escalar λ=0, y pruebas de navegador. |
| Accesibilidad | 4 | Controles nativos, diagnóstico y avisos dinámicos, alternativas textuales y movimiento reducido. | Probar orden/avisos con lector de pantalla; anunciar tendencia y no solo la norma instantánea. |

**Media de criterios:** 4,44/5. **Fase de primera ronda:** 4/5. La revisión independiente verificó las cuatro formas cerradas y las clasificaciones de estabilidad.

## A3-C4 · Mínimos cuadrados y proyecciones

**Triaje inicial:** 1/5 heredado (valor estimado). **Primera ronda:** reconstrucción local, revisión independiente completa; nota de fase **4/5**.

### Auditoría del simulador anterior

- Usaba la observación fija `b=(1.2,2.3)`; el segundo deslizador no influía en el resultado.
- Una única vista 2D no representaba el ejemplo del cuaderno en ℝ³; los ejes tenían escalas visuales desiguales.
- No mostraba la factorización QR ni vinculaba ecuaciones normales, residuo y proyección.
- Usaba un motor genérico `data-mode` y MathJax por CDN.

### Evaluación independiente de la reconstrucción

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | El vector `b`, el plano, la base, la cizalla y los retos afectan las magnitudes que prometen. El control `d` desplaza de verdad `b` en la normal. | — |
| Corrección matemática | 5 | Proyección en ℝ³, QR, ecuaciones normales, residuo perpendicular y Pythagoras comprobados analíticamente y en pruebas. | — |
| Profundidad conceptual | 4 | Distingue subespacio de su base y relaciona coeficientes con `cond₂(A)`. | Mostrar una resolución numérica con perturbaciones de datos para medir cómo el condicionamiento amplifica error. |
| Dinámica | 4 | Arrastre 3D, giro, cambio de plano/base/observación; no hay proceso temporal. | Añadir una construcción por etapas que muestre cómo se forma la proyección y la ortogonalidad. |
| Representaciones múltiples | 5 | Plano en 3D, `b`, `p`, `r`, coordenadas, `A=QR`, `Aᵀr`, distancia y descomposición pitagórica. | — |
| Tarea y retroalimentación | 5 | Tres retos comparan cambio de base, desplazamiento normal y rotación del plano; evaluadores ligados a estados y feedback específico. | — |
| Legibilidad | 4 | Resumen textual, codificación de vectores y matemáticas visibles. | Probar contraste/etiquetas en navegador real y añadir marcas numéricas a ejes 3D. |
| Robustez técnica | 4 | Nueve autopruebas cubren ortogonalidad, Pythagoras, QR, invariancia, desplazamiento normal, giro y condicionamiento. | Ampliar casos de datos y errores por condición extrema; probar interfaces reales. |
| Accesibilidad | 4 | Controles nativos y botones alternativos para giro horizontal. | Añadir alternativa de teclado al giro de inclinación y verificar orden con lector de pantalla. |

**Media de criterios:** 4,44/5. **Fase de primera ronda:** 4/5. La revisión independiente confirmó que `p` permanece ante una cizalla de la base y ante un desplazamiento normal de `b`, mientras cambian las coordenadas o el residuo como predice la geometría.

## A3-C10 · Ajuste no lineal: Gauss–Newton y Levenberg–Marquardt

**Triaje inicial:** 1/5 heredado. **Primera ronda:** reconstrucción local y revisión independiente completa; nota global **4/5**.

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Ajusta el modelo exponencial con GN y LM reales, compara L2/Huber y muestra residuos/gradiente/costo por iteración. | — |
| Corrección matemática | 5 | Jacobiano analítico, ecuación normal GN, amortiguamiento diagonal LM, aceptación por descenso y peso IRLS Huber verificados. | — |
| Profundidad conceptual | 4 | Sensibilidad de k y condición de columnas normalizadas exponen confusión de parámetros en ventanas cortas. | Relacionar rango/valores singulares con identificabilidad y distinguir condición de ajuste/convergencia. |
| Dinámica | 5 | El estudiante avanza iteraciones aceptadas de ambos métodos de manera sincronizada. | — |
| Representaciones múltiples | 5 | Curvas, residuos, tabla histórica, costos, gradiente, μ, Jacobiano y diagnóstico parten de la misma iteración. | — |
| Tarea y retroalimentación | 4 | Tres retos se evalúan con el estado (amortiguamiento, pérdida robusta e identificabilidad) y entregan pistas. | Hacer feedback de error específico a opción y evidenciar ensayos de rechazo en el reto de amortiguamiento. |
| Legibilidad | 4 | Ejes/leyendas, resúmenes accesibles y controles responsive. | Inspección visual en navegador y completar representación gráfica de trayectoria de parámetros. |
| Robustez técnica | 4 | Harness: nueve autopruebas, seis controles extremos y tres retos; GN/LM, positividad y residuos finitos cubiertos. | Añadir prueba directa de condición normalizada y monotonía en cada paso guardado; navegador real. |
| Accesibilidad | 4 | Controles nativos, estados vivos y avance manual sin animación automática. | Validar avisos y orden de lectura con lector de pantalla. |

**Media independiente:** 4,44/5; **fase de primera ronda:** 4/5. Se corrigió el estado de aceptación que antes podía afirmar que GN aceptó un paso cuando no había reducción. El flujo es por pasos manuales.

## A3-C3 · Ortogonalización y estabilidad de QR

**Triaje inicial:** 1/5 heredado. **Primera ronda:** reconstrucción local y revisión independiente completa; nota global **4/5**.

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Una misma matriz casi dependiente se factoriza con Gram–Schmidt clásico, modificado y Householder; retos y visualizaciones corresponden a las medidas declaradas. | — |
| Corrección matemática | 5 | det(A)=ε², condición infinito calculada con A⁻¹, coeficientes R propios de cada variante GS, reflectores Householder y errores separados de reconstrucción/ortogonalidad verificados. | — |
| Profundidad conceptual | 4 | Explica que buena reconstrucción y buena ortogonalidad son propiedades distintas; la matriz muestra crecimiento de sensibilidad al perder rango. | Explicar con más detalle el mecanismo de cancelación que degrada Gram–Schmidt clásico y el rol de reortogonalización. |
| Dinámica | 4 | El control logarítmico cambia la matriz y recalcula en vivo las factorizaciones; no secuencia cada paso algorítmico. | Mostrar las proyecciones y los vectores residuales paso a paso durante GS/Householder. |
| Representaciones múltiples | 5 | Proyección 3D de columnas, diagrama logarítmico de dos errores, tabla, fórmula, determinante, condición y resúmenes comparten ε. | — |
| Tarea y retroalimentación | 4 | Retos de ortogonalidad, reconstrucción y condicionamiento con evaluación, pistas y feedback. | Hacer feedback incorrecto específico a la opción elegida y vincularlo con una lectura de la tabla. |
| Legibilidad | 4 | Ejes logarítmicos marcados en error, leyenda y resúmenes de canvas. | Revisar visualmente en navegador y mejorar lectura de vectores que se superponen al casi alinearse. |
| Robustez técnica | 4 | Harness: cuatro autopruebas, extremos ε, tres retos, rango deficiente, reconstrucción y ortogonalidad de Householder. | Probar degradación de ortogonalidad de GS clásico frente a MGS/Householder en más puntos del barrido; revisar en navegadores. |
| Accesibilidad | 4 | Slider/select/botones nativos, foco visible, anuncios de estado y resúmenes textuales; sin movimiento automático. | Probar orden de lectura y resúmenes con lector de pantalla. |

**Media independiente:** 4,33/5; **fase de primera ronda:** 4/5. El evaluador de ortogonalidad quedó ligado a la definición matemática de la métrica, no a una comparación contingente entre métodos.


## A3-C2 · Los cuatro subespacios fundamentales

**Triaje inicial:** 1/5 heredado. **Primera ronda:** revisión independiente completa, reconstrucción local; **4/5**.

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 4 | La matriz 3×2, rango y cuatro subespacios se actualizan con α y ε; dependencia exacta es una opción explícita. | Mostrar numéricamente la frontera del umbral de rango, que hoy se describe como “umbral numérico” sin valor visible. |
| Corrección matemática | 4 | σmin se calcula de forma estable con ‖u×v‖/σmax; dimensiones y complementos ortogonales correctos; caso α=0 probado. | Ampliar regresiones cuantitativas de valores singulares y descomposición de los cuatro espacios en más configuraciones. |
| Profundidad conceptual | 4 | Dos retos conectan rango/nulidad y sensibilidad con los espacios; se distingue ε pequeño de dependencia exacta. | Desarrollar ejemplos de transformaciones y perturbaciones para explicar mejor el significado de los cuatro subespacios. |
| Dinámica | 4 | Sliders recalculan matriz y espacios, y botones giran la vista 3D. | Guiar una secuencia que muestre cómo ocurre la transición de rango dos a uno. |
| Representaciones múltiples | 4 | Matriz, singularidad, tabla de dimensiones, R³ y R², con resúmenes accesibles. | Hacer menos esquemáticas las superficies/proyecciones y exponer coordenadas de bases nulas en los resúmenes. |
| Tarea y retroalimentación | 4 | Retos de rango y nulidad ahora siguen el estado; el reto de condición da una afirmación conceptual estable. | Hacer feedback específico según la opción errónea y añadir comprobación cuantitativa paso a paso. |
| Legibilidad | 4 | Etiquetas para Col(A), N(Aᵀ), Row(A), N(A); matriz y vistas responden al mismo estado. | Inspección en navegador y mostrar explícitamente el umbral relativo de rango 10⁻¹⁰. |
| Robustez técnica | 4 | Seis autopruebas incluyen cuatro espacios, ortogonalidad, condición, rango exacto y α=0; harness ejercita ambos rangos. | Añadir pruebas cerca del umbral y de valores singulares comparados con referencias independientes. |
| Accesibilidad | 4 | Controles nativos, botones de cámara por teclado, live statuses y descripciones de vistas. | Dar equivalencia textual más detallada de la geometría 2D/3D y probar con lector de pantalla. |

**Media independiente:** 4,00/5. Todos los criterios llegan al mínimo de la primera ronda. La revisión externa detectó y permitió corregir retos que validaban respuestas erróneas y un caso α=0 que dibujaba mal Row(A)/N(A).

## A4-C10 · Oscilador masa–resorte amortiguado

**Triaje inicial:** 2/5 heredado. **Primera ronda:** reconstrucción local, revisión independiente completa; **4/5**.

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 4 | La solución exacta de m=1 con posición, velocidad, amortiguamiento, rigidez y estado inicial aparece en fase y tiempo. | Ampliar al efecto explícito de la masa y forzamiento para cubrir la ecuación general. |
| Corrección matemática | 4 | Soluciones cerradas subamortiguada, crítica y sobreamortiguada; derivadas iniciales y energía E′=−cv² verificadas. | Añadir comprobación automática residual de la EDO a tiempos interiores y cubrir más estados iniciales. |
| Profundidad conceptual | 4 | Vincula discriminante, frecuencia amortiguada, cruces del equilibrio y balance de energía. | Hacer visible cómo cambian raíces y energía cerca del caso crítico. |
| Dinámica | 5 | Tiempo se avanza de forma manual o con slider y marcador sincronizado en las curvas y el retrato exacto. | — |
| Representaciones múltiples | 4 | Desplazamiento, energía normalizada con eje separado, retrato de fase, estado y diagnóstico. | Mostrar simultáneamente curva de velocidad y comparar energía/potencial/cinética. |
| Tarea y retroalimentación | 4 | Retos conceptuales de régimen, disipación y frecuencia con feedback y pistas. | Feedback más específico a cada error y tareas que usen datos de una trayectoria calculada. |
| Legibilidad | 4 | Etiquetas y unidades en ejes; energía normalizada en 0–1,05 independiente del desplazamiento; caso de baja amplitud probado. | Inspección visual de ejes y valores extremos en navegadores y pantallas angostas. |
| Robustez técnica | 4 | Cuatro autopruebas, extremos físicos, condiciones iniciales, tiempo y regresión de energía para x₀ pequeño/c=0. | Verificar continuidad y clasificación alrededor del discriminante cero, además de residuo interior. |
| Accesibilidad | 4 | Sliders y botones nativos, estado vivo y descripciones textuales de las tres representaciones. | Validar con lector de pantalla y ampliar el detalle de los resúmenes de series. |

**Media independiente:** 4,11/5. Se corrigió una escala compartida que escondía la energía para amplitudes pequeñas; la segunda revisión comprobó el caso x₀=0,2, v₀=0, c=0 y confirmó la fase 4/5.


## A4-C5 · Euler, Heun y Runge–Kutta de orden cuatro

**Triaje inicial:** 2/5 heredado. **Primera ronda:** reconstrucción local y revisión independiente; **4/5**.

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 4 | Solución exacta y tres integradores aplicados al mismo PVI y al mismo intervalo. | Añadir más familias de ecuaciones donde cambie la estabilidad o el orden efectivo. |
| Corrección matemática | 4 | Euler, Heun y RK4 usan las fórmulas estándar; errores, órdenes y factores de amplificación verificados. | Probar casos de rigidez y calcular orden observado en más problemas independientes. |
| Profundidad conceptual | 4 | Separa error global de estabilidad; muestra cómo h y k cambian el comportamiento. | Profundizar en costo de evaluaciones y regiones de estabilidad para métodos implícitos. |
| Dinámica | 4 | k y n redibujan trayectoria, orden y error en vivo. | Añadir reproducción temporal manual de las etapas por método. |
| Representaciones múltiples | 4 | Solución, errores log–log, tabla de orden teórico/observado y estabilidad. | Mostrar el proceso de un paso y la geometría de las pendientes de orden. |
| Tarea y retroalimentación | 4 | Reto sobre orden y reto sobre estabilidad con pistas y estados extremos. | Feedback específico a los argumentos y conectar resultados con costo computacional. |
| Legibilidad | 4 | Escala de solución se adapta para incluir excursiones inestables, incluida k=4,n=1; errores usan escala log. | Completar marcas numéricas de h y revisar visualmente en móvil. |
| Robustez técnica | 4 | Cuatro autopruebas de orden, límite de estabilidad, convergencia y factor de amplificación; harness recorre extremos. | Añadir navegador y cruces de frontera del polinomio RK4. |
| Accesibilidad | 4 | Controles nativos, resúmenes para ambos canvas, mensajes vivos y retroalimentación. | Validar con lector de pantalla y lectura de pendientes. |

**Media independiente:** 4,00/5. Se corrigió la pregunta del límite de Euler: ahora distingue decaimiento asintótico (0<kh<2) del caso neutro kh=2, donde G=−1.

## A1-C16 · Sumas de Riemann y cuadratura

**Triaje inicial:** 1/5 heredado. **Primera ronda:** reconstrucción local y revisión independiente; **4/5**.

| Criterio | Nota | Evidencia actual | Brecha para la ronda 5/5 |
|---|---:|---|---|
| Fidelidad | 4 | Curva P(t)=2+0,5t+0,08t², integral en [0,10] y las cuatro reglas representadas. | Usar también modelos de consumo con distinta concavidad y escala. |
| Corrección matemática | 5 | Integral 215/3 kWh, reglas compuestas, errores firmados, sesgo por monotonía/convexidad y órdenes asintóticos verificados. | — |
| Profundidad conceptual | 4 | El estudiante conecta geometría, sesgo firmado y tasa de convergencia. | Mostrar cotas de error y comparación de evaluaciones de función a igual costo. |
| Dinámica | 4 | n y la regla seleccionada actualizan partición, sumas y convergencia. | Añadir transición visual de refinamiento de una partición a otra. |
| Representaciones múltiples | 4 | Partición bajo curva, error log–log, resultados numéricos y tabla de órdenes. | Inspección visual en navegador; diferenciar con más claridad subestimación y sobreestimación en todas las salidas. |
| Tarea y retroalimentación | 4 | Retos sobre sesgo y orden, pistas y feedback. | Vincular cada feedback a la regla y al punto de datos que produjo la respuesta. |
| Legibilidad | 4 | Ejes en rango suficiente para P(10)=15, cantidades/unidades identificadas y textos alternativos. | Validar visualmente tamaños y leyendas en móvil. |
| Robustez técnica | 4 | Cinco autopruebas de integral/errores, cuatro reglas, selección de partición y harness que comprueba rectángulos/trapecios renderizados. | Probar dominios/potencias adicionales y navegadores reales. |
| Accesibilidad | 4 | Selectores y sliders nativos, estados vivos, canvas descritos y tablas como alternativa textual. | Probar orden y descripciones con lector de pantalla. |

**Media independiente:** 4,11/5. Se corrigió el valor exacto heredado, se amplió el eje para P(10)=15 y se reemplazó una autoprueba tautológica por verificaciones del error exacto de punto medio y trapecio; el harness cuenta rectángulos y trapecios dibujados.


## A1-C14 · Búsqueda por sección dorada

**Estado:** ronda 5/5 completada localmente; harness ampliado aprobado.

| Criterio | Nota | Evidencia actual | Brecha para 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Reduce el intervalo con el método correcto y distingue la función unimodal del ejemplo multimodal que incumple la hipótesis. | — |
| Corrección matemática | 5 | Contracción φ⁻ⁿ, selección del lado y conteo n+2 de evaluaciones verificados. | — |
| Profundidad conceptual | 5 | Contrasta la garantía de unimodalidad con una función multimodal que la incumple. | — |
| Dinámica | 5 | Botón de paso incrementa una iteración; reinicio restaura el intervalo original; se muestran los dos puntos interiores. | — |
| Representaciones | 5 | Curva adaptativa, puntos de prueba, intervalo inicial/final, recomendación, costo y estado textual. | — |
| Tarea/feedback | 5 | Reto pregunta por la garantía de óptimo global y responde de acuerdo con el modelo seleccionado. | — |
| Legibilidad | 5 | Ejes con marcas numéricas, puntos y límites diferenciados; el texto explica coste y contracción. | — |
| Robustez | 5 | Harness cubre razón de contracción, intervalo exterior/inválido, paso, reinicio y caso multimodal. | — |
| Accesibilidad | 5 | Controles nativos, feedback vivo, canvas asociado al mensaje y una tabla semántica con todos los intervalos y puntos de prueba. | — |

**Media revisada localmente:** 5,00/5. Se muestran y prueban ambas hipótesis, la secuencia de puntos y la convergencia por pasos.

## A1-C18 · Simpson adaptativo

**Estado:** primera ronda, revisión independiente revalidada tras corregir el conteo de evaluaciones; **4/5**.

| Criterio | Nota | Evidencia actual | Brecha para 5/5 |
|---|---:|---|---|
| Fidelidad | 4 | La partición adaptativa y los intervalos aceptados se dibujan; compara con regla compuesta y referencia fina. | Probar funciones con singularidad integrable y oscilación. |
| Corrección matemática | 5 | Simpson adaptativo y caché de evaluaciones; con L hojas, 4L+1 evaluaciones, contrastadas con harness. | — |
| Profundidad conceptual | 5 | Expone tolerancia, refinamiento, error estimado y coste de muestreo. | — |
| Dinámica | 4 | Tolerancia y parámetros actualizan refinamiento y aproximación. | Añadir reproducción/paso que muestre la bifurcación de intervalos. |
| Representaciones | 4 | Curva, malla aceptada, comparación numérica y referencia. | Diferenciar mejor localización/cota del error en cada hoja. |
| Tarea/feedback | 4 | La interfaz permite comparar aproximación/coste bajo tolerancias. | Guiar la selección de tolerancia a partir de precisión solicitada. |
| Legibilidad | 4 | Conteo, error y partición se reportan con unidades pertinentes. | Mejorar etiquetas de subintervalo y comprobar render en pantalla estrecha. |
| Robustez | 4 | Harness valida caché y conteo exacto, además de tolerancias. | Probar funciones con cambios rápidos y límites numéricos. |
| Accesibilidad | 4 | Controles nativos y explicación textual del estado. | Validar lectura de malla/resumen con tecnologías de asistencia. |

**Brecha principal:** no hay control temporal del refinamiento ni una vista local completa del error; ampliar casos numéricos y la descripción accesible de la malla.

## A1-C13 · Optimización en una variable

**Estado:** reconstrucción local, harness y revisión independiente aprobados; **4/5**.

| Criterio | Nota | Evidencia actual | Brecha para 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Costo y beneficio cuadráticos con objetivos opuestos; el consumo incorpora penalización lineal. El óptimo libre se distingue del óptimo factible. | — |
| Corrección matemática | 5 | f′, punto estacionario y proyección al intervalo factible verificados, incluido el extremo. | — |
| Profundidad conceptual | 5 | Distingue punto estacionario no restringido, extremo factible, signo de f′ y penalización operativa del modelo de consumo. | — |
| Dinámica | 5 | El paso ternario reduce el intervalo, mueve la decisión al punto medio y reporta ancho/pasos; reinicio restaura el dominio. | — |
| Representaciones | 5 | Curva, decisión actual, óptimo, intervalo de búsqueda, derivada y resumen se actualizan con el modelo. | — |
| Tarea/feedback | 5 | Reto de dos partes evalúa dirección y justificación con f′ junto al sentido de optimización; feedback distingue dirección incorrecta de razón incorrecta. | — |
| Legibilidad | 5 | Ambos ejes se nombran; curva, punto actual, óptimo, intervalo y búsqueda tienen significado en texto y marcas. | — |
| Robustez | 5 | Harness prueba objetivos, penalización lineal, punto estacionario, óptimo de frontera, contracción y reinicio de intervalo. | — |
| Accesibilidad | 5 | Controles nativos por teclado; feedback vivo; canvas enlazado a fórmula, estado e historial tabular de cada paso. | — |

**Media revisada localmente:** 5,00/5. Los nueve criterios cumplen las evidencias registradas y el harness cubre búsqueda, predicción, fórmulas, casos de frontera e historial accesible.

## Actualización de la ronda 5/5 · evidencia añadida

- **A1-C13:** se diferencian los modelos de costo, consumo y beneficio; se muestra el punto estacionario libre frente al óptimo factible. Se añadió búsqueda ternaria por pasos con intervalo, conteo y reinicio. El harness cubre objetivo, penalización, frontera y contracción.
- **A2-C4:** se implementó el asymptotic decider `Q=v₀v₂−v₁v₃` para resolver celdas de cuatro cruces; el harness prueba ambas orientaciones. Se añadieron marcas numéricas, predicción de derivada parcial y rotación de la superficie con teclado y ratón.
- **A3-C8:** la fórmula cuadrática se estabilizó para autovalores de escalas muy distintas; se incorporó una referencia persistente calculada con 60 dígitos y feedback específico a cada uno de los tres errores de predicción.
- **Accesibilidad estructural transversal:** auditoría y prueba guardada verifican que los **89 canvas** de los cuatro cursos tengan nombre accesible, rol de imagen y destino existente en `aria-describedby`.

## A1-C8b · Interpolación de funciones

**Estado:** segunda ronda completada localmente; **5/5**.

| Criterio | Nota | Evidencia actual | Brecha para 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Funciones de Runge, seno y polinomio cúbico; nodos, interpolante de Lagrange y error muestreado usan el mismo dominio. | — |
| Corrección matemática | 5 | Evaluación baricéntrica con pesos log-escalados; reproduce nodos y calcula máximo/RMSE en 601 puntos. | — |
| Profundidad conceptual | 5 | Runge muestra oscilación con nodos uniformes; el cúbico confirma reproducción exacta salvo redondeo; la función seno permite contrastar un caso suave. | — |
| Dinámica | 5 | El control de nodos incorporados añade el prefijo del interpolante, con función, curva de error y tabla actualizadas en cada paso. | — |
| Representaciones | 5 | Curvas sin recorte, nodos, gráfica separada de error, máximo y RMSE. | — |
| Tarea/feedback | 5 | El reto compara errores calculados y explica cómo Chebyshev concentra nodos cerca de extremos en Runge. | — |
| Legibilidad | 5 | Ejes, escalas adaptativas, curvas, nodos, errores máximos y RMSE se identifican; el estado incluye cantidad de nodos usados/disponibles. | — |
| Robustez | 5 | Harness cubre Runge, seno y polinomio cúbico, nodos, prefijo, selección y reproducción polinómica en precisión de máquina; navegador sin errores ni overflow. | — |
| Accesibilidad | 5 | Controles nativos, dos canvases descritos y tabla semántica de nodos y valores interpolados. | — |

Se muestra la construcción progresiva del interpolante al incorporar nodos, con tabla y feedback explicativo del reto. El harness ampliado pasa y la revisión de escritorio/móvil no detecta overflow ni errores.

## A1-C3 · Sucesiones y series geométricas

**Estado:** segunda ronda local completada; **5/5**.

| Criterio | Nota | Evidencia actual | Brecha para 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | La sucesión geométrica y la armónica discreta comparten la vista de términos y sumas, con controles y explicaciones específicos. | — |
| Corrección matemática | 5 | Convención coherente: N términos k=0,…,N−1, gráficas S₁,…,Sₙ y condición \|r\|<1; casos r=±1 probados. | — |
| Profundidad conceptual | 5 | La armónica muestra que aₖ→0 es necesario, pero no suficiente; los casos r=−1, r=1 y |r|>1 separan mecanismos de divergencia. | — |
| Dinámica | 5 | Un control añade N de uno en uno; razón, familia y tamaño se actualizan en términos, sumas y tabla. | — |
| Representaciones | 5 | Gráficas discretas, límite (cuando existe), métricas y tabla accesible de aₖ y Sₖ₊₁ sincronizados. | — |
| Tarea/feedback | 5 | El reto pregunta si aₖ→0 basta; corrige con la serie armónica como contraejemplo y explica la condición necesaria/suficiente. | — |
| Legibilidad | 5 | Gráficas con escala y rótulos, leyenda de colores, índices enteros y estado que identifica el límite solo cuando converge. | — |
| Robustez | 5 | Harness prueba r=0.7, ±0.99, −1, 1, 1.5; N, tabla, límite, modelo armónico y avance paso a paso. | — |
| Accesibilidad | 5 | Controles nativos; ambos canvas enlazados a estado vivo, tabla bajo disclosure semántico y textos específicos por familia. Playwright recorrió 23 paradas de teclado en móvil sin errores ni overflow; el auditor transversal valida descripciones. | — |

**Media local:** 5,00/5. Auditoría estructural de nombres/descripciones, estados vivos, navegación por teclado y disposición móvil.

## A2-C3 · Cadenas de Markov: estados regulares y absorbentes

**Estado:** segunda ronda ampliada, harness aprobado; **5/5**.

| Criterio | Nota | Evidencia actual | Brecha para 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Dos matrices columna-estocásticas: cadena regular con entradas positivas y estado absorbente. | — |
| Corrección matemática | 5 | pₖ₊₁=Ppₖ, distribución estacionaria por iteración de potencia, severidad media/varianza y distancia L₁ verificadas. | — |
| Profundidad conceptual | 5 | Explicita irreducibilidad/aperiodicidad en la cadena positiva y separa el equilibrio de la dinámica de absorción. | — |
| Dinámica | 5 | Paso manual, slider, animación, pausa y reinicio sincronizados con distribución. | — |
| Representaciones | 5 | Tabla de transición, tres trayectorias, líneas estacionarias y métricas. | — |
| Tarea/feedback | 5 | El reto predice el significado de absorbencia; feedback corrige la confusión entre permanecer, empezar y probabilidad constante. | — |
| Legibilidad | 5 | Ticks, leyenda, matriz, ejes de paso/probabilidad y P(Alerta) se identifican junto a los otros estados. | — |
| Robustez | 5 | Harness comprueba ambos modos, estados iniciales, estacionariedad, distancia y reinicio con rangos válidos de a,b. | — |
| Accesibilidad | 5 | Controles nativos, distribución explícita de los tres estados, canvas descrito y reto con anuncio vivo. | — |

Las nueve filas reflejan la segunda ronda; el reto, el resumen de probabilidad y el contraste de condiciones están implementados y pasan el harness.

## A2-C4 · Superficies, curvas de nivel y secciones

**Estado:** segunda ronda local completada; **5/5**.

| Criterio | Nota | Evidencia actual | Brecha para 5/5 |
|---|---:|---|---|
| Fidelidad | 5 | Superficie, mapa de nivel y cortes xz/yz corresponden a tres funciones seleccionables; predicción de ∂f/∂x vinculada a la función y al corte actuales. | — |
| Corrección matemática | 5 | Cruces exactos deduplicados; celdas ambiguas resueltas con el asymptotic decider bilineal `Q=v₀v₂−v₁v₃`. Pruebas cubren las dos orientaciones diagonales. | — |
| Profundidad conceptual | 5 | Tres funciones enlazan superficie, curva de nivel y perfiles; los retos predicen derivadas parciales y el cambio de perfil al mover x₀/y₀. | — |
| Dinámica | 5 | Selectores y cortes actualizan las tres vistas; superficie rotatable con puntero táctil/ratón. | — |
| Representaciones | 5 | Tres vistas sincronizadas, leyenda numérica de niveles, ticks x/y explícitos y cortes con escala z adaptativa. | — |
| Tarea/feedback | 5 | Reto de predicción del signo de la derivada parcial; feedback usa el valor calculado y explica la variación manteniendo fija la otra coordenada. | — |
| Legibilidad | 5 | Niveles, punto, ejes y perfiles están nombrados; rangos adaptativos, ticks y prueba de anchura móvil. | — |
| Robustez | 5 | Harness cubre tres familias, secciones, puntos y dos orientaciones de la celda ambigua con cuatro cruces; estados acotados. | — |
| Accesibilidad | 5 | Alternativa textual de contornos y secciones, controles semánticos y giro por puntero/teclado; canvas con descripciones enlazadas. | — |

**Ronda local:** el caso ambiguo de cuatro intersecciones usa el asymptotic decider y se prueba con ambas diagonales; retos, alternativa textual y teclado completan la revisión.

## A2-C2 · Transformaciones lineales en el plano

**Estado:** segunda ronda local completada; **5/5**.

La clasificación de rango, área por determinante y σmin se verifican con casos singulares, no singulares e inversión de orientación. Cuatro coeficientes manipulables, reto predictivo, marcas de ejes, pan/zoom táctiles y teclado/Home, feedback y resumen dinámico cubren las representaciones y accesibilidad. El harness y la revisión visual pasan.

## A2-C2, A2-C4, A2-C6, A2-C9, A2-C10 y A2-C11 · Revisión de segunda ronda

Orden de nueve notas: fidelidad / corrección matemática / profundidad conceptual / dinámica / representaciones / tarea y feedback / legibilidad / robustez / accesibilidad.

- **A2-C2 Transformaciones (actualización):** `5/5/5/5/5/5/5/5/5`. Los cuatro coeficientes de A son manipulables, cubriendo distintas familias de rango y orientación. La predicción de det(A), ticks, pan/zoom, teclado/Home, métricas y resumen describen el cambio de área; el harness prueba rango singular y orientación negativa.
- **A2-C4 Superficies y secciones (actualización):** `5/5/5/5/5/5/5/5/5`. Tres modelos (convexo, silla y ondulado) comparten superficie, contornos y secciones; dos retos predicen derivada parcial y forma de perfiles. El asymptotic decider se prueba en ambas orientaciones; hay texto de topología, escalas adaptativas, marcas, giro táctil/teclado y prueba móvil.
- **A2-C6 Jacobiano y Hessiano (actualización):** `5/5/5/5/5/5/5/5/5`. Se agregaron dos funciones con Jacobianos y Hessianos propios, clasificación evaluada que comprueba primero ∇f=0, feedback de error, ticks, avance direccional y tabla semántica que compara f, T₁ y T₂. El harness cubre puntos estacionarios/no estacionarios, ambos modelos y la tabla accesible.
- **A2-C9 Integración múltiple (actualización):** `5/5/5/5/5/5/5/5/5`. Se comparan un integrando cuadrático y uno con |x|, con valores exactos y error de cuadratura; el reto explica el costo O(n²), el control refina por pasos y la proyección rotatoria tiene marcas numéricas x/y/z, descripción y navegación con teclado. Harness actualizado.
- **A2-C10 Fubini (actualización):** `5/5/5/5/5/5/5/5/5`. Dos integrandos con integrales exactas (1 y 5/8) se evalúan en ambos órdenes. El reto explica la hipótesis de continuidad, el corte avanza por pasos, los ejes tienen marcas, y el teclado mueve/restaura el corte. El harness verifica ambos integrandos, órdenes, límites y feedback; el canvas queda asociado al resumen dinámico.
- **A2-C11 Jacobiano esférico/cilíndrico (actualización):** `5/5/5/5/5/5/5/5/5`. Cilindro y esfera unitarios muestran sus respectivos elementos; θ y φ desplazan su posición. La predicción distingue r de ρ² sin(φ), con feedback contextual. Se etiquetaron ejes x/y/z; el harness comprueba ángulos, factor y volumen, y el canvas tiene alternativa textual y teclado.

Las pruebas enumeradas corresponden a segunda ronda local de esos simuladores; las fichas que aún contienen cuatro mantienen brechas pendientes.

## A2-C5 · Gradiente y derivada direccional

**Estado:** segunda ronda completada localmente; **5/5**.

Notas: **5/5/5/5/5/5/5/5/5**. Se comparan superficies convexa y silla; un reto predice el signo calculado de Dᵤf y explica el producto ∇f·u. La dirección avanza en pasos; el canvas 3D tiene ejes, rotación por puntero y teclado, y resumen vivo. El harness prueba ambos modelos, signos y el avance.

## A2-C12 · Monte Carlo: puntos, área y error

**Estado:** segunda ronda local completada; **5/5**.

Notas actualizadas: **5/5/5/5/5/5/5/5/5**. Círculo y elipse usan pruebas de pertenencia y áreas exactas propias; estimación, error estándar teórico, intervalo Wilson y convergencia se actualizan con la geometría. El reto comprueba SE∝1/√N; harness contrasta ambas áreas, extremos N=100/5000, reinicio y movimiento reducido.

## A3-C5 · Proyecciones, ajuste y residuos

**Estado:** segunda ronda local completada; **5/5**.

Notas: **4/5/4/4/5/4/4/4/4**. Se verifican las dos ecuaciones normales (‖Aᵀr‖∞/n), mínimos cuadrados y rango dinámico del eje con pendiente/ruido máximos. Permanece en cuatro por datos deterministas, pregunta predictiva ausente, visualización sin recorrido de construcción y etiquetas/accesibilidad incompletas.

## A3-C6 · Valores propios y diagonalización

**Estado:** primera ronda, revisión independiente aprobada; **4/5/4/4/5/4/4/4/4**. El residuo de Avᵢ−λᵢvᵢ ya se calcula para los dos pares propios en cada actualización, en vez de mostrar una cota fija.

La familia simétrica 2×2, el determinante y el cambio de orientación para λ₁λ₂<0 pasan revisión y harness. El modelo único, la falta de retos, la lectura todavía limitada del residuo y la leyenda/ejes insuficientes justifican cuatro en fidelidad, profundidad, dinámica, feedback, lectura y accesibilidad.

## A3-C9 · Regularización de un problema inverso

**Estado:** segunda ronda local completada; **5/5**.

Notas: **4/5/5/4/5/4/4/4/4**. La curva de compromiso muestra residuo frente a norma, junto con sesgo y amplificación de ruido débil; el marcador ahora usa los valores exactos del λ seleccionado. Un solo problema diagonal y falta de reto/predicción, ejes y navegación por teclado dejan brechas de cuatro.

## A4-C1 · Introducción a EDO y condición inicial

**Estado:** primera ronda; harness aprobado; **4/5**.

Notas: **4/5/4/4/4/4/4/4/4**. La familia y′=r y conserva soluciones analíticas, y el resumen expone y₀ y y(5) y describe crecimiento/decaimiento. La familia exponencial única, falta de reto, análisis de hipótesis y marcas/leyenda accesible justifican cuatro.

## A4-C3 · Campos de direcciones y modelo logístico

**Estado:** primera ronda; harness aprobado; **4/5**.

Notas: **4/5/4/4/4/4/4/4/4**. Campo de pendientes y solución logística exacta actualizan r, K, y₀; el resumen accesible indica equilibria y valor final. Queda en cuatro por modelo único, ausencia de tarea predictiva y paso a paso, ticks/leyenda escasos y sin alternativa textual completa del campo.

## A4-C4 · Ecuación lineal y factor integrante

**Estado:** primera ronda; harness aprobado; **4/5**.

Notas: **4/5/4/4/4/4/4/4/4**. Se corrigió el desacuerdo del modelo: ahora es y′+ay=b, con solución y₀e^(−at)+(b/a)(1−e^(−at)) y límite y₀+bt cuando a=0. Euler explícito y error muestreado se comparan con la solución exacta y el eje se ajusta a los extremos. Sigue en cuatro por familia constante única, falta de reto/avance paso a paso y accesibilidad gráfica/ejes que puede crecer.
