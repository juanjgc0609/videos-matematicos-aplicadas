# V026 — Cuando una energía demuestra estabilidad y un parámetro la cambia

**Curso:** Matemáticas Aplicadas IV · **Unidad:** U3
**ID curricular estable:** `VID-MAIV-U3-02`
**RA:** RA5
**Bloque:** Lyapunov, energía y bifurcaciones: estabilidad más allá de la linealización
**Material:** Cuaderno 15: sistemas hamiltonianos, disipativos, Lyapunov, LaSalle, Störmer–Verlet y SINDy como extensión; Entrega 7 para bifurcación transcrítica; simulador con bifurcación pitchfork
**Laboratorio:** Laboratorio 3 — Equilibrios no lineales y calibración
**Entrega vinculada:** Entrega 7 — Lyapunov, bifurcaciones y rigidez
**Simulador:** simulador_lyapunov_bifurcaciones.html
**Estado:** guion escrito; no hay voz, escena animada ni render en esta entrega.

## Pregunta narrativa

¿Cómo podemos demostrar que un sistema se acerca a un equilibrio cuando mirar autovalores ya no basta, y qué ocurre cuando un parámetro cambia la estabilidad?

## Propósito didáctico

Conectar conservación/disipación de energía, funciones de Lyapunov y LaSalle con dos ejemplos distintos: bifurcación transcrítica en la Colab (x′=rx−x²) y bifurcación pitchfork en el simulador (x′=μx−x³). Distinguir estabilidad, estabilidad asintótica, semiestabilidad y límites de la linealización.

## Escena 1 — La trayectoria cuenta una historia; la energía cuenta otra

**Narración**

Un péndulo oscila. Si no hay amortiguamiento, continúa moviéndose; si hay fricción, cada oscilación pierde amplitud. La trayectoria en el plano de fase muestra dónde pasa el estado. La energía permite responder otra pregunta: ¿se conserva, aumenta o disminuye a lo largo del movimiento? Esa función puede convertirse en una herramienta para demostrar estabilidad, incluso cuando no tenemos una solución explícita.

**Dirección visual para futura producción**

Mostrar un péndulo simple y su plano (θ,ω). En c=0, la trayectoria se cierra; en c>0, la órbita se contrae. Al lado, una barra de energía: constante en el primer caso, decreciente en el segundo. No representar disipación como una desaparición arbitraria de energía; vincularla con el término de amortiguamiento.

**Qué debe comprenderse**

Una función energía puede revelar conservación o disipación a lo largo de las trayectorias.

**Formulación/datos que se mostrarán**

`θ′=ω, ω′=−sinθ−cω; c=0 y c>0.`

## Escena 2 — La derivada de la energía muestra el mecanismo

**Narración**

Para el péndulo amortiguado, definimos la energía como la suma de energía cinética y potencial. Al derivarla y sustituir las ecuaciones del movimiento, los términos conservativos se cancelan y queda menos c por omega al cuadrado. Por eso la energía no aumenta. Si c es cero, se conserva; si c es positivo, disminuye o permanece momentáneamente constante cuando la velocidad angular es cero.

**Dirección visual para futura producción**

Construir H=½ω²+1−cosθ. Derivar en pantalla paso a paso: Hdot=ωω′+sinθ·θ′, sustituir y cancelar `−ω sinθ + sinθ ω`, quedando `−cω²`. Mostrar que Hdot≤0. Mantener el signo visible durante la cancelación.

**Qué debe comprenderse**

La derivada a lo largo de las trayectorias es Hdot=−cω²≤0.

**Formulación/datos que se mostrarán**

`H(θ,ω)=½ω²+1−cosθ; Hdot=−cω².`

## Escena 3 — Una función de Lyapunov no necesita ser la energía física

**Narración**

La idea se generaliza. Una función de Lyapunov es una medida escalar que vale cero en el equilibrio, es positiva alrededor y no aumenta a lo largo de las soluciones. Si su derivada es estrictamente negativa fuera del equilibrio, obtenemos una conclusión fuerte de convergencia local. Si solo es no positiva, sabemos que la función no crece, pero todavía no podemos asegurar que el estado converja al equilibrio: podría moverse dentro del conjunto donde la derivada es cero.

**Dirección visual para futura producción**

Cambiar el rótulo energía por “función candidata V”. Mostrar superficies de nivel alrededor de un equilibrio. Animar un punto descendiendo niveles; después mostrar una región plana donde Vdot=0 y el punto podría seguir moviéndose. Diferenciar positiva definida, definida negativa y semidefinida.

**Qué debe comprenderse**

V positiva definida y Vdot≤0 dan estabilidad; para convergencia asintótica se requiere información adicional.

**Formulación/datos que se mostrarán**

`V(0)=0, V(X)>0; Vdot(X)≤0; si Vdot<0 fuera del equilibrio, estabilidad asintótica local bajo hipótesis apropiadas.`

## Escena 4 — LaSalle examina el conjunto donde la energía deja de bajar

**Narración**

El principio de invariancia de LaSalle permite avanzar cuando la derivada es solo semidefinida. Se identifica el conjunto donde V prima vale cero y se busca la mayor parte de ese conjunto que permanece allí bajo la dinámica. En el oscilador amortiguado, V prima es cero cuando la velocidad vale cero. Pero si la posición no es cero, la aceleración vuelve a generar velocidad. El único conjunto invariante que queda es el equilibrio. Esa es la pieza que faltaba para concluir convergencia.

**Dirección visual para futura producción**

Mostrar `Vdot=−c v²` en el oscilador x′=v, v′=−x−cv. Resaltar la recta v=0; una partícula que está allí con x≠0 sale de la recta porque v′=−x. La mayor parte invariante queda solo en (0,0). No aplicar sin comentario ese mismo argumento al péndulo completo con múltiples equilibrios.

**Qué debe comprenderse**

LaSalle permite inferir convergencia al mayor conjunto invariante contenido en {Vdot=0}.

**Formulación/datos que se mostrarán**

`V=½(x²+v²), Vdot=−c v²; conjunto invariante máximo: (0,0) para c>0.`

## Escena 5 — Conservar energía no es lo mismo que calcularla sin error

**Narración**

En un sistema conservativo, la energía exacta permanece constante. Un integrador numérico genérico puede mostrar una deriva lenta cuando se simula durante mucho tiempo. Störmer–Verlet es un método simpléctico que respeta mejor la estructura geométrica del sistema hamiltoniano; no conserva exactamente la energía en cada paso, pero suele mantener su error acotado y oscilante durante largos intervalos. La estructura del método también importa.

**Dirección visual para futura producción**

Reproducir la comparación del Cuaderno 15 para x′=v, v′=−x, h=.1 y T=200. Graficar energía menos energía inicial y retrato de fase para RK4 y Störmer–Verlet. No decir que Verlet conserva exactamente la energía; mostrar desviación acotada frente a deriva de RK4 en esta realización.

**Qué debe comprenderse**

Los integradores geométricos pueden preservar cualitativamente mejor la dinámica a largo plazo sin conservar exactamente la energía.

**Formulación/datos que se mostrarán**

`Oscilador x′=v, v′=−x; h=0.1; T=200; E=½(x²+v²).`

## Escena 6 — Dos equilibrios se cruzan y cambian su estabilidad

**Narración**

Una bifurcación transcrítica ocurre cuando dos ramas de equilibrio se encuentran y, al cruzar un parámetro crítico, intercambian estabilidad. Para verlo usemos el modelo escalar x prima igual a r por x menos x al cuadrado. Sus equilibrios son cero y r: no son dos líneas paralelas, sino dos ramas que se cruzan en el origen del diagrama parámetro–estado. Si r es negativo, cero es estable y r es inestable; si r es positivo, ocurre lo contrario. En r igual a cero queda x prima igual a menos x al cuadrado. El equilibrio es no hiperbólico y, en toda la recta, semiestable: atrae desde x positivo y repele desde x negativo. Si x representa una población, el dominio físico x mayor o igual que cero debe decirse explícitamente.

**Dirección visual para futura producción**

Construir el diagrama (r,x*) con las ramas x*=0 y x*=r cruzándose en (0,0). Usar línea continua para estable y discontinua para inestable; sombrear x<0 como no físico cuando la variable representa población. En r=0, cambiar al retrato de fase de x′=−x²: flechas hacia el origen desde la derecha y alejándose hacia la izquierda. No representar todo el eje como equilibrio ni conservar las ramas x=0 y x=1 del modelo logístico anterior.

**Qué debe comprenderse**

La transcrítica requiere dos ramas que se intersectan y cambian su estabilidad; el punto crítico no se clasifica por linealización cuando la derivada es cero.

**Formulación/datos que se mostrarán**

`x′=r x−x²=x(r−x); x*=0, x*=r; f′(0)=r, f′(r)=−r; en r=0: x′=−x².`

## Escena 7 — Lyapunov certifica una rama; el simulador muestra otra bifurcación

**Narración**

Para r positivo, el equilibrio físicamente relevante x igual a r es estable. Tomemos la mitad del cuadrado de la distancia a ese equilibrio. Al derivarla sobre las trayectorias aparece menos x por la diferencia entre x y r al cuadrado. En una vecindad del equilibrio, x sigue siendo positivo: la función disminuye y solo deja de hacerlo en x igual a r. Eso demuestra convergencia local. El simulador complementario del curso presenta otra geometría, una bifurcación pitchfork: x prima igual a mu por x menos x al cubo. Su potencial tiene uno o dos mínimos según el signo de mu. Son dos bifurcaciones distintas; compararlas evita confundir sus diagramas.

**Dirección visual para futura producción**

Primero, sobre la rama x*=r con r>0, mostrar `V=½(x−r)²` y derivar `Vdot=−x(x−r)²≤0`; limitar la conclusión a una vecindad positiva del equilibrio. Después cambiar de modelo con un rótulo explícito: “simulador: pitchfork”. Mostrar `x′=μx−x³=−V′(x)` y `V(x)=x⁴/4−μx²/2`. Para μ<0 hay un mínimo en cero; para μ>0 aparecen dos mínimos en ±√μ y el origen es un máximo local. En μ=0 el origen sigue siendo asintóticamente estable aunque no hiperbólico, pues `Vdot=−x⁶≤0` y las trayectorias no nulas se acercan algebraicamente.

**Qué debe comprenderse**

Una función de Lyapunov certifica estabilidad bajo hipótesis explícitas; una bifurcación transcrítica y una pitchfork tienen geometrías distintas. El potencial del simulador es una función de Lyapunov para su propio modelo, no para el logístico/transcrítico anterior.

**Formulación/datos que se mostrarán**

`Transcrítica: V=½(x−r)², Vdot=−x(x−r)² (r>0, x>0). Pitchfork: x′=μx−x³; W=x⁴/4−μx²/2; Wdot=−(μx−x³)²≤0.`

## Escena 8 — Estabilidad es una afirmación con hipótesis

**Narración**

Una gráfica puede sugerir estabilidad, una linealización puede clasificar un equilibrio hiperbólico y una función de Lyapunov puede dar una demostración. Pero cada herramienta tiene condiciones. La derivada semidefinida puede requerir LaSalle; una bifurcación no hiperbólica exige estudiar términos no lineales; y una simulación finita no demuestra estabilidad por sí sola. En el Laboratorio 3 compararás evidencia computacional con argumentos de estabilidad.

**Dirección visual para futura producción**

Montaje con tres capas: retrato de fase, espectro local y función Lyapunov. Colocar debajo “observación numérica”, “criterio local”, “argumento de estabilidad”. Cerrar con una pregunta que obligue a identificar qué hipótesis falta.

**Qué debe comprenderse**

La conclusión de estabilidad debe indicar si es local/global, estable/asintótica y bajo qué hipótesis.

**Formulación/datos que se mostrarán**

`RA5; Cuaderno 15; Entrega 7; Laboratorio 3.`

## Duración orientativa

Narración: **572 palabras**; locución continua aproximada de 3.94 min a 145 palabras/min. Con 7 % de pausas y retenciones, referencia aproximada: **4.22 min**. No equivale a duración de edición.
