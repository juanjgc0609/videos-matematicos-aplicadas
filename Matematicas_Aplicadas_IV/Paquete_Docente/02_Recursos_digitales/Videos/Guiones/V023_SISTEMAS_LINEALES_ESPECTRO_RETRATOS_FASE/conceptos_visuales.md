# Conceptos visuales — V023 — El movimiento completo está escondido en una matriz

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas:

## E01
- **Ancla de voz:** Una masa unida a un resorte se desplaza, se detiene, cruza el equilibrio y quizá vuelve a pasar por él. Si solo conocemos su posic
- **Idea visual:** Mostrar masa y resorte del Cuaderno 10. La masa pasa por x=0 dos veces: en una va a la derecha y en otra a la izquierda. Congelar ambos instantes y revelar velocidades distintas. Ejes x(t) y v(t) como dos componentes del estado.
- **Inferencia matemática:** Para describir el movimiento de segundo orden como sistema de primer orden se necesitan posición y velocidad.
- **Datos/fórmulas:** Estado X=(x,v); m x″+βx′+kx=0.

## E02
- **Ancla de voz:** La fuerza del resorte apunta en sentido contrario al desplazamiento y la fuerza de amortiguamiento se opone a la velocidad. Con la
- **Idea visual:** Dibujar fuerzas del resorte `−kx`, amortiguador `−βv` y, si se activa, fuerza externa. Transformar m x″+βx′+kx=F(t) en X′=AX+g(t), con X=(x,v). Mantener cada signo junto a su fuerza, y el parámetro m como divisor de la aceleración.
- **Inferencia matemática:** La forma matricial no cambia la dinámica; organiza el acoplamiento entre variables de estado.
- **Datos/fórmulas:** A=[[0,1],[-k/m,-β/m]]; g(t)=(0,F(t)/m).

## E03
- **Ancla de voz:** Si retiramos la fuerza externa, el sistema se escribe X prima igual a A por X. Buscamos modos que cambien de forma exponencial: un
- **Idea visual:** Mostrar un vector en dirección propia que se estira o contrae sin cambiar de orientación. Después superponer dos modos. Introducir `e^{λt}` y `Av=λv`, luego el polinomio característico de A. No tratar un autovalor como si fuera por sí mismo una trayectoria completa.
- **Inferencia matemática:** Los modos propios explican la dinámica lineal homogénea y la solución combina sus contribuciones.
- **Datos/fórmulas:** X′=AX; modo X(t)=v e^{λt}; solución general según estructura espectral.

## E04
- **Ancla de voz:** En el modelo del cuaderno, m vale uno y k vale cuatro. Si no hay amortiguamiento, la energía no se disipa y el retrato de fase for
- **Idea visual:** Mantener la misma masa y resorte; variar β de 0 a 4 y a 5. Mostrar: β=0, autovalores ±2i y órbitas cerradas; β=4, raíz doble −2 y caso crítico (matriz defectiva/Jordan); β=5, autovalores −1 y −4, nodo estable. Las unidades son las del modelo del cuaderno; los valores se presentan como escenarios del simulador, no como mediciones.
- **Inferencia matemática:** La transición entre centro, respuesta crítica y nodo se explica mediante el cambio del espectro.
- **Datos/fórmulas:** m=1, k=4; β=0,4,5; λ: ±2i; −2 doble; −1,−4.

## E05
- **Ancla de voz:** Cuando aparecen autovalores complejos conjugados, la parte imaginaria describe la frecuencia de la rotación y la parte real determ
- **Idea visual:** Mostrar el plano complejo. Un par λ=α±iω se mueve horizontalmente al cambiar α y verticalmente al cambiar ω. Con α<0 la espiral entra; α>0 sale; α=0 produce centro en el caso apropiado. Incluir la matriz del cuaderno `[[2,8],[-1,-2]]`, con λ=±2i, como ejemplo matemático separado del sistema mecánico.
- **Inferencia matemática:** Parte real y parte imaginaria de los autovalores controlan crecimiento/decaimiento y oscilación, respectivamente.
- **Datos/fórmulas:** λ=α±iω; ejemplo del cuaderno A=[[2,8],[-1,-2]], λ=±2i.

## E06
- **Ancla de voz:** Si el mismo autovalor aparece dos veces, todavía debemos mirar cuántos vectores propios independientes tiene la matriz. Si tiene d
- **Idea visual:** Comparar dos matrices con el mismo autovalor doble: una diagonalizable y otra defectiva. En la segunda, animar una dirección propia y una componente generalizada; aparece `t e^{λt}`. Con λ<0, todo decae, pero la trayectoria puede tener un transitorio distinto.
- **Inferencia matemática:** La multiplicidad algebraica no garantiza una base de autovectores; la estructura de Jordan también importa.
- **Datos/fórmulas:** Caso diagonalizable vs bloque de Jordan; término t e^{λt}.

## E07
- **Ancla de voz:** Cuando actúa una fuerza periódica, la solución tiene una parte homogénea que recoge las condiciones iniciales y una respuesta forz
- **Idea visual:** Activar F0 cos(Ωt) en el simulador de masa–resorte. Mostrar primero transitorio y luego respuesta forzada. No afirmar resonancia sin mostrar un barrido de Ω y la respuesta correspondiente. Las trayectorias en x-v se comparan con la gráfica temporal.
- **Inferencia matemática:** Los autovalores describen la parte libre; la entrada externa añade una respuesta particular.
- **Datos/fórmulas:** m x″+βx′+kx=F0 cos(Ωt); separación homogénea/forzada.

## E08
- **Ancla de voz:** En el Laboratorio 2 variarás matrices, condiciones iniciales y parámetros mecánicos. La predicción no debe empezar por adivinar la
- **Idea visual:** Cerrar con flujo `modelo → A → autovalores/autovectores → retrato de fase → interpretación física`. Dejar una matriz sin resolver en pantalla y preguntar qué tipo de retrato anticiparía el estudiante.
- **Inferencia matemática:** El espectro guía la interpretación cualitativa y la elección de condiciones iniciales que conviene explorar.
- **Datos/fórmulas:** RA3; Laboratorio 2; Entrega 3 y 4; simulador_sistemas_lineales.html.

## Lenguaje técnico
- Manim para las representaciones matemáticas y cuantitativas.
- Motion graphics para esquemas, flujos, decisiones y objetos de contexto.
- Blender solo si el volumen 3D es necesario para comprender un fenómeno; no se usa como ambientación gratuita.
- No se han creado escenas ni animaciones en esta etapa.