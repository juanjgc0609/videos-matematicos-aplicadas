# Estado del repositorio tras la actualización I–IV

## Alcance actual

El repositorio conserva su entorno de producción audiovisual y ahora incorpora los materiales de los cuatro cursos de Matemáticas Aplicadas. La raíz de cada carpeta `cursos/Matematicas_Aplicadas_{I,II,III,IV}/` contiene la arquitectura estudiantil extraída del ZIP: `01_Resultados_de_aprendizaje/`, `02_Recursos_digitales/` (Videos y Simuladores), `Laboratorios/`, `Notebooks/`, `Entregas/` o `Evaluaciones/`, `Proyecto/` y archivo histórico cuando existe. El paquete docente completo está separado dentro de `Paquete_Docente/`. Los ocho ZIP originales y toda la documentación de la entrega se preservan en `docs/arquitectura_digital_i_iv/`.

Los proyectos de video están agrupados por curso bajo `videos/`. El material audiovisual existente pertenece a Aplicadas I: V000 cubre derivadas y V001 sumas de Riemann. V000 mantiene rótulos curriculares heredados de Unidad 1 en parte de sus documentos, aunque el mapa oficial del curso ubica las derivadas en Unidad 2; corregirlos antes de una nueva exportación. Los catálogos de cursos conservan los IDs de video previstos para enlazarse cuando se integren renders.

## Contexto de la arquitectura digital recibida

- Distribución en 16 semanas para cada curso, acompañada por cuatro propuestas de cronograma y un mapeo transversal.
- 21 resultados de aprendizaje; 24 simuladores HTML autocontenidos (I: 7, II: 5, III: 5, IV: 7).
- 12 guías de laboratorio (tres por curso) y 27 IDs de videos conceptuales (I: 7, II: 7, III: 6, IV: 7).
- Los videos están asociados a los laboratorios como bloques conceptuales; no hay un video asignado a cada Colab o notebook.
- Los simuladores sí se usan desde laboratorios y Colabs/Entregas cuando apoyan la exploración.
- No hay MP4, escenas ni scripts Manim en estos paquetes. La guía incluida describe el contrato para integrar después el repositorio audiovisual real manteniendo los IDs.
- Según las auditorías recibidas, se validó el formato de 134 notebooks y 137 enlaces locales; no se ejecutaron exhaustivamente las celdas ni se compiló el sitio MyST completo. Los 24 simuladores se probaron en navegador en los estados descritos por los informes.
- El mapeo indica créditos, horas, cortes, evaluaciones y semanas propuestos/conservados del material recibido. Los sílabos oficiales vigentes no venían dentro del ZIP, por lo que sus documentos piden cotejo institucional antes de aprobar o publicar decisiones administrativas.

## Límites entre solicitud y documentos del ZIP

La solicitud del usuario fue ampliar y actualizar el repositorio con el contexto del ZIP para los cuatro cursos. El archivo `PROMPT_CONTINUIDAD_REDIMENSIONAMIENTO_MANIM_SIMULADORES.md` y las demás guías se conservan como documentos de referencia del proyecto. Sus instrucciones describen el flujo de trabajo que se propone para tareas posteriores; no constituyen por sí solas una solicitud de producir videos, rehacer simuladores, publicar materiales ni ejecutar etapas posteriores.

## Organización

- [`../cursos/`](../cursos/): cuatro estructuras estudiantiles completas en la raíz de cada curso y sus paquetes docentes en `Paquete_Docente/`.
- [`../videos/`](../videos/): proyectos Manim organizados por curso; los actuales V000 y V001 están en Aplicadas I.
- [`arquitectura_digital_i_iv/`](arquitectura_digital_i_iv/): entrega fuente completa, incluidas matrices, auditorías, cronogramas, prompt y ZIP originales.
- [`mapa_curricular_aplicadas_I.md`](mapa_curricular_aplicadas_I.md): alcance oficial de Matemáticas Aplicadas I documentado previamente y su relación con el nuevo paquete.

Los paquetes docentes tienen materiales de circulación restringida. Comprobar destinatarios y permisos antes de compartir el repositorio.
