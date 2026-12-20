# Memoria de producción y aprendizaje continuo

La memoria existe para evitar que correcciones aprobadas se pierdan entre episodios. Separa reglas universales de decisiones por tema y de preferencias que pueden cambiar.

## Taxonomía

Para cada nueva retroalimentación, clasifica:

- **Regla universal:** proceso, claridad, composición, voz, sincronía, verificación o aprobación aplicable a cualquier episodio.
- **Módulo temático:** método matemático que solo se usa si el tema y currículo lo requieren.
- **Ejemplo histórico:** decisión/cifra/tiempo de un episodio; referencia, no prescripción futura.
- **Preferencia de serie:** identidad aprobada por el usuario, actualizable por él.
- **Decisión de episodio:** elección local y temporal que no se generaliza.

No conviertas automáticamente un arreglo de un fotograma, función, error, docente o capítulo en norma general.

## Registro de correcciones

Añade entradas a `examples/registro_de_correcciones.md` con:

`episodio | síntoma observable | causa raíz | regla universal en una frase | cómo se verifica | clase (universal/módulo/ejemplo/preferencia/episodio) | documentos afectados | estado`

Registra la retroalimentación al recibirla en la memoria del episodio y, si cambia una regla transversal, también en `Documentacion_transversal/REGISTRO_CORRECCIONES_IA.csv`; identifica si ya está registrada y evita duplicar reglas. Cuando un aprendizaje sea universal, incorpora la regla al documento principal y deja en el ejemplo el contexto que la originó. Actualiza checklist afectado. Si el feedback contradice una preferencia previa, toma la indicación vigente del usuario como autoridad y documenta el cambio.

## Aprender de errores sin sobregeneralizar

1. Describe lo observable antes de proponer una solución.
2. Busca causa raíz (geometría, cue, texto, dato, estado heredado, orden, interpolación o montaje), no solo el síntoma.
3. Comprueba si el arreglo aplica a otras representaciones/cursos.
4. Formula regla breve y verificable. Evita “que quede bien”, cifras arbitrarias o reglas absolutas sin contexto.
5. Guarda un ejemplo suficientemente concreto para poder reconocer el patrón en el futuro.

## Cómo mantener el paquete

- El `SKILL.md` dirige a los documentos; no debe convertirse en un diario largo.
- Referencias universales contienen procedimientos y estándares compartidos.
- `examples/` preserva V000, V001 y episodios futuros; puede contener números, fotogramas, timecodes, filenames y configuración histórica.
- Plantillas sirven para aplicar el flujo en un episodio nuevo sin imponer su contenido.
- Cada edición verifica enlaces, rutas, dependencias y consistencia; elimina instrucciones duplicadas que compitan.
- Después de crear/editar, vuelve a empaquetar el `.skill` desde el mismo árbol que está en el repo.
