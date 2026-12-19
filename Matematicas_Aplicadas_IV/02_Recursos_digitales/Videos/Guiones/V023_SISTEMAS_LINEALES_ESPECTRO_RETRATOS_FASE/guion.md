# V023 — El movimiento completo está escondido en una matriz

**Curso:** Matemáticas Aplicadas IV · **Unidad:** U2
**ID curricular estable:** `VID-MAIV-U2-01`
**RA:** RA3
**Bloque:** Sistemas lineales de EDO: espectro, retratos de fase y estabilidad
**Material:** Cuadernos 6–10: sistemas vectoriales, sistemas lineales planos, autovalores, retratos de fase y masa–resorte
**Laboratorio:** Laboratorio 2 — Sistemas lineales, estabilidad y rigidez
**Entrega vinculada:** Entrega 3 — Sistemas lineales y espectro; Entrega 4 — Retratos de fase y Euler vectorial
**Simulador:** simulador_sistemas_lineales.html
**Estado:** guion escrito; no hay voz, escena animada ni render en esta entrega.

## Pregunta narrativa

¿Cómo puede la misma estructura mecánica pasar de oscilar a regresar sin oscilación, y qué tienen que ver esos cambios con los autovalores de una matriz?

## Propósito didáctico

Construir la representación matricial de sistemas lineales de EDO, interpretar autovalores y autovectores geométricamente y clasificar nodos, focos, centros, sillas y casos repetidos mediante retratos de fase y lectura física.

## Escena 1 — Una masa no tiene una sola variable de estado

**Narración**

Una masa unida a un resorte se desplaza, se detiene, cruza el equilibrio y quizá vuelve a pasar por él. Si solo conocemos su posición, no sabemos si está avanzando hacia la derecha o regresando hacia la izquierda. Necesitamos también su velocidad. La posición y la velocidad forman el estado del sistema. Con ellas podemos describir el movimiento completo en un punto del plano, no solo una curva contra el tiempo.

**Dirección visual para futura producción**

Mostrar masa y resorte del Cuaderno 10. La masa pasa por x=0 dos veces: en una va a la derecha y en otra a la izquierda. Congelar ambos instantes y revelar velocidades distintas. Ejes x(t) y v(t) como dos componentes del estado.

**Qué debe comprenderse**

Para describir el movimiento de segundo orden como sistema de primer orden se necesitan posición y velocidad.

**Formulación/datos que se mostrarán**

`Estado X=(x,v); m x″+βx′+kx=0.`

## Escena 2 — Newton convierte las fuerzas en una ley de estado

**Narración**

La fuerza del resorte apunta en sentido contrario al desplazamiento y la fuerza de amortiguamiento se opone a la velocidad. Con la segunda ley de Newton, la suma de fuerzas determina la aceleración. Si definimos v como la derivada de x, obtenemos dos ecuaciones de primer orden: una para la posición y otra para la velocidad. La matriz reúne cómo cada variable influye sobre la tasa de cambio de ambas.

**Dirección visual para futura producción**

Dibujar fuerzas del resorte `−kx`, amortiguador `−βv` y, si se activa, fuerza externa. Transformar m x″+βx′+kx=F(t) en X′=AX+g(t), con X=(x,v). Mantener cada signo junto a su fuerza, y el parámetro m como divisor de la aceleración.

**Qué debe comprenderse**

La forma matricial no cambia la dinámica; organiza el acoplamiento entre variables de estado.

**Formulación/datos que se mostrarán**

`A=[[0,1],[-k/m,-β/m]]; g(t)=(0,F(t)/m).`

## Escena 3 — Los autovalores son las tasas naturales del sistema

**Narración**

Si retiramos la fuerza externa, el sistema se escribe X prima igual a A por X. Buscamos modos que cambien de forma exponencial: un vector propio conserva su dirección y su amplitud se multiplica por una exponencial cuyo exponente es el autovalor. Los autovalores indican si un modo crece, decae u oscila. La matriz no solo contiene coeficientes: su espectro organiza los movimientos que el sistema puede combinar.

**Dirección visual para futura producción**

Mostrar un vector en dirección propia que se estira o contrae sin cambiar de orientación. Después superponer dos modos. Introducir `e^{λt}` y `Av=λv`, luego el polinomio característico de A. No tratar un autovalor como si fuera por sí mismo una trayectoria completa.

**Qué debe comprenderse**

Los modos propios explican la dinámica lineal homogénea y la solución combina sus contribuciones.

**Formulación/datos que se mostrarán**

`X′=AX; modo X(t)=v e^{λt}; solución general según estructura espectral.`

## Escena 4 — Un mismo resorte puede ser centro, foco o nodo

**Narración**

En el modelo del cuaderno, m vale uno y k vale cuatro. Si no hay amortiguamiento, la energía no se disipa y el retrato de fase forma órbitas cerradas: aparece un centro. Con amortiguamiento crítico, la respuesta regresa al equilibrio sin oscilaciones; con amortiguamiento mayor, aparecen dos modos reales de decaimiento y un nodo estable. El parámetro de amortiguamiento cambia el tipo de autovalores y, con ello, la geometría de la trayectoria.

**Dirección visual para futura producción**

Mantener la misma masa y resorte; variar β de 0 a 4 y a 5. Mostrar: β=0, autovalores ±2i y órbitas cerradas; β=4, raíz doble −2 y caso crítico (matriz defectiva/Jordan); β=5, autovalores −1 y −4, nodo estable. Las unidades son las del modelo del cuaderno; los valores se presentan como escenarios del simulador, no como mediciones.

**Qué debe comprenderse**

La transición entre centro, respuesta crítica y nodo se explica mediante el cambio del espectro.

**Formulación/datos que se mostrarán**

`m=1, k=4; β=0,4,5; λ: ±2i; −2 doble; −1,−4.`

## Escena 5 — Una parte real decide si la espiral entra o sale

**Narración**

Cuando aparecen autovalores complejos conjugados, la parte imaginaria describe la frecuencia de la rotación y la parte real determina si la amplitud crece o decrece. Si la parte real es negativa, las trayectorias espiralan hacia el equilibrio; si es positiva, se alejan. Si es cero en el sistema lineal ideal, las órbitas pueden ser cerradas. No basta con decir “hay números complejos”: importa dónde se ubican en el plano complejo.

**Dirección visual para futura producción**

Mostrar el plano complejo. Un par λ=α±iω se mueve horizontalmente al cambiar α y verticalmente al cambiar ω. Con α<0 la espiral entra; α>0 sale; α=0 produce centro en el caso apropiado. Incluir la matriz del cuaderno `[[2,8],[-1,-2]]`, con λ=±2i, como ejemplo matemático separado del sistema mecánico.

**Qué debe comprenderse**

Parte real y parte imaginaria de los autovalores controlan crecimiento/decaimiento y oscilación, respectivamente.

**Formulación/datos que se mostrarán**

`λ=α±iω; ejemplo del cuaderno A=[[2,8],[-1,-2]], λ=±2i.`

## Escena 6 — Un autovalor repetido no cuenta toda la historia

**Narración**

Si el mismo autovalor aparece dos veces, todavía debemos mirar cuántos vectores propios independientes tiene la matriz. Si tiene dos, la solución combina dos direcciones propias. Si solo tiene una, aparece un bloque de Jordan y la solución incorpora un factor tiempo multiplicando la exponencial. Ese término cambia la forma del transitorio; ignorarlo puede producir un retrato de fase equivocado.

**Dirección visual para futura producción**

Comparar dos matrices con el mismo autovalor doble: una diagonalizable y otra defectiva. En la segunda, animar una dirección propia y una componente generalizada; aparece `t e^{λt}`. Con λ<0, todo decae, pero la trayectoria puede tener un transitorio distinto.

**Qué debe comprenderse**

La multiplicidad algebraica no garantiza una base de autovectores; la estructura de Jordan también importa.

**Formulación/datos que se mostrarán**

`Caso diagonalizable vs bloque de Jordan; término t e^{λt}.`

## Escena 7 — La fuerza externa separa transitorio y respuesta forzada

**Narración**

Cuando actúa una fuerza periódica, la solución tiene una parte homogénea que recoge las condiciones iniciales y una respuesta forzada por la entrada. Los autovalores describen el transitorio natural; la frecuencia de la fuerza determina cómo se alimenta el movimiento. Por eso un sistema puede olvidar gradualmente su estado inicial y, al mismo tiempo, mantener una oscilación impuesta desde afuera. El retrato de fase ayuda a distinguir ambas etapas.

**Dirección visual para futura producción**

Activar F0 cos(Ωt) en el simulador de masa–resorte. Mostrar primero transitorio y luego respuesta forzada. No afirmar resonancia sin mostrar un barrido de Ω y la respuesta correspondiente. Las trayectorias en x-v se comparan con la gráfica temporal.

**Qué debe comprenderse**

Los autovalores describen la parte libre; la entrada externa añade una respuesta particular.

**Formulación/datos que se mostrarán**

`m x″+βx′+kx=F0 cos(Ωt); separación homogénea/forzada.`

## Escena 8 — Leer el espectro permite anticipar el retrato

**Narración**

En el Laboratorio 2 variarás matrices, condiciones iniciales y parámetros mecánicos. La predicción no debe empezar por adivinar la curva: primero se lee el espectro, después se construye el retrato de fase y finalmente se interpreta qué parte del movimiento representa el transitorio. La matriz convierte un conjunto de ecuaciones en una estructura que podemos analizar antes de simular.

**Dirección visual para futura producción**

Cerrar con flujo `modelo → A → autovalores/autovectores → retrato de fase → interpretación física`. Dejar una matriz sin resolver en pantalla y preguntar qué tipo de retrato anticiparía el estudiante.

**Qué debe comprenderse**

El espectro guía la interpretación cualitativa y la elección de condiciones iniciales que conviene explorar.

**Formulación/datos que se mostrarán**

`RA3; Laboratorio 2; Entrega 3 y 4; simulador_sistemas_lineales.html.`

## Duración orientativa

Narración: **539 palabras**; locución continua aproximada de 3.72 min a 145 palabras/min. Con 7 % de pausas y retenciones, referencia aproximada: **3.98 min**. No equivale a duración de edición.
