# Conceptos visuales — V009

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 01 — Una salida depende de dos controles

- **Estado inicial:** Solo se ve el plano xy y dos deslizadores x,y.
- **Acción:** Aparece un plano de coordenadas x,y. Un punto se desplaza sobre el plano y una altura z crece sobre él. La superficie se construye como una sábana de alturas, no como un objeto sólido físico. Se marca que cada par (x,y) tiene una salida escalar z.
- **Qué debe inferirse:** Una función de dos variables asigna una salida a cada par de entradas permitido.
- **Fidelidad:** Ejemplo conceptual de un campo escalar. No afirmar que el modelo sea una medición térmica real.

### Escena 02 — El dominio es el mapa donde la función existe

- **Estado inicial:** Plano xy con puntos candidatos.
- **Acción:** Dos modelos aparecen como mapas de dominio: log(x−y) ocupa solo el semiplano x>y; la semiesfera superior sqrt(4−x²−y²) ocupa el disco x²+y²≤4. Los bordes se resaltan como parte del dominio.
- **Qué debe inferirse:** El dominio restringe qué entradas tienen significado matemático.
- **Fidelidad:** El dominio de la raíz incluye el borde donde la salida es cero. El del logaritmo excluye la recta x=y.

### Escena 03 — La superficie es una respuesta para cada punto

- **Estado inicial:** El disco de dominio de la escena anterior.
- **Acción:** La semiesfera se construye desde el disco de radio dos; la altura se dibuja punto por punto. El borde se mantiene sobre z=0 y el centro alcanza z=2. Cámara en perspectiva moderada y después vista superior.
- **Qué debe inferirse:** La superficie codifica una salida por cada punto del dominio.
- **Fidelidad:** No representar la semiesfera como volumen lleno ni extender la superficie fuera del disco.

### Escena 04 — Una curva de nivel corta la superficie a una misma altura

- **Estado inicial:** La semiesfera completa permanece fija.
- **Acción:** Planos horizontales z=c atraviesan la semiesfera. Cada intersección se proyecta al piso como un círculo. Los contornos aparecen en una vista superior con rótulos c; al regresar a 3D se muestra que todos describen la misma superficie.
- **Qué debe inferirse:** Las curvas de nivel permiten leer una función multivariable sin depender de la perspectiva.
- **Fidelidad:** Las curvas de nivel son conjuntos en el plano de entrada; no confundirlas con secciones verticales.

### Escena 05 — Una función no tiene por qué ser una altura

- **Estado inicial:** Plano de curvas de nivel y flechas apagadas.
- **Acción:** La superficie escalar se desvanece y aparece una retícula de flechas del campo F(x,y)=(-y,x). Las flechas se muestran tangentes a círculos centrados en el origen. Una partícula sigue una circunferencia sin aumentar su radio.
- **Qué debe inferirse:** Escalar y vectorial son tipos distintos de función multivariable.
- **Fidelidad:** Campo vectorial ilustrativo. El producto punto cero confirma ortogonalidad a los radios.

### Escena 06 — ¿Existe un límite en el punto?

- **Estado inicial:** Superficie de la función alrededor del origen.
- **Acción:** Una cámara cenital muestra curvas que llegan al origen. Sobre el camino y=0, la altura permanece en cero; sobre y=x, permanece en 1/2. Los valores de llegada quedan simultáneamente en pantalla y el origen se marca como punto de prueba.
- **Qué debe inferirse:** En varias variables, la aproximación depende de la trayectoria y todas deben coincidir para que exista el límite.
- **Fidelidad:** Dos trayectorias con límites distintos prueban que el límite no existe. No definir arbitrariamente el valor en el origen.

### Escena 07 — Muchos caminos no prueban que el límite exista

- **Estado inicial:** Plano xy con dos ejes trazados.
- **Acción:** Se prueban primero los ejes y ambos dejan una estela en cero. Después aparece una curva parabólica que se desliza hacia el origen y mantiene altura 1/2. La cámara abre el plano completo y muestra que las trayectorias probadas eran solo unas pocas.
- **Qué debe inferirse:** Comprobar caminos puede refutar un límite, pero no suele bastar para demostrar su existencia.
- **Fidelidad:** La expresión se evalúa fuera del origen; las trayectorias demuestran no existencia del límite.

### Escena 08 — La geometría también depende de cómo miramos

- **Estado inicial:** Tres paneles apagados y una sola función común.
- **Acción:** Un único modelo sencillo se muestra en tres vistas sincronizadas: superficie 3D, mapa de curvas de nivel y dos cortes coordenados. Al mover un punto, las tres vistas resaltan la misma entrada y salida.
- **Qué debe inferirse:** La representación correcta revela distintos aspectos del mismo modelo.
- **Fidelidad:** Las vistas deben corresponder a la misma función, dominio, escalas y punto seleccionado.

### Escena 09 — Antes de calcular, aprende a leer el mapa

- **Estado inicial:** La superficie y sus contornos permanecen visibles.
- **Acción:** El simulador de superficies aparece como tablero inicial sin ejecutar un recorrido. Se marca dominio, punto y nivel seleccionado; queda preparada una transición a un plano tangente que no se muestra aún.
- **Qué debe inferirse:** V009 deja al estudiante preparado para estudiar cambio local en V010.
- **Fidelidad:** No adelantar las derivadas parciales ni llamar gradiente a las pendientes todavía.

## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- No fijar segundos, FPS, cámaras, encuadres finales o transiciones técnicas antes de la voz aprobada.
