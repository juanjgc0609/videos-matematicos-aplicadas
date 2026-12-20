# Estado de trabajo: Matemáticas Aplicadas I–IV

**Actualizado:** 2026-12-20
**Base:** rama `master`; barrido editorial global de contenido completado localmente.

## Fase actual: notebooks, entregas y laboratorios I–IV

Se revisaron los notebooks activos, evaluaciones y laboratorios de los cuatro cursos. Se eliminaron títulos duplicados con inicial perdida, se retiraron notas editoriales estudiantiles, se corrigieron fórmulas de matrices y fracciones, se completaron explicaciones puntuales y se sincronizó el orden de las entregas con sus prerrequisitos. En Aplicadas II, Entrega 5 está después del Cuaderno 8; en Aplicadas IV, Entregas 5 y 6 aparecen en ese orden. Los bloques computacionales de IV se presentan como casos aplicados o integradores.

La skill incluye reglas contra encabezados Setext accidentales, duplicados `uaderno`/`ntrega`, consignas incompletas y la confusión entre celdas demostrativas que deben mostrar salidas y celdas de trabajo del estudiante.

Se ejecutaron y guardaron salidas demostrativas completas de Aplicadas I (Cuadernos 3, 10, 13, 15 y 19) y la figura de subespacios de III (Cuaderno 2). Se conservan vacías las respuestas y plantillas que debe resolver el estudiante.

## Validación local

- `python .agents/skills/matematicas-aplicadas/scripts/audit_structure.py`: 102 notebooks activos; 0 errores y 0 avisos.
- `git diff --check`: sin errores.
- `npx --yes mystmd build --html` en cada carpeta de curso: construcciones locales de I, II, III y IV completadas.
- NotebookClient: celdas demostrativas completas ejecutadas; no se usó para rellenar celdas de respuesta.
- El paquete local de la skill se regeneró con `python .agents/skills/matematicas-aplicadas/scripts/package_skill.py`.

## Alcance pendiente

Simuladores y videos quedan fuera de esta pasada, de acuerdo con la instrucción vigente. Falta publicar esta revisión global y comprobar los cuatro sitios desplegados.
