# Conceptos visuales — V022 — Dos pendientes no son lo mismo que una buena predicción

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas:

## E01
- **Ancla de voz:** Tomemos una variable que decae según una ley proporcional a su estado: y prima es menos diez por y, y comienza en uno. En medio se
- **Idea visual:** Un punto parte de y=1 y sigue una curva exponencial hasta t=0.5. Congelar el valor exacto al final, y mostrar una regla temporal con solo cinco pasos. No introducir método todavía. Pregunta en pantalla: “¿qué ocurre si solo miramos la pendiente al comienzo de cada paso?”
- **Inferencia matemática:** El método numérico construye una trayectoria a partir de información local en pasos finitos.
- **Datos/fórmulas:** y′=−10y, y(0)=1, 0≤t≤0.5; y(0.5)=e⁻⁵≈0.006737947.

## E02
- **Ancla de voz:** Euler, que ya conoces, utiliza la pendiente al comienzo del paso. Heun mejora esa idea: primero hace una predicción con esa pendie
- **Idea visual:** Dibujar un paso h desde (t_n,y_n). La pendiente k1 genera un punto predictor al final; allí aparece k2. Trazar una recta de predicción y después el segmento corregido con la pendiente promedio. Escribir las fórmulas en dos capas, primero el predictor y luego el corrector.
- **Inferencia matemática:** Heun utiliza dos evaluaciones de la pendiente y una corrección basada en su promedio.
- **Datos/fórmulas:** k1=f(tn,yn); y*=yn+h k1; k2=f(tn+h,y*); yn+1=yn+h(k1+k2)/2.

## E03
- **Ancla de voz:** Runge–Kutta de cuarto orden utiliza cuatro pendientes: al inicio, dos estimaciones en el punto medio y una al final. No las promed
- **Idea visual:** El paso se representa como un arco de trayectoria. Cuatro marcadores se colocan en inicio, punto medio dos veces (con estados intermedios distintos) y final. Cada vector de pendiente tiene un peso visual. La combinación ponderada produce un único desplazamiento final; no dibujar cuatro trayectorias independientes.
- **Inferencia matemática:** RK4 combina cuatro pendientes ponderadas para obtener una aproximación de orden global cuatro en problemas suaves.
- **Datos/fórmulas:** k1,k2,k3,k4; yn+1=yn+h(k1+2k2+2k3+k4)/6.

## E04
- **Ancla de voz:** Con cinco pasos en medio segundo, Heun termina cerca de cero coma cero tres uno dos cinco. RK4 termina cerca de cero coma cero cer
- **Idea visual:** Mostrar tres curvas en la misma escala y un zoom del extremo final. Anotar solo los valores finales, con igual número de cifras significativas. El punto de RK4 queda junto a la referencia; Heun queda visible por encima. Mantener la misma h=0.1 y n=5 para ambos.
- **Inferencia matemática:** La comparación justa usa la misma ecuación, intervalo, condición inicial y paso.
- **Datos/fórmulas:** n=5, h=0.1; Heun=0.03125; RK4≈0.00741577; exacta≈0.00673795.

## E05
- **Ancla de voz:** Ahora duplicamos el número de pasos y volvemos a hacerlo. Para Heun, al reducir h a la mitad, el error global tiende a reducirse a
- **Idea visual:** Animar las mallas n=5,10,20,40,80; debajo, dos curvas log–log de error frente a h. Superponer pendientes guía de 2 y 4, sin afirmar que todas las primeras muestras deban caer exactamente sobre la recta. Mostrar una tabla abreviada de errores finales por n.
- **Inferencia matemática:** El orden global se observa en la tasa con que disminuye el error al refinar el paso.
- **Datos/fórmulas:** Heun errores: 0.0245121,0.0023570,0.0004367,0.00009706; RK4: 6.778e−4,2.673e−5,1.352e−6,7.608e−8 para n=5,10,20,40.

## E06
- **Ancla de voz:** El error local pregunta qué tan lejos queda un paso si comenzamos desde el valor exacto. El error global acumula los efectos de to
- **Idea visual:** Una sola etapa exacta se separa del recorrido acumulado. En el panel superior, un error local por paso; en el inferior, la suma de errores que llega al punto final. Etiquetar O(h³) local/O(h²) global para Heun y O(h⁵)/O(h⁴) para RK4. No mostrarlo como igualdad exacta de constantes.
- **Inferencia matemática:** La acumulación de errores explica la diferencia entre orden local y orden global.
- **Datos/fórmulas:** Heun: local O(h³), global O(h²); RK4: local O(h⁵), global O(h⁴), bajo suavidad.

## E07
- **Ancla de voz:** Un paso muy pequeño puede ser costoso; uno muy grande puede perder cambios importantes. Los integradores adaptativos estiman el er
- **Idea visual:** Mostrar una malla densa en una zona de cambio rápido y una malla más abierta donde la curva es suave. Aparece un evento como línea horizontal y un punto donde la trayectoria lo cruza. Panel lateral con rtol y atol; no presentar esos valores como error global certificado.
- **Inferencia matemática:** El control adaptativo distribuye el esfuerzo de cómputo donde el estimador local lo necesita.
- **Datos/fórmulas:** Entrega 2: solve_ivp, rtol, atol y eventos; no prometer cota global automática.

## E08
- **Ancla de voz:** En el Laboratorio 1 compararás métodos con una misma ecuación y observarás cómo cambia el error al refinar el paso. La decisión no
- **Idea visual:** Volver a las dos curvas del comienzo. Presentar una ficha de decisión con precisión, costo, regularidad y eventos. Cerrar sobre un caso de trayectoria donde se pregunta: “¿qué evidencia te haría reducir el paso?”
- **Inferencia matemática:** La selección del integrador debe justificarse por error, costo y características del problema.
- **Datos/fórmulas:** RA2; Laboratorio 1; Entrega 2; simulador Heun/RK4.

## Lenguaje técnico
- Manim para las representaciones matemáticas y cuantitativas.
- Motion graphics para esquemas, flujos, decisiones y objetos de contexto.
- Blender solo si el volumen 3D es necesario para comprender un fenómeno; no se usa como ambientación gratuita.
- No se han creado escenas ni animaciones en esta etapa.