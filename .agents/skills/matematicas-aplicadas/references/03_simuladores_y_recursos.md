# Simuladores, GeoGebra y recursos digitales

## Propietario y propósito

Cada simulador web/interactivo tiene un cuaderno propietario único, documentado en una matriz. Un cuaderno puede enlazar más de un simulador. Comprueba rutas entrantes y salientes antes de crear, mover o borrar. Si dos cuadernos requieren explorar el mismo concepto con objetivos distintos, crea experiencias distintas con interacciones y preguntas realmente diferentes; cambiar el nombre o color no crea una herramienta nueva.

Define qué idea explora, qué puede manipular la persona, qué observa, qué pregunta responde y cómo vuelve al cuaderno. Una colección de sliders sin interacción con el objeto matemático no cumple por sí sola este propósito.

## Criterio funcional para cada control

- Escribe para cada control una relación explícita `parámetro → cambio matemático → cambio visible → interpretación`. Si el valor cambia pero el objeto mostrado no, el control no está implementado.
- Una gráfica debe identificar ejes, variables, unidades, curvas y régimen del modelo; el estudiante debe poder decir qué significa una trayectoria, equilibrio, error o región sin inferirlo por su cuenta.
- Evita dos simuladores que trazan la misma curva con nombres distintos. Si dos cuadernos comparten una familia de modelos, asigna a cada herramienta una pregunta y una interacción distinta, por ejemplo selección de condición inicial frente a comparación de métodos.
- Prueba cada control en sus extremos y con combinaciones representativas; confirma que etiquetas, ecuaciones, datos numéricos y trazos se actualicen juntos. No basta con que el HTML cargue o que el JavaScript pase un análisis sintáctico.

## Selección tecnológica

Escoge tecnología según interacción y distribución: GeoGebra para exploración geométrica flexible; canvas/JavaScript, Plotly u otras herramientas para control web; ipywidgets para actividades ligadas al kernel del notebook; Matplotlib para visualización, comparación o experimento computacional. Manim es principalmente para animación narrativa preproducida y no reemplaza automáticamente un simulador manipulable.

- Comprueba el recurso original, su título, tema, URL e incrustación en tamaño real; añade enlace alternativo y un propósito de exploración.
- No reemplaces applets útiles por figuras estáticas sin motivo. Mantén la gráfica computacional complementaria cuando aporte validación o comparación.
- Renderiza fórmulas en LaTeX; prueba teclado, etiquetas, contraste, tamaño y pantallas pequeñas.
- Mantén estilos/utilidades compartidos sin mezclar los modelos matemáticos de distintos simuladores. La arquitectura común es infraestructura, no licencia para reutilizar un mismo simulador.
- Cada simulador debe indicar el notebook que le da contexto. El índice de recursos no debe repetir sin necesidad un catálogo paralelo ni exponer rutas internas que confundan al estudiante.

## Comprobaciones

En MyST, enlaza el índice publicado de cada simulador mediante su URL de destino. Los enlaces relativos a HTML con dependencias pueden convertirse en archivos aislados en _public. Comprueba desde un cuaderno publicado que se abre el índice, que la gráfica se dibuja y que los controles responden. Un HTTP 200 por sí solo no demuestra que el simulador funcione.

Verifica dueño único, existencia de archivo y enlaces, consola/sintaxis, controles, rango de parámetros, unidades, comportamiento límite y correspondencia entre modelo y gráfica. Para interacción espacial, prueba arrastre, rotación, zoom y recuperación de vista si la herramienta lo ofrece. Si no hay inspección visual, informa esa limitación.
