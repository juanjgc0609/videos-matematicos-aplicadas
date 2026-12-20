# Auditoría e implementación de la skill del ecosistema

**Fecha:** 2026-12-19  
**Objetivo:** actualizar la skill para gobernar el proyecto completo de Matemáticas Aplicadas I–IV y preservar el skill audiovisual existente como módulo. No se modificaron materiales académicos de los cuatro cursos en esta tarea.

## Auditoría realizada

Se inspeccionaron la arquitectura de raíz (`README.md`), `Documentacion_transversal/README.md`, el estado y decisiones curriculares existentes, las matrices transversales, los `myst.yml` y README de cada curso, las rutas activas de notebooks, entregas, laboratorios y simuladores, y el paquete completo actual de skill de video (punto de entrada, referencias, plantillas, ejemplos y metadatos de interfaz). Se indexaron los 33 ZIP versionados y se comprobaron los nombres/extensiones internos en busca de documentos de syllabus.

La arquitectura de los cuatro cursos ya existe; la skill anterior estaba centrada en video. Había guía especializada útil de Manim, narrativa, voz y QA, pero carecía de un punto de entrada para los subsistemas curriculares, notebook, simulador, evaluación, laboratorio, calendario y trazabilidad. Además, algunas instrucciones estaban desactualizadas: llamaban al repositorio privado y el uso de “syllabus” no seguía la preferencia editorial actual.

El inventario por nombre/extensión no encontró syllabus en PDF/DOCX/XLSX/ODS ni syllabus dentro de los ZIP inspeccionados. No se afirma que no exista una fuente institucional externa; localizarla es requisito previo a cambios curriculares nuevos.

## Arquitectura implementada

- `.agents/skills/matematicas-aplicadas/SKILL.md`: punto de entrada y enrutamiento para I–IV.
- `references/01_gobierno_y_curriculo.md`: jerarquía de fuentes, discrepancias y anclas curriculares.
- `references/02_notebooks_y_edicion.md`: matemática, formato, código, encabezados y control editorial.
- `references/03_simuladores_y_recursos.md`: GeoGebra, interacción y propietario único por simulador.
- `references/04_evaluacion_y_laboratorios.md`: diferencias entre entregas y laboratorios.
- `references/05_carga_y_calendarios.md`: carga real, sesiones, jornadas y forma visual.
- `references/06_trazabilidad_memoria_y_qa.md`: memoria, dependencias, reanudación y niveles de verificación.
- `scripts/audit_structure.py`: comprobación de carpetas, JSON de notebooks, enlaces HTML a simuladores y reuso entre notebooks; no modifica archivos.
- `scripts/package_skill.py`: paquete ZIP reproducible con la skill integral y el módulo de video requerido.
- `plantillas/`: esquemas CSV para decisiones, correcciones y trazabilidad.
- `Documentacion_transversal/REGISTRO_DECISIONES_IA.csv`, `REGISTRO_CORRECCIONES_IA.csv` y `ESTADO_TRABAJO_IA.md`: memoria persistente enlazada desde la documentación transversal.
- `.agents/skills/video-matematicas-aplicadas/`: se conserva el material especialista; se alinea su vocabulario, autorización de Git y alcance con el skill principal.
- `Documentacion_transversal/paquetes_skills/matematicas-aplicadas.skill`: artefacto distribuible con ambas skills.

## Decisiones y controles convertidos en reglas

Se incorporaron la estructura I/U1–U3 y la regla de no reincorporar integración a U1; los ID V000/V001 y su discrepancia histórica; crédito editorial único de Aníbal Sosa y término `syllabus`; propiedad de simulador por cuaderno; balance de competencias en entregas y carácter aplicado de laboratorios; evaluación de carga antes de jornadas; calendarios visuales Clase 1/Clase 2; y precedencia de fuentes curriculares. Las propuestas y faltantes quedan en estado `PENDIENTE` o `PROVISIONAL`, no se presentan como aprobaciones.

## Validación ejecutada

- `python .agents/skills/matematicas-aplicadas/scripts/audit_structure.py`: inspeccionó 102 notebooks activos (I: 30; II: 22; III: 23; IV: 27). Todos los JSON se pudieron leer.
- El auditor encontró **13 errores preexistentes**: once de propietario compartido (cinco páginas de simulador se enlazan desde 17 notebooks en III; seis desde 22 notebooks en IV) y dos de crédito editorial en los `myst.yml` de III y IV. También informa cuatro avisos: faltan páginas de créditos en III–IV y el README raíz declara 11 cuadernos en II–III, aunque cada carpeta activa contiene 12. I–II no presentan estas discrepancias estructurales. No corregí materiales de esos cursos porque el alcance actual es la skill y el siguiente paso depende del usuario. El auditor termina con código 1 para no ocultar los defectos.
- Se ejecutó `package_skill.py`; el archivo contiene 31 miembros, `ZipFile.testzip()` terminó sin errores y contiene ambas entradas `SKILL.md`. El paquete final se regenera tras la última edición de la skill.
- Se comprobaron los enlaces relativos Markdown de ambas skills; todos resuelven.
- Se revisó el listado de los 33 ZIP versionados; ninguno contiene syllabus con las extensiones revisadas.

## Hallazgos pendientes

1. `myst.yml` de Aplicadas III y IV todavía incluye otros nombres de editoría; la decisión vigente es crédito único a Aníbal Sosa.
2. El README raíz reporta 11 notebooks para Aplicadas II y III; las rutas activas tienen 12 archivos `.ipynb` en cada curso. Clasificar troncales/complementarios y corregir el conteo después de verificar navegación MyST.
3. Corregir asignación duplicada de simuladores en III–IV según los notebooks propietarios elegidos por el usuario.
4. Localizar los syllabus oficiales vigentes antes de realizar un rediseño curricular.
5. No se hizo auditoría semántica completa de cada fórmula, ejecución de celdas, prueba visual de cada sitio ni aprobación pedagógica. La validación estructural no reemplaza esas revisiones.

## Reanudación

La siguiente sesión debe comenzar en `.agents/skills/matematicas-aplicadas/SKILL.md`, consultar `Documentacion_transversal/ESTADO_TRABAJO_IA.md` y atender la siguiente indicación del usuario. Las tareas de III–IV anteriores siguen pendientes; no se hicieron cambios sobre ellas en esta implementación.
