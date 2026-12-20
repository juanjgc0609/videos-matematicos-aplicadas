---
name: video-matematicas-aplicadas
description: Módulo especializado para investigar, guionizar, diseñar, animar, narrar, sincronizar y revisar videos académicos del ecosistema Matemáticas Aplicadas I–IV. Para gobernanza curricular y trabajo no audiovisual, usa la skill principal matematicas-aplicadas.
---

# Skill: producir videos académicos de Matemáticas Aplicadas

Esta es la skill especializada para la producción audiovisual dentro del ecosistema académico. Para tareas curriculares, de notebooks, simuladores, evaluación, laboratorios o cambios transversales usa también [matematicas-aplicadas](../matematicas-aplicadas/SKILL.md).

Esta skill describe una capacidad reutilizable, no un guion ni un método matemático particular. Su proceso completo —currículo, investigación, cálculo, narrativa, demostración visual, voz, sincronía, montaje, revisión y entrega— debe servir para derivadas, integrales, ecuaciones diferenciales y futuros temas del curso. V000 y V001 son estudios de caso; no generalices sus contenidos matemáticos como reglas universales.

## Antes de empezar

1. Lee las instrucciones del repositorio y pregunta/inspecciona qué episodio y entregables pide el usuario.
2. Lee `references/01_curriculo_investigacion_guion.md` y `references/03_pipeline_produccion.md` para cada producción completa.
3. Lee `references/02_direccion_visual_animacion_composicion.md`, `references/04_voz_actuacion_y_sincronia.md` y `references/05_revision_control_calidad_entrega.md` para todo trabajo que toque dichas etapas.
4. Para cada concepto visual importante, lee `references/07_diseno_visual_aplicado.md`; llena `plantillas/ficha_episodio.md` y `plantillas/ficha_concepto_visual.md`; usa `plantillas/storyboard.csv`; consulta `voice_bible.md` para continuidad vocal.
5. Lee `references/06_memoria_de_aprendizaje.md` al registrar o aplicar nuevas correcciones.
6. Consulta `examples/V000_derivadas.md` o `examples/V001_integrales.md` solo como referencia histórica. La matemática específica depende del syllabus y laboratorio actuales.

## Reglas rectoras

- Parte del syllabus oficial y laboratorio de la unidad, no de diapositivas heredadas. Separa reglas de aprendizaje, casos ilustrativos y hechos externos.
- Mantén la aplicación y los métodos numéricos como eje: pregunta qué sistema/datos se modelan, qué calcula el método, cómo se interpretan unidades/resultados y cuándo sirven sus límites. La teoría entra para resolver esa tarea y sigue el alcance del curso.
- La validación matemática reproducible precede a la narración de cifras; Claude puede revisar, pero no sustituye el cálculo independiente.
- Construye una pregunta y una explicación audiovisual, no una exposición de diapositivas. Diseña la representación para el objeto y espacio matemático real; no reduzcas todo a gráficas de función. La acción demuestra la idea; la notación se formaliza cuando el espectador puede interpretarla.
- Inspírate en la intuición visual de 3Blue1Brown, investigación narrativa de Veritasium y energía de Codist; desarrolla identidad propia. Sin avatar ni subtítulos. Mantén fórmulas LaTeX y composición legible.
- Mantén la voz Andrés aprobada, curiosa y enérgica con pausas; no aceleres por imponer duración. Usa word timestamps reales y revisión perceptual para sincronizar acciones.
- Completa y verifica todo internamente, revisa con Claude en puntos específicos cuando esté disponible y entrega al usuario un corte concreto para feedback. Máster y Git esperan aprobación explícita del corte.
- Registra cada corrección, extrae reglas universales con evidencia y deja cifras/técnicas de un episodio en `examples/`.

## Mapa del paquete

La memoria de un episodio complementa los registros transversales de `Documentacion_transversal/`; no reemplaza la fuente común de decisiones del proyecto.

- `references/01_curriculo_investigacion_guion.md` — alcance, fuentes, cálculos y narrativa.
- `references/02_direccion_visual_animacion_composicion.md` — estilo, animación, LaTeX y composición.
- `references/03_pipeline_produccion.md` — fases, dependencias e invalidación de cambios.
- `references/04_voz_actuacion_y_sincronia.md` — voz, actuación y cues basados en palabra real.
- `references/05_revision_control_calidad_entrega.md` — Claude, QA, compuertas, Resolve, render y Git.
- `references/06_memoria_de_aprendizaje.md` — mantener reglas reutilizables sin sobregeneralizar.
- `references/07_diseno_visual_aplicado.md` — ideación de animaciones originales, rigor entre modelo y representación y orientación aplicada.
- `examples/` — V000, V001 y registro de correcciones históricas.
- `plantillas/` y `voice_bible.md` — ficha de episodio/concepto, storyboard y consistencia vocal.

La duración depende de explicar bien. Cinco/seis minutos es referencia histórica, nunca límite. Un render local claramente marcado para revisión está permitido antes de aprobar. El máster requiere aprobación del corte concreto; commit, push y publicación requieren además autorización explícita aplicable a esas acciones.
