# V001 — Fuentes de producción

## Estado

El guion de producción conserva la narración vigente aprobada y las nueve escenas implementadas en `escenas/v001_revision.py`. La fuente matemática y visual se cotejó con el guion de referencia de V001; el código ya contempla la regla del punto medio, los modelos de potencia y caudal, la condición inicial y la tasa poblacional no monótona.

El MP4 que estaba marcado como final corresponde a un corte previo a los ajustes editoriales actuales. Se conserva como archivo histórico; no se presenta en el índice estudiantil como corte vigente. La actualización de escenas/cues que haga falta y la preparación de un corte de revisión siguen pendientes. No se ha producido ni aprobado un nuevo corte o máster.

## Archivos

- `guion.md`: narración y dirección visual vigentes.
- `storyboard.yaml`: datos, estructura y convenciones visuales alineados con el guion.
- `escenas/v001_revision.py`: fuente Manim de nueve escenas, con curvas y fórmulas MathTex.
- `escenas/riemann.py`: implementación anterior conservada como referencia.
- `voz_textos_revision.json`, `word_timestamps_revision.json` y manifiestos de audio: registros del corte previo; volver a comprobar cues si el usuario modifica texto, duración o voz.
- `media/masters/V001_final_1080p30.mp4`: exportación histórica, no corte vigente de revisión.

## Restricciones del próximo corte

- Mantener visibles unidades, definiciones y límites de los modelos; distinguir aproximaciones de valores exactos.
- Mostrar los datos sintéticos como tales, separar demanda, generación y umbrales de protección, y no convertir ejemplos complementarios en contenido normativo del syllabus.
- Revisar el corte completo con voz y sincronía, y entregarlo como versión de revisión antes de producir un máster.
