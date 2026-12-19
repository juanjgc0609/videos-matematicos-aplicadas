from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
IV = ROOT / "Matematicas_Aplicadas_IV/03_Experimentos_de_aprendizaje/Notebooks"


def find_book(number: int) -> Path:
    return next(IV.rglob(f"Cuaderno_{number:02d}_*.ipynb"))


def replace_heading(book: dict, heading: str, replacement: str) -> None:
    for cell in book["cells"]:
        if cell.get("cell_type") == "markdown" and "".join(cell.get("source", [])).startswith(heading):
            cell["source"] = replacement.splitlines(keepends=True)
            if cell["source"] and not cell["source"][-1].endswith("\n"):
                cell["source"][-1] += "\n"
            return
    raise LookupError(f"No se encontró {heading}")


book2_path = find_book(2)
book2 = json.loads(book2_path.read_text(encoding="utf-8"))
replace_heading(book2, "## 1. Prerrequisitos", r"""## 1. De las tasas de cambio a los modelos diferenciales

Una ecuación diferencial relaciona una función desconocida con una o más de sus derivadas. La función representa un estado que cambia: una temperatura, una concentración, una carga eléctrica o una población. La derivada expresa la tasa instantánea de ese cambio. A diferencia de una ecuación algebraica, cuya incógnita suele ser un número, aquí se busca una trayectoria completa.

En Matemáticas Aplicadas I se estudiaron integración, ecuaciones separables y el método de Euler para aproximar una solución. En este curso esas ideas se usan para formular e interpretar modelos. Conviene distinguir tres objetos: la ley diferencial que describe el cambio, el dato inicial que selecciona una trayectoria y el método numérico que calcula una aproximación en una malla finita.

Antes de modelar, identifique la variable independiente (t), el estado (y(t)), sus unidades y los parámetros. Compruebe que ambos lados de la ecuación tengan unidades de estado por unidad de tiempo. Una fórmula dimensionalmente inconsistente no describe el fenómeno propuesto, aunque pueda integrarse algebraicamente.""")
replace_heading(book2, "## 2. Problema de valor inicial", r"""## 2. Ecuaciones diferenciales y problemas de valor inicial

Una ecuación diferencial ordinaria (EDO) de primer orden puede escribirse en forma normal como

$$y'=f(t,y).$$

Es de primer orden porque la derivada de mayor orden que aparece es (y'). La variable (t) es independiente y (y(t)) es el estado que debe determinarse. Si (f) depende explícitamente de (t), la ecuación es no autónoma; si (f=f(y)), es autónoma. Es lineal cuando puede expresarse como (y'+p(t)y=q(t)). La linealidad describe la ecuación respecto de la función incógnita, no la forma de la gráfica de su solución.

La ecuación sola generalmente admite una familia de soluciones. Un problema de valor inicial (PVI) agrega el estado observado en un instante:

$$y'=f(t,y),\qquad y(t_0)=y_0.$$

La condición inicial fija el punto por el que debe pasar la trayectoria. En un modelo de enfriamiento, por ejemplo, (y(t)) puede ser la temperatura del objeto, (t) el tiempo, (T_a) la temperatura ambiente y (k>0) una constante con unidades de tiempo inverso. La ley de enfriamiento de Newton conduce a

$$T'=-k(T-T_a),\qquad T(0)=T_0.$$

Al separar variables e integrar se obtiene

$$T(t)=T_a+(T_0-T_a)e^{-kt}.$$

La solución satisface la ecuación porque su derivada es (-k(T_0-T_a)e^{-kt}), que también es (-k(T(t)-T_a)), y satisface la condición inicial porque (T(0)=T_0). Si (T_0>T_a), la temperatura disminuye hacia (T_a); si (T_0<T_a), aumenta hacia ese equilibrio. El modelo supone ambiente constante, parámetros constantes y ausencia de fuentes adicionales de energía. Si esos supuestos fallan, se requiere otra ecuación.

El término *solución* se refiere a una función definida en un intervalo, no a un valor aislado ni a una lista de muestras. Una gráfica o una tabla puede representar esa función, mientras que una integración numérica produce aproximaciones en puntos seleccionados.""")
replace_heading(book2, "## 3. Modelos y clasificación", r"""## 3. Construcción y clasificación de modelos

La formulación comienza con un balance físico. Para un tanque bien mezclado de volumen constante, con caudal de entrada (q), concentración de entrada (c_{mathrm{in}}) y salida de igual caudal, la cantidad de soluto (M(t)) cambia según

$$M'=q c_{\mathrm{in}}-q\frac{M}{V}.$$

El primer término es la entrada de soluto por unidad de tiempo y el segundo es la salida, cuya concentración coincide con la del tanque. Como (V) es constante, la concentración es (c=M/V). El balance deja explícitos el estado, los parámetros y las hipótesis de mezcla perfecta y volumen constante. Cambiar cualquiera de esos supuestos modifica el modelo.

Las EDO se clasifican por propiedades que sugieren métodos distintos. El orden es el de la derivada de mayor orden. Una ecuación es autónoma cuando no depende explícitamente de (t), y lineal cuando la función incógnita y sus derivadas solo aparecen en primer grado y no se multiplican entre sí. La ecuación (y'+p(t)y=q(t)) es lineal; (y'=y(1-y/K)) es autónoma y no lineal. Las ecuaciones separables admiten una reorganización (g(y)\,dy=h(t)\,dt), siempre que las divisiones realizadas no eliminen soluciones de equilibrio.

La clasificación no es un fin en sí mismo. Una ecuación lineal de primer orden puede resolverse mediante factor integrante; una autónoma escalar permite localizar equilibrios y analizar el signo de (y'); una ecuación separable puede integrarse explícitamente. En cada caso se deben conservar las condiciones iniciales y revisar las soluciones constantes que se puedan perder al separar variables.

Antes de resolver, redacte qué representa cada variable, cuáles son sus unidades, de qué datos se estiman los parámetros y durante qué intervalo las hipótesis son plausibles. Una solución puede ser matemáticamente correcta y, sin embargo, carecer de significado físico fuera de ese intervalo.""")
replace_heading(book2, "## 4. Métodos numéricos", r"""## 4. Aproximación numérica de una trayectoria

Cuando la solución exacta no está disponible o resulta costosa, un método numérico construye valores aproximados (y_n\approx y(t_n)). El método de Euler usa la pendiente al comienzo del paso:

$$y_{n+1}=y_n+h f(t_n,y_n),\qquad t_{n+1}=t_n+h.$$

Geométricamente, avanza una distancia horizontal (h) siguiendo la recta tangente en ((t_n,y_n)). La aproximación tiene error global de primer orden bajo regularidad suficiente. Reducir el paso suele mejorarla, pero aumenta el número de evaluaciones y no elimina los errores de modelo ni el redondeo.

Un solucionador adaptativo como `solve_ivp` estima el error local y modifica el tamaño de paso para respetar tolerancias. Entre sus métodos explícitos están RK45 y DOP853; Radau y BDF son opciones implícitas que suelen ser preferibles ante rigidez. Las tolerancias no son una cota garantizada del error global. La elección debe considerar la escala temporal, la precisión requerida, el costo de evaluar (f) y la importancia física de la salida.

Los métodos de Heun y Runge–Kutta de cuarto orden se desarrollan paso a paso en el Cuaderno 5. Aquí basta reconocer que el paso puede evaluarse comparando la trayectoria con una solución exacta conocida, una referencia de alta precisión o un balance físico. Si no existe referencia, se deben reportar estimadores y estudios de refinamiento sin presentarlos como error verdadero.""")
book2_path.write_text(json.dumps(book2, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")

book5_path = find_book(5)
book5 = json.loads(book5_path.read_text(encoding="utf-8"))
replace_heading(book5, "## 1. Aplicaciones", r"""## 1. De un modelo continuo a una aproximación por pasos

Muchos procesos de ingeniería se describen mediante una tasa instantánea. En una descarga eléctrica, la corriente modifica la carga del capacitor; en enfriamiento, la diferencia entre la temperatura del objeto y la del ambiente determina la tasa; en crecimiento poblacional, la población presente interviene en su propio cambio. Una vez construido un PVI (y'=f(t,y)), un integrador aproxima su trayectoria en instantes separados por un paso (h).

Los métodos de un paso parten de ((t_n,y_n)) y producen (y_{n+1}). Euler utiliza una sola pendiente, evaluada al comienzo del intervalo. Su simplicidad lo hace útil como referencia, pero la pendiente puede cambiar significativamente durante un paso. Heun estima primero el extremo con Euler y luego corrige el avance usando el promedio de la pendiente inicial y la pendiente predicha. Runge–Kutta de cuarto orden (RK4) combina cuatro pendientes para capturar mejor la variación dentro del paso.

La aplicación debe mantener trazabilidad entre modelo y cálculo: declare unidades, datos iniciales, parámetros, intervalo y supuestos; compruebe si existe una solución exacta o un equilibrio; y compare los métodos con una medida de error adecuada. Una aproximación de alta precisión a un modelo inadecuado sigue siendo una predicción inadecuada.""")
replace_heading(book5, "## 2. Heun", r"""## 2. Métodos de Heun y Runge–Kutta de cuarto orden

### Método de Heun: predicción y corrección

Para el PVI (y'=f(t,y)), (y(t_n)=y_n), el método de Euler predice

$$y_{n+1}^{\mathrm{pred}}=y_n+h f(t_n,y_n).$$

La pendiente puede variar entre (t_n) y (t_{n+1}). Heun evalúa entonces una segunda pendiente al final del intervalo, en el valor predicho, y usa el promedio:

$$k_1=f(t_n,y_n),\qquad k_2=f(t_n+h,y_n+h k_1),$$

$$y_{n+1}=y_n+\frac{h}{2}(k_1+k_2).$$

Geométricamente, se traza primero la tangente inicial para estimar el extremo y se corrige la trayectoria con la pendiente media entre los extremos. La regla del trapecio aplicada a la integral (y(t_{n+1})=y(t_n)+\int_{t_n}^{t_{n+1}} f(t,y(t))\,dt) explica el promedio. Al comparar la expansión de Taylor exacta con la fórmula del método, los términos hasta (h^2) coinciden. Por ello el error local de truncamiento es (O(h^3)) y, en un intervalo fijo y bajo suavidad y estabilidad apropiadas, el error global es (O(h^2)).

### RK4: cuatro muestras ponderadas de la pendiente

El método clásico RK4 estima la pendiente en el inicio, dos posiciones intermedias y el extremo predicho:

$$\begin{aligned}
k_1&=f(t_n,y_n),\\
k_2&=f\!\left(t_n+\frac h2,y_n+\frac h2k_1\right),\\
k_3&=f\!\left(t_n+\frac h2,y_n+\frac h2k_2\right),\\
k_4&=f(t_n+h,y_n+hk_3),\\
y_{n+1}&=y_n+\frac h6(k_1+2k_2+2k_3+k_4).
\end{aligned}$$

Las dos pendientes centrales reciben peso doble porque describen el interior del intervalo, mientras que los extremos reciben peso simple. Los coeficientes se obtienen al exigir que la expansión del método reproduzca la serie de Taylor de la solución hasta los términos de grado cuatro. El error local es entonces (O(h^5)) y el global (O(h^4)) para soluciones suficientemente suaves. Cada paso requiere cuatro evaluaciones de (f), frente a dos en Heun. La ganancia de precisión puede compensar ese costo cuando las evaluaciones son moderadas y el problema no está limitado por rigidez.

### Ejemplo calculado

Considere (y'=-y), (y(0)=1), en un paso de longitud (h=0.5). La solución exacta es (y(t)=e^{-t}), de modo que (y(0.5)=e^{-0.5}\approx0.606531). Euler da (y_1=1+0.5(-1)=0.5). En Heun, la predicción es (y_1^{\mathrm{pred}}=0.5), con pendiente final predicha (-0.5); por tanto (y_1=1+0.25(-1-0.5)=0.625). El error absoluto es aproximadamente (1.85\times10^{-2}).

Para RK4, (k_1=-1), (k_2=-0.75), (k_3=-0.8125) y (k_4=-0.59375). La combinación ponderada da (y_1\approx0.606771), con error absoluto (2.40\times10^{-4}). En este ejemplo ambos métodos siguen la tendencia decreciente, pero RK4 se acerca más al valor exacto con un solo paso. Esto no establece que RK4 siempre sea mejor: la estabilidad, el costo de (f), las tolerancias y la rigidez pueden cambiar la decisión.""")
replace_heading(book5, "## 3. Control adaptativo", r"""## 3. Control adaptativo, rigidez y eventos

Un paso fijo usa el mismo (h) en todo el intervalo. Esto facilita el análisis del error, pero puede desperdiciar evaluaciones en regiones suaves y ser insuficiente donde la solución cambia rápidamente. Los métodos adaptativos comparan aproximaciones de distinto orden para estimar el error local, aceptan o rechazan el paso y ajustan (h). En `solve_ivp`, `rtol` controla la escala relativa y `atol` fija una escala absoluta mínima, particularmente importante cuando un componente se acerca a cero.

La rigidez aparece cuando conviven escalas temporales muy diferentes y un método explícito necesita pasos pequeños por estabilidad, aunque la solución que interesa cambie lentamente. En ese caso, disminuir el paso explícito hasta obtener una curva suave puede ser mucho más costoso que usar un método implícito, como Radau o BDF. El orden por sí solo no determina la eficiencia.

Un evento es una condición (g(t,y)=0) que se desea localizar durante la integración, como el cruce de un umbral de temperatura. El solucionador interpola la trayectoria para estimar el instante del cruce. Conviene verificar la dirección del evento, posibles cruces múltiples y la resolución temporal; una malla de salida gruesa no impide que el integrador interno encuentre un evento, pero puede ocultar detalles al graficar.""")
book5_path.write_text(json.dumps(book5, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("Desarrollados los capítulos de PVI y de Heun/RK4 en Aplicadas IV.")
