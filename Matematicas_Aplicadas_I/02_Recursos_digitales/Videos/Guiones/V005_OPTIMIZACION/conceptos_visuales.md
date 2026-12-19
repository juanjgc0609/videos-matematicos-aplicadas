# Dirección visual y conceptos de animación — V005

## Arco visual

Abrir con tres evaluaciones de la función sin mostrar la curva. La sorpresa del punto medio demuestra que ni los extremos ni el centro revelan el mínimo. Después, descomponer la función en dos componentes, mostrar que se equilibran las pendientes marginales (no los valores), activar la restricción con un parámetro diagnóstico y comparar métodos.

## Secuencia visual

1. Eje q∈[1,10] con J(1)=50.4, J(5.5)=21.1909, J(10)=45; curva todavía oculta. Pausa para predecir.
2. Diagrama 2D de bomba y volumen fijo; q controla una penalización creciente y otra decreciente. Rotular «modelo idealizado del Laboratorio 2».
3. Construir las curvas `a q²` y `b/q` y después la suma `J(q)`.
4. Animar tangentes de pendientes contrarias que se cancelan en q*. Mostrar componentes ≈6.30 y 12.60 (razón 1:2): no se igualan los costos.
5. Mostrar convexidad, punto crítico y extremos; diferenciar candidato libre de mínimo restringido.
6. Aumentar b hasta 900 como escenario diagnóstico externo al caso base: q* libre≈10.4004; el marcador restringido se pega a q=10.
7. Comparar solución analítica y `minimize_scalar(method='bounded')`; explicar que SciPy combina sección áurea e interpolación parabólica, distinto de la sección áurea manual del Cuaderno 18.
8. Descenso por gradiente sobre el ejemplo cuadrático separado `F(x)=0.5 c x²`: pasos pequeño, crítico y excesivo.
9. Transformar brevemente la pendiente de costo hacia V000 y terminar con la interpretación de los parámetros.

## Controles

- Modelo base: `J(q)=0.4q²+50/q`, q∈[1,10].
- `q*=3.96850263`, `J(q*)≈18.89881575`.
- En q*: componentes ≈6.30 y 12.60; pendientes marginales se compensan.
- Escenario b=900: q* libre≈10.4004, mínimo restringido q=10 y J=130. Rotularlo como diagnóstico, no como rango del laboratorio.
- `bounded` no se debe llamar «implementación manual de sección áurea».

## Tecnología

Manim 2D es suficiente. Blender solo tendría sentido si un activo 3D se reutilizara en otro episodio y explicara una relación; no como ambientación.
