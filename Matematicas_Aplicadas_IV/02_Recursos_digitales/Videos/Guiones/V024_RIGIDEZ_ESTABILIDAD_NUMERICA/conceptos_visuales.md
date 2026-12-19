# Conceptos visuales — V024 — Cuando el método numérico impone un paso imposible

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas:

## E01
- **Ancla de voz:** Consideremos una ecuación cuya solución exacta es el coseno del tiempo menos una exponencial que desaparece casi de inmediato. Des
- **Idea visual:** Mostrar la curva exacta `cos(t)−exp(−1000t)` en una vista global y luego un zoom en t≈0. El término exponencial rápido aparece como una capa inicial que desaparece en milésimas de unidad de tiempo. Mantener en pantalla la curva lenta cos(t) como referencia.
- **Inferencia matemática:** La rigidez aparece cuando coexisten escalas temporales muy distintas y la estabilidad numérica restringe el paso.
- **Datos/fórmulas:** y′=−1000(y−cos t)−sin t, y(0)=0; y(t)=cos t−e^(−1000t).

## E02
- **Ancla de voz:** El modo rápido tiene una escala temporal aproximada de una milésima; el movimiento lento cambia en una escala del orden de uno. No
- **Idea visual:** Colocar dos relojes: uno marca 0.001 y otro 1. Mostrar una ampliación temporal. Después, una malla uniforme basada en la escala lenta y una malla que cumple la restricción rápida. El contraste visual debe ser cuantitativo, no un adjetivo “rápido/lento” sin escala.
- **Inferencia matemática:** La rigidez no es simplemente que una solución cambie rápido; es la coexistencia de escalas y restricciones de estabilidad.
- **Datos/fórmulas:** τ_fast≈1/1000=0.001; τ_slow≈1.

## E03
- **Ancla de voz:** Para estudiar qué hace un método con una exponencial, usamos y prima igual a lambda por y. La solución exacta se multiplica por e 
- **Idea visual:** Una barra de amplitud se actualiza por un factor R(hλ). Si |R|<1 la barra disminuye; si |R|>1 crece. Separar la curva exacta de la sucesión numérica. Introducir z=hλ como variable adimensional.
- **Inferencia matemática:** La estabilidad absoluta analiza el comportamiento del factor de amplificación del método sobre la ecuación de prueba.
- **Datos/fórmulas:** y′=λy; z=hλ; y_{n+1}=R(z)y_n.

## E04
- **Ancla de voz:** Para Euler explícito, el factor es uno más h lambda. Cuando lambda es negativo y real, la estabilidad exige que ese factor tenga m
- **Idea visual:** Dibujar `|1+z|` y sombrear el intervalo estable `−2<z<0`. Luego marcar z=−1000h sobre el eje: al aumentar h, el punto sale de la región. En el tiempo, mostrar un paso pequeño y otro que alterna/crece.
- **Inferencia matemática:** La restricción de estabilidad explícita fuerza h<0.002 para λ=−1000 en Euler.
- **Datos/fórmulas:** R(z)=1+z; −2< hλ <0; λ=−1000 ⇒ 0<h<0.002.

## E05
- **Ancla de voz:** Los métodos implícitos calculan el nuevo estado a partir de una relación que también depende de ese estado. Eso requiere resolver 
- **Idea visual:** Mostrar RK45, Radau y BDF sobre la misma solución exacta. Al lado, contadores de evaluaciones, Jacobianos y factorizaciones LU. No destacar un método como ganador universal; la tabla se recalcula al ejecutar el notebook con tolerancias declaradas.
- **Inferencia matemática:** Los integradores implícitos intercambian costo algebraico por mejores propiedades de estabilidad para problemas rígidos.
- **Datos/fórmulas:** Cuaderno 11; solve_ivp: RK45, Radau, BDF; rtol y atol declarados.

## E06
- **Ancla de voz:** Un método es A-estable si su región de estabilidad contiene todo el semiplano izquierdo. L-estabilidad añade que los modos muy ríg
- **Idea visual:** Mostrar el plano complejo y dos regiones: una contiene todo el semiplano izquierdo; otra además lleva los puntos muy a la izquierda hacia amplificación cercana a cero. Etiquetar A-estabilidad y L-estabilidad. Aclarar que no todos los métodos implícitos tienen estas propiedades.
- **Inferencia matemática:** A-estabilidad y L-estabilidad son propiedades diferentes de la función de estabilidad del integrador.
- **Datos/fórmulas:** |R(z)|≤1 para Re(z)≤0; L-estabilidad añade R(z)→0 cuando z→−∞.

## E07
- **Ancla de voz:** Una ecuación de difusión en el espacio puede transformarse en un gran sistema de ecuaciones diferenciales al discretizar la variab
- **Idea visual:** Mostrar una barra de difusión sobre una malla gruesa y otra refinada. Al refinar Δx, aparecen modos espaciales con tasas más negativas. Visualizar la escala de autovalores creciendo como Δx⁻². Rotular este bloque como extensión del método de líneas en el Cuaderno 11, no como objetivo central del laboratorio.
- **Inferencia matemática:** El método de líneas convierte difusión en un sistema rígido cuya escala temporal depende de la malla espacial.
- **Datos/fórmulas:** u_t=u_xx; λ_min en magnitud escala aproximadamente con Δx⁻².

## E08
- **Ancla de voz:** En el Laboratorio 2 compararás un método explícito y dos métodos rígidos con tolerancias declaradas. El número de pasos no es el e
- **Idea visual:** Cerrar con una matriz de decisión: “escalas”, “estabilidad”, “error”, “costo”. El sistema rígido vuelve a aparecer con sus tres trayectorias y una tabla donde se reportan las métricas del entorno, sin convertir un conteo particular en ley general.
- **Inferencia matemática:** La elección del integrador es una decisión basada en estabilidad, precisión, costo y objetivo del modelo.
- **Datos/fórmulas:** RA3; Laboratorio 2; Cuaderno 11; Entrega 7; simulador_rigidez.html.

## Lenguaje técnico
- Manim para las representaciones matemáticas y cuantitativas.
- Motion graphics para esquemas, flujos, decisiones y objetos de contexto.
- Blender solo si el volumen 3D es necesario para comprender un fenómeno; no se usa como ambientación gratuita.
- No se han creado escenas ni animaciones en esta etapa.