# Conceptos visuales — V019

## Idea visual rectora

Una curva exponencial persiste como objeto visual, pero se distinguen dos experimentos mediante rótulos y estados separados: **Experimento A** (cinco observaciones) para ajuste e identificabilidad, y **Experimento B** (35 observaciones sintéticas, `rng=13`) para comparar un paso inicial de Gauss–Newton con pasos amortiguados de Levenberg–Marquardt. Los puntos, costos, parámetros iniciales y Jacobianos de A y B nunca se mezclan en una misma escala ni se presentan como una única corrida.

La cámara alterna entre tres espacios con rótulos inequívocos: (1) plano tiempo–respuesta para datos y curva exponencial; (2) espacio de parámetros para el paso local; (3) espacio de residuos para visualizar la linealización mediante el Jacobiano. La transición debe decir explícitamente cuándo cambia de representación matemática.

## Principios de representación
- Todo dato numérico de guion debe venir del ejemplo reproducible indicado en `verificacion_y_modelo.md`.
- Mantener escalas, ejes y dimensiones explícitos.
- No deformar ni suavizar una representación para producir un efecto más espectacular que el modelo.
- La animación debe demostrar una relación: cada movimiento debe tener una razón matemática.
- No usar 3D como ambientación si una vista 2D/Manim explica mejor el concepto.
- Evitar dashboards decorativos; priorizar un objeto visual persistente y un cambio perceptible por escena.

## Tecnología sugerida (no implementada)
- **Manim:** representaciones algebraicas, espacios, vectores, matrices, funciones, iteraciones, superficies/curvas y gráficos verificables.
- **Motion graphics/composición:** títulos, rótulos, cronologías y transiciones entre datos y diagramas.
- **Blender:** solo si el objeto físico o espacial aporta una relación tridimensional que Manim no representa mejor; no es obligatorio para este episodio.

## Riesgos de fidelidad
Consultar la columna `verification_note` de `storyboard.csv` y el apartado de limitaciones del guion.
