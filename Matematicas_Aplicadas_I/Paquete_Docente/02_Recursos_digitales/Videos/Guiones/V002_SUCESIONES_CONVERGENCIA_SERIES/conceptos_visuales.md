# Dirección visual y conceptos de animación — V002

## Principio rector

La iteración de Herón para √2 es el objeto persistente. Cada escena debe responder la pregunta «¿cuándo puedo detener la máquina y confiar en el resultado?». La serie geométrica es una transferencia breve sobre sumas parciales y resto, no un segundo hilo narrativo.

## Secuencia visual vigente

### Escena 1 — La máquina se acerca
- **Operación de pensamiento:** observar que las aproximaciones parecen estabilizarse sin confundir apariencia con garantía.
- **Estado inicial:** pantalla sin resultado exacto y regla numérica.
- **Acción:** `x0=1` pasa a 1.5, 1.41667, 1.41421569; las cifras se fijan progresivamente.
- **Cámara/composición:** macro tipográfico; mantener el botón «detener» visible y sin activar.
- **Técnica:** Manim y tipografía cinética.
- **Control:** recurrencia de Herón exacta; redondeo solo visual.

### Escena 2 — Sucesión discreta
- **Operación:** distinguir una sucesión de una curva continua.
- **Acción:** los términos se sitúan en una lista indexada; la cámara revela la separación entre índices.
- **Técnica:** Manim.
- **Control:** no interpolar puntos como trayectoria continua.

### Escena 3 — Banda ε–N sobre la misma sucesión
- **Operación:** mostrar que todos los términos posteriores quedan dentro de la tolerancia.
- **Acción:** una banda alrededor de √2 se estrecha a ε=10⁻⁵; `x2` queda fuera y `x3` dentro; `N=2` y `n>2` quedan visibles.
- **Técnica:** Manim/MathTex.
- **Control:** `|x2−√2|≈2.4531×10⁻³`; `|x3−√2|≈2.1239×10⁻⁶`; usar la monotonía de Herón desde `x1` para justificar los posteriores.

### Escena 4 — El mismo residuo, dos errores
- **Operación:** separar residuo de error verdadero.
- **Acción:** panel A `x²−2` con `x=√(2+10⁻⁹)`; panel B `(x−1)³` con `x=1.001`. Ambos rótulos muestran `|f(x)|=10⁻⁹`; las distancias reales se muestran en escalas separadas.
- **Técnica:** Manim con dos encuadres y escalas explícitas.
- **Control:** errores ≈3.5355×10⁻¹⁰ y 10⁻³; el segundo es ≈2.83 millones de veces mayor. No presentar el residuo como inútil: la relación depende del comportamiento local.

### Escena 5 — Serie geométrica y resto
- **Operación:** visualizar acumulación infinita con una cola cuantificable.
- **Acción:** sumar bloques de razón 1/3 hasta `S8`; congelar los nueve términos y aislar el resto. Contrastar brevemente con la serie armónica.
- **Técnica:** Manim con geometría procedural simple.
- **Control:** `S8` son nueve términos (`k=0,…,8`); `R8=1/(2·3^8)≈7.6208×10⁻⁵`. La serie armónica diverge aunque sus términos tiendan a cero.

### Escena 6 — Convergencia cuadrática
- **Operación:** volver a Herón y hacer visible su rapidez local.
- **Acción:** gráfica del error en escala logarítmica; conectar la recurrencia de Herón con Newton para `x²−2`.
- **Técnica:** Manim + tipografía.
- **Control:** el orden cuadrático es local y específico de esta iteración; no universalizar.

### Escena 7 — Detenerse sin confundir cálculo y medición
- **Operación:** separar tolerancia numérica de dispersión observacional.
- **Acción:** detener la secuencia al cumplir ε; al lado, mostrar nube de mediciones sintéticas de calibración.
- **Técnica:** Manim y motion graphics 2D.
- **Control:** no mezclar error numérico con incertidumbre de medición; no extender el episodio a un catálogo de estabilidad.

## Criterios visuales

1. Fórmulas y números deben salir de un único script de modelo.
2. Toda sucesión se muestra con puntos discretos.
3. Toda escala logarítmica se rotula; no usar escalas separadas sin indicarlo.
4. La animación debe poder pausarse en un estado matemáticamente correcto.
5. No usar Blender: no aporta comprensión adicional a este episodio.
