# Arquitectura didáctica digital — Guía docente de Matemáticas Aplicadas III

Este paquete incorpora la arquitectura digital alineada con el repositorio estudiantil del curso. La secuencia de referencia es **video conceptual → simulador → laboratorio/Colab → interpretación**.

## Qué contiene esta extensión

- `01_Resultados_de_aprendizaje/`: resultados operativos y matriz de trazabilidad con recursos.
- `02_Recursos_digitales/Simuladores/`: simuladores HTML autónomos para exploración guiada.
- `02_Recursos_digitales/Videos/`: catálogo de identificadores; no contiene medios audiovisuales todavía porque el repositorio de producción Manim se integrará en una fase posterior.
- `Laboratorios/`: guías para organizar la exploración y la aplicación de los conceptos.

## Recomendaciones de facilitación

1. Antes de la clase, elija el resultado de aprendizaje y la pregunta conceptual que desea destacar.
2. Presente el video conceptual cuando el repositorio Manim esté integrado. Una misma pieza puede apoyar varios cuadernos; no es necesario asignar un video distinto a cada notebook.
3. Pida a los estudiantes que formulen una predicción antes de usar el simulador.
4. Durante la exploración, solicite cambiar un parámetro a la vez y registrar qué cambia y qué se conserva.
5. En el laboratorio/Colab, evalúe la formulación, la interpretación y la validación, no solamente la ejecución de un algoritmo.
6. Cierre solicitando limitaciones, supuestos y una conclusión contextualizada.

## Evaluación y control de versiones

La inclusión de los laboratorios y simuladores no cambia las ponderaciones de Entregas/Colabs, Jornadas o Proyecto documentadas en el cronograma. Estas guías pueden utilizarse como apoyo formativo o dentro de un componente aplicado ya existente, pero no crean una evaluación nueva por defecto.

Los instrumentos de Jornadas y claves siguen siendo materiales restringidos del paquete docente y no se trasladan al repositorio estudiantil.

## Integración audiovisual posterior

Conserve los IDs `VID-MAIII-...` del catálogo. Al recibir el repositorio Manim, haga la unión por `video_id`, copie solo renders finales (no entornos virtuales ni `site-packages`) y actualice los enlaces; véase `GUIA_INTEGRACION_REPOSITORIO_MANIM.md`.
