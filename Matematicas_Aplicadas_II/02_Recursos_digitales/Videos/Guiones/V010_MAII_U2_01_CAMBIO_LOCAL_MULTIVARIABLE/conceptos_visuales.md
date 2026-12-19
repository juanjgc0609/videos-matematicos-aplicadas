# Conceptos visuales — V010

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 01 — Una pequeña variación puede cambiar la salida

- **Estado inicial:** Superficie de V009 con punto (1,1).
- **Acción:** Se recupera una superficie suave con un punto marcado. Primero se mueve solo en x, luego solo en y, y finalmente en una dirección diagonal. Las pequeñas variaciones se dibujan como desplazamientos sobre el plano y cambios verticales sobre la superficie.
- **Qué debe inferirse:** La pregunta cambia de qué valores toma la función a cuánto cambia cerca de una entrada.
- **Fidelidad:** Ejemplo geométrico conceptual; no presentar todavía una aproximación lineal como exacta.

### Escena 02 — Las derivadas parciales son cortes de la misma superficie

- **Estado inicial:** Punto fijo sobre la superficie, sin flechas de dirección.
- **Acción:** La superficie se ilumina en el punto (1,1). Una cortina vertical recorre la sección y=1 para mostrar ∂f/∂x; después otra fija x=1 para mostrar ∂f/∂y. Se comparan las pendientes en los dos cortes, manteniendo una escala compatible.
- **Qué debe inferirse:** Cada parcial mide cambio en una dirección coordenada, con las demás entradas fijas.
- **Fidelidad:** Las otras variables se mantienen constantes al calcular cada parcial. Las pendientes son locales y dependen del punto.

### Escena 03 — El plano tangente reúne los dos cambios

- **Estado inicial:** Los dos cortes de la escena anterior permanecen marcados.
- **Acción:** Un plano tangente se construye en (1,1,3). La cámara se acerca al contacto: a gran escala el plano y la superficie se separan; en zoom local parecen coincidir. Se muestra un desplazamiento pequeño desde el punto y se comparan alturas exacta y aproximada.
- **Qué debe inferirse:** El plano tangente es una sola regla lineal que combina variaciones en varias direcciones.
- **Fidelidad:** La aproximación lineal es local y requiere diferenciabilidad; no es una identidad global.

### Escena 04 — El gradiente responde dónde crece más rápido

- **Estado inicial:** El plano tangente y las curvas de nivel aparecen en sincronía.
- **Acción:** La vista cambia a curvas de nivel. Una flecha de gradiente emerge perpendicular al contorno; otra flecha opuesta apunta hacia descenso. Se comparan varias direcciones unitarias y se resalta la que tiene mayor producto con el gradiente.
- **Qué debe inferirse:** El gradiente conecta geometría de contornos y tasa de cambio.
- **Fidelidad:** u debe ser unitario para interpretar D_uf como tasa por unidad de distancia. El gradiente señala máximo crecimiento, no descenso.

### Escena 05 — Tener parciales no basta para tener un buen plano

- **Estado inicial:** Las dos secciones anteriores quedan aisladas del plano tangente.
- **Acción:** Se muestran dos secciones coordinadas que parecen tener pendiente definida, pero al acercarse por distintas trayectorias la superficie presenta una punta o discontinuidad de pendiente. Luego se muestra una superficie suave con plano tangente común. No usar una animación que sugiera que basta con evaluar dos cortes.
- **Qué debe inferirse:** Diferenciabilidad controla el error en todas las direcciones simultáneamente.
- **Fidelidad:** La continuidad de parciales en una vecindad es suficiente, no necesaria, para diferenciabilidad. No afirmar que parciales existentes bastan.

### Escena 06 — Cuando la salida tiene varias componentes, aparece el Jacobiano

- **Estado inicial:** La superficie escalar se sustituye por una aplicación con dos entradas y dos salidas.
- **Acción:** Dos controles de entrada mueven un punto en el plano; dos salidas aparecen en otro panel. Se colorea la influencia de cada entrada en cada salida y se forma una matriz 2×2. Un pequeño vecindario alrededor del punto se compara con su imagen aproximada por el Jacobiano.
- **Qué debe inferirse:** El Jacobiano es la matriz de sensibilidad local de una aplicación vectorial.
- **Fidelidad:** El Jacobiano tiene filas asociadas a componentes de salida y columnas a variables de entrada. No confundir con el determinante Jacobiano de cambio de variables de V012.

### Escena 07 — Las derivadas también se encadenan

- **Estado inicial:** Dos cajas de transformación conectadas por una variable intermedia.
- **Acción:** Una entrada x genera dos variables intermedias u=x² y v=e^x; ambas entran luego a h(u,v)=u+2v. Se ilumina cada derivada local y las matrices Jacobianas se multiplican para obtener la derivada total.
- **Qué debe inferirse:** La regla de la cadena compone sensibilidades locales mediante producto de Jacobianos.
- **Fidelidad:** El ejemplo es escalar de salida y una entrada; la regla matricial generaliza esta composición.

### Escena 08 — La curvatura aparece en el Hessiano

- **Estado inicial:** El plano tangente de escenas 3–4.
- **Acción:** La superficie se observa desde el punto. Dos cortes perpendiculares muestran curvaturas distintas; una matriz simétrica aparece como resumen. La escena no clasifica aún un óptimo, solo anticipa que curvatura local cambia la estrategia.
- **Qué debe inferirse:** El Hessiano aporta información de segundo orden que el gradiente no contiene.
- **Fidelidad:** Para una función C², las derivadas mixtas coinciden bajo las hipótesis usuales; Hessiano simétrico. No concluir mínimo solo por “curvatura positiva” en un corte.

### Escena 09 — El Jacobiano también guía la búsqueda de una raíz

- **Estado inicial:** La matriz Jacobiana de la escena anterior permanece.
- **Acción:** Se dibuja la intersección de una circunferencia con una recta. El punto inicial genera dos residuos; el Jacobiano aproxima ambas curvas por sus tangentes y el sistema lineal determina un desplazamiento hacia una intersección. Se muestra el residuo decreciendo y se etiqueta el objetivo F(x)=0.
- **Qué debe inferirse:** El Jacobiano convierte un problema no lineal local en una corrección lineal; el residuo indica qué tan satisfecha está la ecuación.
- **Fidelidad:** Cuaderno 8. Para x0=(0.8,0.4), el método converge a la raíz (0.8,0.6) con el sistema del ejemplo. No confundir este algoritmo con Newton de optimización, que usa gradiente y Hessiano.

### Escena 10 — La incertidumbre también se transforma

- **Estado inicial:** La matriz Jacobiana y la nube de entrada.
- **Acción:** Una nube elíptica alrededor de la entrada pasa por el mapa local; en el espacio de salida aparece otra elipse rotada y escalada. Los ejes principales se muestran como bandas de incertidumbre, no como límites deterministas.
- **Qué debe inferirse:** El cambio local conecta derivadas, sensibilidad e incertidumbre.
- **Fidelidad:** Propagación de primer orden; no asumir normalidad ni equivalencia entre elipse y región de confianza sin hipótesis adicionales.

### Escena 11 — De la pendiente local a una decisión

- **Estado inicial:** La nube transformada de incertidumbre permanece tenue.
- **Acción:** Se reúnen en una sola superficie la curva de nivel, el gradiente, el plano tangente y el Hessiano en paneles sincronizados. La flecha de descenso se mantiene como puente a V011.
- **Qué debe inferirse:** V010 establece el lenguaje local que V011 utilizará para optimizar.
- **Fidelidad:** No introducir aún un algoritmo de minimización ni afirmar que el gradiente siempre lleva a un óptimo global.

## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- No fijar segundos, FPS, cámaras, encuadres finales o transiciones técnicas antes de la voz aprobada.
