# Ficha de episodio — V005

- **Título:** El mejor punto: encontrar un mínimo bajo restricciones.
- **Unidad:** Matemáticas Aplicadas I — Unidad 2.
- **ID curricular:** `VID-MAI-U2-02` · **RA:** RA3.
- **Bloque:** función objetivo en una variable, derivada, tangentes marginales, convexidad, restricciones activas, búsqueda acotada y descenso de gradiente.
- **Material base:** Cuadernos 15, 10 y 18; Laboratorio 2.
- **Aplicación:** el Laboratorio 2 sí plantea el bombeo para procesar un volumen fijo. El modelo idealizado es `J(q)=a q²+b/q`, con `a=.4`, `b=50`, `q∈[1,10]`; no representa una planta calibrada y no tiene unidades físicas especificadas.
- **Narrativa:** predicción numérica entre extremos y punto medio; dos componentes opuestos; demostración de que se igualan pendientes, no costos; activación de la restricción con `b=900` como escenario diagnóstico externo al caso base.
- **Escenas:** 9.
- **Duración estimada:** 850 palabras habladas en 9 escenas; 5:52 de locución a 145 ppm y aproximadamente 6:20 con una reserva editorial del 8 % para pausas. Es estimación de lectura, no timestamp ni duración de montaje.
- **Resultados:** `q*≈3.96850263`, `J(q*)≈18.89881575`; componentes en el óptimo ≈6.30 y 12.60 (razón 1:2), mientras sus pendientes marginales se compensan.
- **Métodos:** el Laboratorio 2 usa `minimize_scalar(method='bounded')`, una rutina acotada que en SciPy combina pasos de sección áurea e interpolación parabólica; el Cuaderno 14 implementa sección áurea manual y descenso por gradiente. No confundir las implementaciones.
- **Límites:** el escenario `b=900` se rotula como diagnóstico, no como dato ni rango del laboratorio. No hay bandas probabilísticas de incertidumbre sin distribución o rango de parámetros.
- **Estado:** guion de trabajo v1.5; pendiente de aprobación editorial. Sin voz ni animación producidas.
