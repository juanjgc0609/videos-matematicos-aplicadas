# Dirección editorial y de producción escrita — Aplicadas III

## Identidad de la serie
La matemática debe aparecer como respuesta a un problema que el espectador ya desea resolver. Cada video debe sostener un objeto, modelo o conjunto de datos; proponer predicciones; revelar una sorpresa matemática y cerrar con una interpretación y límites. La narración será natural en español, rigurosa y escrita para ser escuchada, no para leer una lista de fórmulas.

## Reglas comunes
1. No leer expresiones largas símbolo por símbolo; explicar su estructura y mostrarla en pantalla.
2. Introducir la formulación cuando la pregunta ya la hace necesaria.
3. Usar ejemplos del cuaderno de manera reproducible, indicando semilla, parámetros y carácter sintético cuando corresponda.
4. No convertir el video en un tutorial de Python. El código es un instrumento de contraste, no el personaje principal.
5. Diferenciar resultado exacto, estimación, residuo, error, sensibilidad y validación.
6. No asociar correlación/PCA a causalidad; no llamar «física real» a datasets sintéticos.
7. Conectar episodios: V014 rango/condición → V015 subespacios → V016 mínimos cuadrados; V017 SVD → V018 regularización; V019 Jacobiano/identificabilidad → V020 PCA/validación.
8. Los storyboards especifican ancla hablada, estado antes, acción visible, significado matemático, datos, zonas seguras, fuente temporal, retención, transición y nota de verificación.
9. En V016 se deben distinguir físicamente dos representaciones: el plano x-y de observaciones y el espacio de vectores de observaciones R³. La matriz 3×2 genera un plano en R³; no llamar a ambos diagramas el mismo sistema de ejes.
10. Cuando un episodio use dos experimentos (V019, V020), el cambio de conjunto debe estar dicho en voz y rotulado en pantalla; no basta una nota de fidelidad.

## Herramientas visuales (solo recomendación de guion)
- Manim es la herramienta principal para matrices, espacios, proyecciones, espectro, campos, curvas, superficies y gráficos.
- Motion graphics/composición sirven para títulos, flujos, comparaciones, datos y cronologías.
- Blender solo cuando el objeto 3D aporte una relación que no pueda representarse mejor con Manim. No se recomienda para ambientación decorativa.
- Visuales generativos no deben fabricar datos, gráficas científicas ni resultados matemáticos. Las visualizaciones se generan desde el modelo verificado.

## Principios de dirección geométrica para mínimos cuadrados
- V016: mantener el vector b, el espacio columna C(A), la proyección p=Aθ̂ y el residuo r=b−p en una misma construcción 3D. Para el ejemplo de tres datos y dos parámetros, A es 3×2 y C(A) es un plano en R³. Mostrar la perpendicularidad antes de escribir Aᵀr=0 y las ecuaciones normales.
- La vista de puntos en el plano x-y y la vista vectorial en R³ son representaciones diferentes del mismo ajuste; deben separarse con rótulos y transición.
- V017: Rayleigh/inversa desplazada se muestra con su operación real (solve, no inversión explícita); QR diagonal solo en el ejemplo simétrico y Schur en el caso general.
- V018: la curva L se genera desde el script editorial y sus datos versionados; no se atribuye al output directo del notebook.

## Etapa actual
Esta entrega contiene únicamente guiones, storyboards escritos, fichas y verificaciones. No contiene voz, guion de grabación, animatic, escena Manim implementada, archivo Blender ni render.
