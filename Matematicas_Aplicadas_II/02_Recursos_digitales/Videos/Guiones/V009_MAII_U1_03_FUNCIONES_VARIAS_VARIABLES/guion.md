# V009 — Leer una superficie: funciones de varias variables y curvas de nivel

**Identificador curricular:** `VID-MAII-U1-03`  
**Curso:** Matemáticas Aplicadas II · Unidad 1  
**Cuadernos:** Cuaderno 4 — Funciones de varias variables<br>
**Laboratorio de preparación:** Laboratorio 2 — Geometría, gradiente y optimización  
**Simulador asociado:** `simulador_gradiente_superficies.html`  
**Resultado de aprendizaje:** RA3

## Propósito conceptual
Interpretar funciones escalares y vectoriales de varias variables a través de dominios, superficies, curvas de nivel, campos y límites dependientes de la trayectoria.

## Pregunta narrativa central
¿Cómo reconstruimos el comportamiento de un sistema cuando su salida depende de más de una entrada, y qué puede ocultar una gráfica?

## Criterio de narración
La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador deben abrir pausas reales de predicción en una etapa posterior de voz/edición; no se fijan segundos en esta fase. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

## Guion dialogado y dirección visual

### Escena 01. Una salida depende de dos controles

**Intención narrativa:** Motivar la función multivariable con un mapa de entrada y respuesta.

**Narración:**

«Un sistema puede responder a dos variables al mismo tiempo. Una placa, por ejemplo, puede tener una temperatura que depende de la posición horizontal y vertical. Si solo cambiamos una coordenada, vemos una sección; pero la respuesta completa vive sobre todo el plano. En vez de una curva, necesitamos una superficie. La pregunta es cómo leerla sin perdernos en tres dimensiones.»

**Dirección visual conceptual:**

Aparece un plano de coordenadas x,y. Un punto se desplaza sobre el plano y una altura z crece sobre él. La superficie se construye como una sábana de alturas, no como un objeto sólido físico. Se marca que cada par (x,y) tiene una salida escalar z.

**Formulación matemática / datos:**

z=f(x,y), f:D⊂R²→R.

**Fidelidad y límites:**

Ejemplo conceptual de un campo escalar. No afirmar que el modelo sea una medición térmica real.

### Escena 02. El dominio es el mapa donde la función existe

**Intención narrativa:** Hacer que el dominio sea parte central antes de mostrar toda la superficie.

**Narración:**

«Antes de dibujar la superficie, debemos saber dónde está definida. No todo par de entradas produce una salida real. Si la fórmula contiene una raíz cuadrada, el radicando no puede ser negativo. Si contiene un logaritmo, su argumento debe ser positivo. Esas condiciones recortan el mapa de entradas. También debemos saber si el borde pertenece al dominio: en la semiesfera lo incluimos porque la raíz puede valer cero; en el logaritmo excluimos la recta donde el argumento se anula. Una superficie sin su dominio puede sugerir que el modelo existe donde en realidad no está definido.»

**Dirección visual conceptual:**

Dos modelos aparecen como mapas de dominio: log(x−y) ocupa solo el semiplano x>y; la semiesfera superior sqrt(4−x²−y²) ocupa el disco x²+y²≤4. Los bordes se resaltan como parte del dominio.

**Formulación matemática / datos:**

log(x−y): x>y. f(x,y)=sqrt(4−x²−y²): x²+y²≤4.

**Fidelidad y límites:**

El dominio de la raíz incluye el borde donde la salida es cero. El del logaritmo excluye la recta x=y.

### Escena 03. La superficie es una respuesta para cada punto

**Intención narrativa:** Mostrar la relación entre dominio y gráfico.

**Narración:**

«Ahora elevemos cada punto del dominio hasta la altura que indica la función. Para la semiesfera, el centro del disco alcanza altura dos y el borde llega a cero. La figura completa no es una esfera: es solo la mitad superior. Si cambiamos la función, cambia la geometría de la superficie, pero el dominio sigue siendo el mapa de entradas que autorizó la construcción.»

**Dirección visual conceptual:**

La semiesfera se construye desde el disco de radio dos; la altura se dibuja punto por punto. El borde se mantiene sobre z=0 y el centro alcanza z=2. Cámara en perspectiva moderada y después vista superior.

**Formulación matemática / datos:**

z=sqrt(4−x²−y²), máximo z=2 en (0,0); z=0 cuando x²+y²=4.

**Fidelidad y límites:**

No representar la semiesfera como volumen lleno ni extender la superficie fuera del disco.

### Escena 04. Una curva de nivel corta la superficie a una misma altura

**Intención narrativa:** Explicar curvas de nivel y lectura de contornos.

**Narración:**

«A veces la perspectiva 3D oculta más de lo que revela. Podemos fijar una altura c y preguntar qué entradas producen exactamente esa salida. La intersección entre la superficie y el plano z=c se proyecta sobre el plano xy como una curva de nivel. Es una manera de mirar la misma función desde arriba. En la semiesfera, las curvas son círculos concéntricos: al acercarnos al borde, la altura disminuye.»

**Dirección visual conceptual:**

Planos horizontales z=c atraviesan la semiesfera. Cada intersección se proyecta al piso como un círculo. Los contornos aparecen en una vista superior con rótulos c; al regresar a 3D se muestra que todos describen la misma superficie.

**Formulación matemática / datos:**

f(x,y)=c ⇒ x²+y²=4−c², 0≤c≤2.

**Fidelidad y límites:**

Las curvas de nivel son conjuntos en el plano de entrada; no confundirlas con secciones verticales.

### Escena 05. Una función no tiene por qué ser una altura

**Intención narrativa:** Distinguir campos escalares y vectoriales.

**Narración:**

«Hasta ahora cada punto recibía un número: una temperatura, una presión o una intensidad. Pero también podemos asignar una flecha a cada punto: una dirección y una magnitud. Eso es un campo vectorial. Si una corriente gira alrededor de un centro, las flechas pueden ser tangentes a círculos. La superficie y el campo responden preguntas diferentes: cuánto vale algo y hacia dónde apunta una acción local.»

**Dirección visual conceptual:**

La superficie escalar se desvanece y aparece una retícula de flechas del campo F(x,y)=(-y,x). Las flechas se muestran tangentes a círculos centrados en el origen. Una partícula sigue una circunferencia sin aumentar su radio.

**Formulación matemática / datos:**

F(x,y)=(-y,x); F·(x,y)=0.

**Fidelidad y límites:**

Campo vectorial ilustrativo. El producto punto cero confirma ortogonalidad a los radios.

### Escena 06. ¿Existe un límite en el punto?

**Intención narrativa:** Introducir la dependencia de trayectoria con una contradicción visible.

**Narración:**

«En una variable nos acercamos a un punto desde la izquierda o desde la derecha. En dos variables hay infinitas maneras de aproximarnos: rectas, parábolas, espirales y curvas. Para que exista un límite, todas deben conducir al mismo valor. Probemos con una función que parece sencilla. Si nos acercamos por el eje x, el resultado tiende a cero. Si lo hacemos por la diagonal y=x, el valor tiende a un medio. Dos caminos bastan para demostrar que el límite no existe.»

**Dirección visual conceptual:**

Una cámara cenital muestra curvas que llegan al origen. Sobre el camino y=0, la altura permanece en cero; sobre y=x, permanece en 1/2. Los valores de llegada quedan simultáneamente en pantalla y el origen se marca como punto de prueba.

**Formulación matemática / datos:**

f(x,y)=xy/(x²+y²), (x,y)≠(0,0). Por y=0: 0. Por y=x: 1/2.

**Fidelidad y límites:**

Dos trayectorias con límites distintos prueban que el límite no existe. No definir arbitrariamente el valor en el origen.

### Escena 07. Muchos caminos no prueban que el límite exista

**Intención narrativa:** Evitar la falacia de probar unas cuantas trayectorias.

**Narración:**

«Pero cuidado: si probamos diez caminos y todos dan cero, todavía no hemos demostrado que el límite exista. Puede haber una trayectoria que no hayamos probado. Mira esta función: sobre los dos ejes vale cero. Sin embargo, sobre la parábola y=x² se acerca a un medio. Los caminos sirven para descubrir una contradicción, no para certificar por sí solos que todas las aproximaciones coinciden.»

**Dirección visual conceptual:**

Se prueban primero los ejes y ambos dejan una estela en cero. Después aparece una curva parabólica que se desliza hacia el origen y mantiene altura 1/2. La cámara abre el plano completo y muestra que las trayectorias probadas eran solo unas pocas.

**Formulación matemática / datos:**

g(x,y)=x²y/(x⁴+y²). Ejes: 0. Por y=x²: 1/2.

**Fidelidad y límites:**

La expresión se evalúa fuera del origen; las trayectorias demuestran no existencia del límite.

### Escena 08. La geometría también depende de cómo miramos

**Intención narrativa:** Integrar superficie, cortes y contornos como vistas complementarias.

**Narración:**

«Una superficie, sus curvas de nivel y sus cortes no son tres objetos distintos: son tres formas de interrogar la misma función. La perspectiva muestra alturas; los contornos muestran dónde la salida es igual; los cortes muestran qué ocurre cuando fijamos una entrada. Elegir una representación adecuada es parte del análisis, no un adorno de la gráfica.»

**Dirección visual conceptual:**

Un único modelo sencillo se muestra en tres vistas sincronizadas: superficie 3D, mapa de curvas de nivel y dos cortes coordenados. Al mover un punto, las tres vistas resaltan la misma entrada y salida.

**Formulación matemática / datos:**

z=f(x,y); cortes f(x,y₀), f(x₀,y); niveles f(x,y)=c.

**Fidelidad y límites:**

Las vistas deben corresponder a la misma función, dominio, escalas y punto seleccionado.

### Escena 09. Antes de calcular, aprende a leer el mapa

**Intención narrativa:** Preparar Laboratorio 2 y V010.

**Narración:**

«En el Laboratorio 2 cambiarás parámetros de una superficie y observarás sus curvas de nivel. Antes de buscar una pendiente o un máximo, identifica primero dónde existe el modelo, qué representa cada eje y qué curva corresponde a cada nivel. En el siguiente video añadiremos una pregunta nueva: si cambiamos un poco las entradas, ¿cuánto cambia la salida y en qué dirección crece más rápido?»

**Dirección visual conceptual:**

El simulador de superficies aparece como tablero inicial sin ejecutar un recorrido. Se marca dominio, punto y nivel seleccionado; queda preparada una transición a un plano tangente que no se muestra aún.

**Formulación matemática / datos:**

Preparación: dominio, superficie, curvas de nivel y punto de evaluación.

**Fidelidad y límites:**

No adelantar las derivadas parciales ni llamar gradiente a las pendientes todavía.

## Continuidad entre escenas
El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

## Alcance de esta versión
Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; no fijan cámara definitiva, keyframes, segundos de animación ni técnica de producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
