# Conceptos visuales — V020

## Idea visual rectora

Experimento A (180×2, rng=14) para la geometría PCA; Experimento B (240×4, rng=120) para validación. La transición de A a B debe ser un corte explícito con rótulo, reinicio de la visualización y separación de estadísticas. Ajustar todo el preprocesamiento y PCA únicamente en entrenamiento del conjunto B.
Nube, centro, elipse de covarianza, componentes, proyección/reconstrucción, rutas PCA/SVD y flujo de validación.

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
