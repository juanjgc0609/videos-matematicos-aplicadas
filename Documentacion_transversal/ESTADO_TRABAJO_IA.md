# Estado de trabajo: Matemáticas Aplicadas I–IV

**Actualizado:** 2026-12-19  
**Base observada:** commit `a259b92` más los cambios locales de la skill y de los cuatro cursos.

## Alcance completado

Se integraron y revisaron localmente los cuatro cursos con la arquitectura digital acordada y la retroalimentación editorial acumulada. III y IV se alinearon con el syllabus oficial: tres Cuadernos Colab (10 % cada uno), tres Jornadas (20 % cada una) y proyecto (10 %). Los materiales quedaron agrupados por unidad, secuencia de aprendizaje y evaluación.

El Cuaderno 12 de Aplicadas III sobre campos vectoriales e integrales de línea y superficie forma parte de la Unidad 3. De los repositorios antiguos de III, únicamente los applets de integrales dobles y triples se trasladaron a Aplicadas II; los applets restantes de álgebra lineal y otros temas permanecen en III.

Se revisaron títulos duplicados, créditos y licencias, referencias, calendarios, ejercicios, laboratorios y ubicación de experiencias interactivas. Los créditos visibles quedan a nombre de Aníbal Sosa. Los simuladores tienen enlaces con destino único por cuaderno y se mejoraron para permitir exploración interactiva.

## Notebooks y sitios

- 60 cuadernos activos y 12 laboratorios tienen sus celdas de código ejecutadas y guardadas: 354 celdas en total, ninguna pendiente.
- Las entregas y evaluaciones con celdas de respuesta vacías se conservaron como instrumentos para estudiantes; no se precargaron soluciones.
- Auditoría estructural: 102 notebooks activos inspeccionados, 0 errores y 0 avisos; 54 simuladores con propietario único.
- Se analizaron 1,788 archivos notebook JSON sin errores.
- JavaScript inline: 348 scripts comprobados con `node --check`, 0 errores.
- Builds MyST HTML: I (38 páginas), II (31), III (31) y IV (35), todos correctos.

## Videos V000 y V001

Se conservan las animaciones y el cuerpo de los episodios. Solo se ajustó el cierre de V000 para anunciar el Laboratorio 2 real de optimización de bombeo, búsqueda acotada y sensibilidad. Solo se ajustó la escena final de V001 para anunciar el Laboratorio 3 real: estimación de energía con cuadratura y enfriamiento de Newton con Euler, comparado con la solución exacta. Colab 12 queda como recurso separado, no como el laboratorio.

El audio y la sincronía de los cierres anteriores ya no corresponden a los textos actualizados. La generación de voz, sincronización y corte de revisión quedan pendientes. No se ha renderizado ni aprobado un nuevo corte o máster.

## Publicación

Los cambios están en el workspace local. No se hizo commit, push ni despliegue. La publicación audiovisual sigue pendiente de contar con los cierres corregidos en un corte concreto y revisable.
