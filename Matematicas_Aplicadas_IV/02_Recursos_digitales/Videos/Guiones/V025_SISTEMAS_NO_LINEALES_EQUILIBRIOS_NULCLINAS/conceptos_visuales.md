# Conceptos visuales — V025 — Los puntos donde nada cambia no cuentan toda la historia

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas:

## E01
- **Ancla de voz:** Imaginemos una población de presas y otra de depredadores. Si hay muchas presas, los depredadores encuentran alimento; si los depr
- **Idea visual:** Mostrar dos poblaciones como contadores que crecen y decrecen. Cuando una cambia, la otra reacciona con retraso. Introducir R(t) y F(t) sin poner aún las ecuaciones. Pregunta: “¿en qué combinación dejarían de cambiar ambas al mismo tiempo?”
- **Inferencia matemática:** La interacción acopla las tasas: cada derivada depende del estado de ambas poblaciones.
- **Datos/fórmulas:** R(t): presas; F(t): depredadores; sistema autónomo.

## E02
- **Ancla de voz:** En cada estado (R,F), el modelo asigna un vector de velocidades: cuánto cambia la presa y cuánto cambia el depredador en ese insta
- **Idea visual:** Construir el plano de fase con R horizontal y F vertical. Colocar flechas calculadas desde el sistema; después trazar algunas curvas que sigan el campo. Diferenciar vector local de trayectoria global. Mantener escala y región física R,F≥0.
- **Inferencia matemática:** El campo asigna una velocidad instantánea a cada estado; las trayectorias integran ese campo en el tiempo.
- **Datos/fórmulas:** X′=F(X), X=(R,F).

## E03
- **Ancla de voz:** Para el modelo clásico del cuaderno, la tasa de las presas se anula cuando no hay presas o cuando hay cinco mil depredadores. La t
- **Idea visual:** Escribir el modelo y factorizar R′=R(0.1−0.00002F), F′=F(0.0001R−0.04). Dibujar nulclinas R=0, F=5000, F=0 y R=400. En cada región, colocar flechas con signos de R′ y F′. Evitar convertir una línea nulclina en una solución.
- **Inferencia matemática:** Una nulclina anula una componente de la velocidad; un equilibrio requiere que ambas componentes sean cero.
- **Datos/fórmulas:** R′=0: R=0 o F=5000; F′=0: F=0 o R=400.

## E04
- **Ancla de voz:** Un equilibrio aparece donde ambas tasas se anulan a la vez. En este modelo hay dos: el origen, donde ninguna población existe, y e
- **Idea visual:** Iluminar las intersecciones de ambas familias de nulclinas: (0,0) y (400,5000). En el segundo colocar una burbuja de “R′=0 y F′=0”. Mostrar la región de signos alrededor y una trayectoria cercana.
- **Inferencia matemática:** Equilibrio significa F(X*)=0; no significa que el sistema esté ausente de actividad en todo el entorno.
- **Datos/fórmulas:** (R*,F*)=(0,0) y (400,5000).

## E05
- **Ancla de voz:** La matriz de derivadas parciales del campo se llama Jacobiana. Evaluada en un equilibrio, describe la mejor aproximación lineal lo
- **Idea visual:** Acercar la cámara al equilibrio (400,5000). Dibujar pequeñas flechas reales y su aproximación lineal; cuanto más lejos, más difieren. Mostrar la Jacobiana `[[0,-0.008],[0.5,0]]` y los autovalores ±0.0632456i. Etiquetar “linealización local; no es conclusión global automática”.
- **Inferencia matemática:** La Jacobiana describe el comportamiento de primer orden cerca del equilibrio; los casos no hiperbólicos exigen cuidado.
- **Datos/fórmulas:** J(400,5000)=[[0,-0.008],[0.5,0]]; λ=±i√0.004.

## E06
- **Ancla de voz:** En el modelo clásico de Lotka–Volterra existe una función de las dos poblaciones que se conserva a lo largo de las soluciones. Sus
- **Idea visual:** Mostrar una función invariante del modelo y sus curvas de nivel alrededor del punto de coexistencia. Una partícula recorre una curva cerrada y vuelve al mismo estado. No interpretar el centro como atractor: las órbitas no convergen hacia el equilibrio. Añadir rótulo “modelo ideal de Lotka–Volterra”.
- **Inferencia matemática:** La cantidad conservada ofrece información adicional que la linealización sola no proporciona.
- **Datos/fórmulas:** H=δR−γ ln R+βF−α ln F, constante para R,F>0; α=.1, β=.00002, δ=.0001, γ=.04.

## E07
- **Ancla de voz:** La linealización responde cómo se comportan las trayectorias suficientemente cerca de un equilibrio hiperbólico. No determina por 
- **Idea visual:** Comparar zoom local alrededor del equilibrio con el plano completo. Dibujar una trayectoria cercana y otra que parte lejos; mostrar que la aproximación lineal pierde fidelidad al alejarse. Rótulos “local”, “global”, “dominio físico” y “supuestos del modelo”.
- **Inferencia matemática:** La linealización es una herramienta local; no sustituye el análisis global ni la validación del modelo.
- **Datos/fórmulas:** Cuaderno 13; teorema de linealización aplicable bajo hipótesis de hiperbolicidad.

## E08
- **Ancla de voz:** En el Laboratorio 3 podrás cambiar condiciones iniciales y parámetros y observar cómo se mueven las nulclinas, los equilibrios y l
- **Idea visual:** Montaje de tres vistas sincronizadas: R(t), F(t), retrato de fase y nulclinas. Cambiar un parámetro y mostrar qué cambia y qué permanece. Cierre con la pregunta “¿qué puedes concluir del equilibrio y desde qué región de estados?”
- **Inferencia matemática:** La exploración útil combina modelo, nulclinas, retrato de fase, condiciones iniciales y límites.
- **Datos/fórmulas:** RA4; Laboratorio 3; Entrega 6; simulador_no_lineal.html.

## Lenguaje técnico
- Manim para las representaciones matemáticas y cuantitativas.
- Motion graphics para esquemas, flujos, decisiones y objetos de contexto.
- Blender solo si el volumen 3D es necesario para comprender un fenómeno; no se usa como ambientación gratuita.
- No se han creado escenas ni animaciones en esta etapa.