# Claves docentes — Jornadas de Solución de Problemas

**Matemáticas Aplicadas IV · Código 11357–CFT · Universidad Icesi**  
**Documento reservado para el equipo docente. No distribuir con los cuadernos de estudiantes.**

Las soluciones se presentan como criterios de respuesta, no como únicas redacciones aceptables. Se recomienda asignar puntaje por el razonamiento matemático, la interpretación de los resultados y la identificación de los supuestos. Una respuesta numérica sin justificación no debe recibir automáticamente todo el puntaje.

---

# Primera Jornada: EDO de primer orden y métodos de orden superior

## Tarea A — Resolver e interpretar una EDO lineal (15 puntos)

Se considera

\[
y'+2y=4,\qquad y(0)=1.
\]

La solución general es

\[
y(t)=2+Ce^{-2t}.
\]

Al imponer la condición inicial se obtiene \(1=2+C\), de modo que \(C=-1\) y

\[
\boxed{y(t)=2-e^{-2t}.}
\]

**1. Equilibrio (4 puntos).** El equilibrio satisface \(4-2y_*=0\), por lo que \(\boxed{y_*=2}\). Puede comprobarse sustituyendo una solución constante en la ecuación. Puntaje completo por planteamiento y valor correctos.

**2. Comportamiento (4 puntos).** Como \(y'(t)=4-2y(t)\), para \(y(0)=1<2\) la derivada inicial es positiva. La solución aumenta monótonamente y se aproxima asintóticamente a 2 desde abajo. El factor \(e^{-2t}\) decae a cero. No alcanza el equilibrio en tiempo finito.

**3. Factor integrante (4 puntos).** Para \(y'+p(t)y=q(t)\), el factor integrante es \(\mu(t)=e^{\int p(t)\,dt}\). Aquí \(\mu(t)=e^{2t}\). Al multiplicar la ecuación,

\[
(e^{2t}y)'=4e^{2t},
\]

el lado izquierdo se convierte en una derivada de producto; integrar permite recuperar la solución. Se valora que el estudiante explique la transformación, no solo escriba la fórmula.

**4. Condición inicial (3 puntos).** Especifica el estado del sistema en un instante y selecciona una solución particular de la familia de soluciones. En el contexto del modelo, establece que al iniciar la observación el estado vale 1.

## Tarea B — Comparar Heun y RK4 (15 puntos)

La ecuación de prueba es \(y'=\lambda y\), con \(z=\lambda h=-1\). Los factores de amplificación son:

- Euler explícito: \(R_E(z)=1+z\), así que \(R_E(-1)=0\).
- Heun explícito (trapecio explícito): \(R_H(z)=1+z+z^2/2\), así que \(R_H(-1)=1/2\).
- RK4 clásico: \(R_4(z)=1+z+z^2/2+z^3/6+z^4/24\), así que \(R_4(-1)=3/8=0.375\).

**1. Factores (4 puntos).** Un punto por cada fórmula correcta y un punto por los tres valores correctos, admitiendo distribución parcial.

Después de cinco pasos, los valores suministrados son Euler 0, Heun 0.03125 y RK4 0.00741577; el valor exacto es 0.00673795.

**2. Errores absolutos (4 puntos).**

\[
\begin{aligned}
E_E&=|0-0.00673795|=0.00673795,\\
E_H&=|0.03125-0.00673795|=0.02451205,\\
E_{RK4}&=|0.00741577-0.00673795|=0.00067782.
\end{aligned}
\]

RK4 es el más cercano a la solución exacta en este experimento.

**3. Estabilidad frente a precisión (4 puntos).** Para la ecuación de prueba, la estabilidad lineal estricta requiere \(|R(z)|<1\). Euler da \(|R(-1)|=0<1\), por lo que el modo no crece numéricamente. Sin embargo, anula la solución después del primer paso, mientras que la solución exacta conserva el valor \(e^{-1}\) tras cada paso. El método es estable para este valor de \(z\), pero el paso es demasiado grande para aproximar con precisión la dinámica. Estabilidad no equivale a exactitud.

**4. Orden de convergencia (3 puntos).** Repetir la integración con pasos sucesivamente menores, calcular el error final frente a la solución exacta y representar \(\log(E(h))\) frente a \(\log(h)\). En el régimen asintótico, las pendientes esperadas son aproximadamente 2 para Heun y 4 para RK4, pues sus errores globales son \(O(h^2)\) y \(O(h^4)\), respectivamente. Se acepta una explicación equivalente basada en cocientes de error al reducir el paso a la mitad.

## Tarea C — Tolerancias y control adaptativo (20 puntos)

**1. Interpretación de `rtol` y `atol` (4 puntos).** Controlan el error local estimado en una escala que, para una componente escalar, es aproximadamente

\[
\mathrm{atol}+\mathrm{rtol}|y|.
\]

`atol` fija una escala absoluta relevante cerca de cero; `rtol` controla la precisión relativa cuando la magnitud de la solución es significativa. En sistemas, el integrador combina las escalas por componente en una norma ponderada.

**2. Ventaja de métodos implícitos (4 puntos).** En un problema rígido, un método explícito puede requerir pasos muy pequeños por restricciones de estabilidad, incluso cuando la solución visible varía lentamente. Métodos implícitos como Radau o BDF suelen tener regiones de estabilidad más adecuadas y pueden avanzar con pasos mayores. Cada paso implícito, sin embargo, cuesta más porque requiere resolver sistemas algebraicos y posiblemente evaluar o factorizar Jacobianas.

**3. Comparación de resultados (4 puntos).** No basta con `nfev`. En la tabla, RK45 requiere 2270 evaluaciones y tiene error máximo \(6.772\times10^{-7}\); Radau requiere 398 evaluaciones, 46 factorizaciones y tiene error \(1.528\times10^{-5}\); BDF requiere 240 evaluaciones, 28 factorizaciones y tiene error \(9.743\times10^{-7}\). RK45 presenta el menor error máximo de los tres en esta malla; BDF utiliza menos evaluaciones que los otros métodos implícitos/estudiados en este experimento. Radau usa 54 pasos aceptados y BDF 113. La comparación no establece superioridad universal: depende de la tolerancia y del problema. La elección depende de la tolerancia requerida y del costo computacional total, no de una sola cifra.

**4. Evento numérico (4 puntos).** Ejemplo: detectar cuando la temperatura de un equipo alcanza un umbral de seguridad, cuando una concentración cruza un límite o cuando una trayectoria alcanza una superficie. Se define una función de evento \(g(t,y)\) cuya raíz marca el cruce, por ejemplo \(g(t,y)=T(t)-T_{\max}\). En `solve_ivp` se entrega esa función mediante `events`; se puede configurar el sentido del cruce (`direction`) y detener la integración (`terminal`).

**5. Error local y global (4 puntos).** `rtol` y `atol` no son una cota directa del error global en todo instante. El control se aplica a estimaciones locales durante pasos adaptativos; los errores se acumulan y propagan, y la solución reportada en una malla externa puede incluir interpolación densa. El error máximo de la tabla se compara contra una solución exacta en una malla común, mientras que el controlador usa estimadores locales y una norma interna. No se espera igualdad numérica entre esas cantidades.

---

# Segunda Jornada: sistemas lineales, espectro y estabilidad numérica

## Tarea A — Clasificar un sistema lineal (15 puntos)

\[
A=\begin{pmatrix}-1&0\\0&-3\end{pmatrix},\qquad X'=AX.
\]

**1. Valores propios (3 puntos).** Al ser diagonal, los valores propios son \(\lambda_1=-1\) y \(\lambda_2=-3\).

**2. Clasificación (4 puntos).** Ambos valores propios son reales y negativos. El origen es un nodo estable (sumidero) y es asintóticamente estable.

**3. Solución (4 puntos).** Para \(X(0)=(1,2)^T\), las componentes satisfacen \(x'=-x\), \(y'=-3y\), de donde

\[
\boxed{X(t)=\begin{pmatrix}e^{-t}\\2e^{-3t}\end{pmatrix}.}
\]

**4. Interpretación (4 puntos).** Ambas componentes decaen a cero. La segunda decae más rápidamente por su tasa exponencial 3; a largo plazo la dinámica queda dominada por el modo lento \(e^{-t}\), salvo que su coeficiente inicial sea cero.

## Tarea B — La discretización puede cambiar el comportamiento (15 puntos)

Para Euler explícito aplicado a \(y'=-20y\), el factor es \(R=1-20h\).

**1. Factores (4 puntos).** Para \(h=0.05\), \(R=1-1=0\). Para \(h=0.15\), \(R=1-3=-2\).

**2. Estabilidad (4 puntos).** El primer paso satisface \(|R|=0<1\); el segundo no, pues \(|R|=2>1\).

**3. Explicación (4 puntos).** La solución exacta decae como \(e^{-20t}\). Con \(h=0.15\), Euler multiplica cada paso por −2: alterna el signo y duplica la magnitud, creando una oscilación creciente artificial. La inestabilidad es de la discretización, no del sistema continuo.

**4. Método implícito (3 puntos).** Ejemplo: Euler implícito tiene factor \(R(z)=1/(1-z)\); para \(z=-3\), \(R=1/4\), estable. También se acepta Radau IIA o BDF, explicando que sus propiedades de estabilidad favorecen la integración de problemas rígidos.

## Tarea C — Sistemas masa-resorte y estabilidad (20 puntos)

Los valores propios son \(-0.2\pm3i\).

**1. Clasificación (4 puntos).** La parte real negativa implica un foco estable o espiral hacia el origen. El equilibrio es asintóticamente estable.

**2. Interpretación (4 puntos).** La parte real \(-0.2\) determina la envolvente de decaimiento \(e^{-0.2t}\). La parte imaginaria de magnitud 3 determina la frecuencia angular de oscilación (aproximadamente 3 radianes por unidad de tiempo); el periodo es \(2\pi/3\).

**3. Parte real cero (4 puntos).** En el sistema lineal ideal con un par simple de valores propios puramente imaginarios, las soluciones son oscilatorias y acotadas: se tiene un centro lineal, estable en sentido de Lyapunov pero no asintóticamente estable. El amortiguamiento no produce decaimiento. En un sistema no lineal, la linealización con parte real cero puede ser inconclusa y deben examinarse términos no lineales u otros argumentos.

**4. Exponencial matricial (4 puntos).** La solución del sistema lineal constante es

\[
X(t)=e^{At}X(0).
\]

La descomposición espectral (cuando es diagonalizable) expresa la solución como combinación de modos exponenciales asociados a los valores propios; los valores propios dados producen factores \(e^{(-0.2\pm3i)t}\), equivalentes a una oscilación amortiguada.

**5. Información computacional (4 puntos).** Además de una gráfica: matriz y parámetros, condición inicial, método, paso o tolerancias (`rtol`, `atol`), número de evaluaciones de la función y del Jacobiano (`nfev`, `njev`), factorizaciones (`nlu`) si aplica, comprobación del error frente a solución exacta o referencia, y escalas/unidades. Se acepta un conjunto equivalente que permita reproducir y evaluar la simulación.

---

# Tercera Jornada: sistemas no lineales, Hamiltonianos y Lyapunov

## Tarea A — Equilibrios, linealización y competencia (15 puntos)

**1. Modelo logístico (3 puntos).** Para \(f(x)=x(1-x)\), los equilibrios son \(x=0\) y \(x=1\). La derivada es \(f'(x)=1-2x\): \(f'(0)=1>0\), así que 0 es inestable; \(f'(1)=-1<0\), así que 1 es localmente asintóticamente estable.

**2. Equilibrios de frontera e interior (4 puntos).** Para

\[
\dot x=x(1-x-\tfrac12y),\qquad
\dot y=y(1-y-\tfrac14x),
\]

se obtienen los equilibrios de frontera \((0,0)\), \((1,0)\) y \((0,1)\). En el interior se resuelve

\[
x+\frac12y=1,\qquad \frac14x+y=1.
\]

De la primera, \(x=1-y/2\). Sustituyendo en la segunda,

\[
\frac14(1-y/2)+y=1
\Longrightarrow \frac78y=\frac34
\Longrightarrow y=\frac67,
\]

y por tanto \(x=4/7\). El equilibrio interior es \((4/7,6/7)\approx(0.5714,0.8571)\).

**3. Clasificación local (4 puntos).** Según los valores propios suministrados:

| Equilibrio | Valores propios | Clasificación |
|---|---|---|
| \((0,0)\) | \(1,1\) | Nodo inestable (fuente) |
| \((1,0)\) | \(-1,0.75\) | Punto silla |
| \((0,1)\) | \(0.5,-1\) | Punto silla |
| \((4/7,6/7)\) | \(-1,-3/7\) | Nodo estable (sumidero) |

**4. Coexistencia (2 puntos).** En el equilibrio interior ambas poblaciones son positivas y sus tasas instantáneas de cambio son cero. La estabilidad local sugiere que estados iniciales suficientemente próximos retornan a ese equilibrio; es una conclusión local.

**5. Alcance (2 puntos).** La Jacobiana describe la dinámica linealizada cerca del equilibrio. Su clasificación no prueba por sí sola el comportamiento de todas las condiciones iniciales, la existencia de otras regiones invariantes, ni la ausencia de bifurcaciones o límites globales. Para conclusiones globales se necesitan argumentos adicionales.

## Tarea B — Conservación frente a disipación (15 puntos)

La energía del péndulo ideal, en las unidades elegidas, es

\[
H(\theta,\omega)=\frac12\omega^2+1-\cos\theta.
\]

**1. Energía constante (4 puntos).** Si \(c=0\), el sistema satisface \(\dot\theta=\omega\), \(\dot\omega=-\sin\theta\). Por regla de la cadena,

\[
\dot H=\omega\dot\omega+\sin\theta\dot\theta
=\omega(-\sin\theta)+\sin\theta\omega=0.
\]

Las trayectorias permanecen sobre curvas de nivel de \(H\); no hay pérdida neta de energía en el modelo ideal.

**2. Energía decreciente (4 puntos).** Si hay amortiguamiento \(c>0\), \(\dot\omega=-\sin\theta-c\omega\), luego

\[
\dot H=\omega(-\sin\theta-c\omega)+\sin\theta\omega=-c\omega^2\leq0.
\]

La energía no aumenta y disminuye cuando \(\omega\ne0\). El amortiguamiento disipa energía mecánica.

**3. Deriva con RK4 (4 puntos).** RK4 es un integrador de orden alto, pero no es simpléctico. En una simulación hamiltoniana de largo plazo, sus errores de fase y amplitud pueden acumularse y causar deriva en la energía numérica. El orden alto no garantiza conservación exacta de invariantes geométricos.

**4. Störmer–Verlet (3 puntos).** Es un método simpléctico apropiado para Hamiltonianos separables. Preserva la estructura simpléctica y suele conservar una energía modificada cercana a la original durante tiempos largos, con buen comportamiento cualitativo. No conserva necesariamente la energía física exacta en cada paso.

## Tarea C — Función de Lyapunov (20 puntos)

Se propone \(V(x,y)=x^2+y^2\) y \(\dot V=-2x^2-4y^2\).

**1. Propiedades (4 puntos).** \(V(0,0)=0\), \(V(x,y)>0\) para todo \((x,y)\ne(0,0)\); es positiva definida. Además, \(V\to\infty\) cuando \(\|(x,y)\|\to\infty\), por lo que es radialmente no acotada.

**2. Conclusión del signo (5 puntos).** \(\dot V<0\) para todo punto distinto del origen: es negativa definida. Si las condiciones se cumplen en un entorno del equilibrio y el campo tiene la regularidad requerida, el teorema directo de Lyapunov implica estabilidad asintótica local. Si las condiciones se cumplen globalmente y las soluciones son completas hacia adelante, la propiedad radialmente no acotada permite concluir estabilidad asintótica global.

**3. No tiene que ser energía física (3 puntos).** Una función de Lyapunov es una función escalar construida para medir desviación respecto del equilibrio y cuyo cambio a lo largo de las trayectorias permite probar estabilidad. Puede ser una función matemática auxiliar; no necesita representar energía, masa ni otra magnitud física observable.

**4. Información para estabilidad global (4 puntos).** Se debe comprobar que la positividad y el signo de \(\dot V\) valen en todo el dominio relevante, que \(V\) es radialmente no acotada (o que sus subniveles son compactos) y que las soluciones existen para todo tiempo futuro. Si \(\dot V\) es solo semidefinida, debe estudiarse el mayor conjunto invariante dentro de \(\{\dot V=0\}\), por ejemplo mediante LaSalle.

**5. Simulación y prueba (4 puntos).** Una simulación puede mostrar trayectorias que se acercan al equilibrio y verificar numéricamente que \(V\) disminuye para condiciones iniciales ensayadas. Sin embargo, explora un conjunto finito de condiciones y pasos; no prueba el comportamiento de todas las soluciones ni la desigualdad para todo el dominio. La demostración procede de las propiedades analíticas de \(V\) y \(\dot V\).

---

## Orientaciones generales para la calificación

- Acepte notaciones equivalentes siempre que sean consistentes.
- En cálculos numéricos, tolere diferencias de redondeo razonables.
- Otorgue puntaje parcial si el estudiante plantea correctamente el método, aun cuando cometa un error aritmético posterior.
- No otorgue el puntaje completo a una clasificación sin justificar qué implica el signo de la parte real de los valores propios.
- En problemas numéricos, valore que el estudiante distinga estabilidad, precisión, costo computacional y error global.
- En los argumentos de Lyapunov, no confunda estabilidad con estabilidad asintótica ni una condición local con una global.
