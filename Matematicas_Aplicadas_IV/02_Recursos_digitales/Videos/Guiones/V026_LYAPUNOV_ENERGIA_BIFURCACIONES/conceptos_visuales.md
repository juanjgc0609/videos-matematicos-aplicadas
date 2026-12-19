# Conceptos visuales — V026 — Cuando una energía demuestra estabilidad y un parámetro la cambia

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas:

## E01
- **Ancla de voz:** Un péndulo oscila. Si no hay amortiguamiento, continúa moviéndose; si hay fricción, cada oscilación pierde amplitud. La trayectori
- **Idea visual:** Mostrar un péndulo simple y su plano (θ,ω). En c=0, la trayectoria se cierra; en c>0, la órbita se contrae. Al lado, una barra de energía: constante en el primer caso, decreciente en el segundo. No representar disipación como una desaparición arbitraria de energía; vincularla con el término de amortiguamiento.
- **Inferencia matemática:** Una función energía puede revelar conservación o disipación a lo largo de las trayectorias.
- **Datos/fórmulas:** θ′=ω, ω′=−sinθ−cω; c=0 y c>0.

## E02
- **Ancla de voz:** Para el péndulo amortiguado, definimos la energía como la suma de energía cinética y potencial. Al derivarla y sustituir las ecuac
- **Idea visual:** Construir H=½ω²+1−cosθ. Derivar en pantalla paso a paso: Hdot=ωω′+sinθ·θ′, sustituir y cancelar `−ω sinθ + sinθ ω`, quedando `−cω²`. Mostrar que Hdot≤0. Mantener el signo visible durante la cancelación.
- **Inferencia matemática:** La derivada a lo largo de las trayectorias es Hdot=−cω²≤0.
- **Datos/fórmulas:** H(θ,ω)=½ω²+1−cosθ; Hdot=−cω².

## E03
- **Ancla de voz:** La idea se generaliza. Una función de Lyapunov es una medida escalar que vale cero en el equilibrio, es positiva alrededor y no au
- **Idea visual:** Cambiar el rótulo energía por “función candidata V”. Mostrar superficies de nivel alrededor de un equilibrio. Animar un punto descendiendo niveles; después mostrar una región plana donde Vdot=0 y el punto podría seguir moviéndose. Diferenciar positiva definida, definida negativa y semidefinida.
- **Inferencia matemática:** V positiva definida y Vdot≤0 dan estabilidad; para convergencia asintótica se requiere información adicional.
- **Datos/fórmulas:** V(0)=0, V(X)>0; Vdot(X)≤0; si Vdot<0 fuera del equilibrio, estabilidad asintótica local bajo hipótesis apropiadas.

## E04
- **Ancla de voz:** El principio de invariancia de LaSalle permite avanzar cuando la derivada es solo semidefinida. Se identifica el conjunto donde V 
- **Idea visual:** Mostrar `Vdot=−c v²` en el oscilador x′=v, v′=−x−cv. Resaltar la recta v=0; una partícula que está allí con x≠0 sale de la recta porque v′=−x. La mayor parte invariante queda solo en (0,0). No aplicar sin comentario ese mismo argumento al péndulo completo con múltiples equilibrios.
- **Inferencia matemática:** LaSalle permite inferir convergencia al mayor conjunto invariante contenido en {Vdot=0}.
- **Datos/fórmulas:** V=½(x²+v²), Vdot=−c v²; conjunto invariante máximo: (0,0) para c>0.

## E05
- **Ancla de voz:** En un sistema conservativo, la energía exacta permanece constante. Un integrador numérico genérico puede mostrar una deriva lenta 
- **Idea visual:** Reproducir la comparación del Cuaderno 15 para x′=v, v′=−x, h=.1 y T=200. Graficar energía menos energía inicial y retrato de fase para RK4 y Störmer–Verlet. No decir que Verlet conserva exactamente la energía; mostrar desviación acotada frente a deriva de RK4 en esta realización.
- **Inferencia matemática:** Los integradores geométricos pueden preservar cualitativamente mejor la dinámica a largo plazo sin conservar exactamente la energía.
- **Datos/fórmulas:** Oscilador x′=v, v′=−x; h=0.1; T=200; E=½(x²+v²).

## E06
- **Ancla de voz:** Una bifurcación transcrítica ocurre cuando dos ramas de equilibrio se encuentran y, al cruzar un parámetro crítico, intercambian estabilidad.
- **Idea visual:** Diagrama (r,x*) con ramas `x*=0` y `x*=r` que se cruzan en el origen. Rama sólida = estable; discontinua = inestable. Para interpretación poblacional, sombrear `x<0` como dominio no físico. En r=0, mostrar retrato de fase de `x′=−x²`: semiestabilidad, no un campo nulo.
- **Inferencia matemática:** `f′(0)=r` y `f′(r)=−r`; las ramas intercambian estabilidad al cruzar r=0.
- **Datos/fórmulas:** `x′=rx−x²; x*=0, x*=r; r=0 ⇒ x′=−x²`.

## E07
- **Ancla de voz:** Para r positivo, el equilibrio físicamente relevante x igual a r es estable. Tomemos la mitad del cuadrado de la distancia a ese equilibrio.
- **Idea visual:** Primero derivar `V=½(x−r)²` sobre el flujo transcrítico y limitar la conclusión a una vecindad x>0 de x=r. Luego separar con rótulo visible al simulador de pitchfork: `x′=μx−x³`, potencial `W=x⁴/4−μx²/2`. Mostrar un pozo para μ<0 y dos pozos para μ>0; en μ=0, pozo cuártico plano y estabilidad no hiperbólica.
- **Inferencia matemática:** La función de Lyapunov certifica la rama x=r para el modelo transcrítico; el potencial del simulador pertenece al modelo pitchfork distinto.
- **Datos/fórmulas:** `Vdot=−x(x−r)²` para r>0, x>0; `Wdot=−(μx−x³)²≤0`.

## E08
- **Ancla de voz:** Una gráfica puede sugerir estabilidad, una linealización puede clasificar un equilibrio hiperbólico y una función de Lyapunov pued
- **Idea visual:** Montaje con tres capas: retrato de fase, espectro local y función Lyapunov. Colocar debajo “observación numérica”, “criterio local”, “argumento de estabilidad”. Cerrar con una pregunta que obligue a identificar qué hipótesis falta.
- **Inferencia matemática:** La conclusión de estabilidad debe indicar si es local/global, estable/asintótica y bajo qué hipótesis.
- **Datos/fórmulas:** RA5; Cuaderno 15; Entrega 7; Laboratorio 3.

## Lenguaje técnico
- Manim para las representaciones matemáticas y cuantitativas.
- Motion graphics para esquemas, flujos, decisiones y objetos de contexto.
- Blender solo si el volumen 3D es necesario para comprender un fenómeno; no se usa como ambientación gratuita.
- No se han creado escenas ni animaciones en esta etapa.