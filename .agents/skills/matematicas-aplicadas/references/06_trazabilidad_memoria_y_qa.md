# Trazabilidad, memoria persistente y calidad

## Trazabilidad

Usa matrices estructuradas existentes y evita crear hojas paralelas con los mismos datos. La relación que se debe poder auditar incluye curso, unidad, RA, concepto, fuente curricular, notebook, sesión, recurso/GeoGebra, simulador propietario, entrega/rúbrica, laboratorio, video, referencia y evidencia de evaluación. Registra ausencia como ausencia; no inventes enlaces para cerrar una fila.

Al cambiar un nodo, revisa sus dependencias: notebook → simulador/entrega/video/lectura; unidad → RA/calendario/evaluación; recurso → ruta/configuración/build; video → ID/guion/storyboard/voz/render/catálogo.

## Memoria durable

La fuente de verdad es el repositorio. Mantén estos registros breves y enlazados:

- `Documentacion_transversal/ESTADO_TRABAJO_IA.md`: qué se auditó, estado actual, pendientes, pruebas, fecha/commit y siguiente acción.
- `REGISTRO_DECISIONES_IA.csv`: decisión, estado `APROBADA|PROVISIONAL|PROPUESTA|PENDIENTE|SUPERSEDIDA`, autoridad, motivo, archivos, consecuencia y vínculo a decisiones previas.
- `REGISTRO_CORRECCIONES_IA.csv`: síntoma, causa demostrada o desconocida, alcance, regla de prevención, prueba regresiva y estado (`RESUELTA|PARCIAL|PENDIENTE`).
- Matrices de trazabilidad existentes; si una nueva relación no cabe, amplíalas en vez de depender del chat.

Distingue regla general, decisión por curso, preferencia editorial y ejemplo histórico. No conviertas un arreglo local en regla universal sin comprobar otros casos. No marques una corrección global resuelta hasta verificar todos los cursos afectados.

## Reanudación

En una conversación nueva: lee `AGENTS.md`; este skill y la guía de estado; decisiones y correcciones; syllabus/matrices del curso; diff y archivos vigentes; después identifica la siguiente tarea. Verifica si el commit/versión indicada sigue actual. No repreguntes decisiones ya aprobadas. Informa al usuario de incertidumbres nuevas sin detener trabajo independiente.

## Revisión

Separa inspección estática, validación estructural, ejecución parcial/completa, build, revisión visual y aprobación pedagógica. Comprueba lo adecuado al cambio: JSON de notebooks, sintaxis, cálculo, outputs, enlaces, HTML, accesibilidad básica, matriz, MyST y despliegue. Reporta lo no comprobado y reproduce causa raíz.

Antes de actuar sobre Git o publicación revisa diff, estado y archivos afectados. Ejecuta commit/push/despliegue solamente si hay autorización explícita aplicable, incluida autorización persistente dada en la conversación; no vuelvas a pedirla si existe.
