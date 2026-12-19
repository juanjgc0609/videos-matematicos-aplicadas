# Guía para integrar el repositorio audiovisual Manim

El repositorio de producción audiovisual se integrará después, cuando se comparta su estructura real. Esta guía evita que la arquitectura de los cursos dependa de una herramienta específica y establece un contrato de nombres para enlazarlo sin rehacer los cuadernos.

## 1. Mantener los identificadores como clave de unión

Cada video futuro debe conservar el ID ya asignado en `02_Recursos_digitales/Videos/README.md`, por ejemplo `VID-MAI-U2-01`. Ese ID debe aparecer en el nombre del proyecto/escena y en el archivo de catálogo. No usar el nombre del cuaderno como única clave: un video puede apoyar varios cuadernos.

## 2. Convención sugerida para el repositorio de producción

```text
Repositorio_Manim/
├── README.md
├── catalogo_videos.csv
├── Matemáticas_Aplicadas_I/
│   └── VID-MAI-U2-01_derivada_como_tasa_de_cambio/
│       ├── escena.py
│       ├── assets/
│       └── renders/
├── Matemáticas_Aplicadas_II/
├── Matemáticas_Aplicadas_III/
└── Matemáticas_Aplicadas_IV/
```

La estructura anterior es una convención propuesta, no una descripción del repositorio Manim que todavía no se ha recibido. Se adaptará a la estructura real del proyecto al momento de fusionarlo.

## 3. Catálogo mínimo de unión

El catálogo del repositorio audiovisual debe contener, como mínimo:

| Campo | Uso |
|---|---|
| `video_id` | Clave estable, igual al ID del curso. |
| `course` | I, II, III o IV. |
| `unit` | Unidad curricular. |
| `title` | Título pedagógico. |
| `source_project` | Ruta del proyecto/escena Manim. |
| `render_file` | Ruta del MP4/WebM final. |
| `duration_seconds` | Duración del video. |
| `status` | borrador, renderizado, revisado, publicado. |

## 4. Flujo recomendado para fusionar

1. Recibir el ZIP o repositorio de Manim y revisar primero su árbol de carpetas, dependencias y convenciones; no copiar entornos virtuales ni carpetas `site-packages` al repositorio docente/estudiantil.
2. Cruzar `video_id` del catálogo Manim con los IDs de `02_Recursos_digitales/Videos/README.md` y `MATRIZ_GENERAL_VIDEOS_SIMULADORES_LABORATORIOS.csv`.
3. Copiar únicamente los renders finales y, si se necesita mantenerlos versionados, los recursos fuente seleccionados. Mantener los proyectos de producción en un repositorio de autoría separado cuando sea más conveniente.
4. Colocar el archivo final en `02_Recursos_digitales/Videos/` o alojarlo en el medio institucional acordado; actualizar el catálogo y los bloques de referencia de los **laboratorios**. No crear bloques de video individuales en las Colabs/Entregas.
5. Probar cada enlace desde el sitio publicado y desde el notebook de laboratorio. Las Colabs/Entregas mantienen los vínculos a simuladores cuando corresponda, pero no reciben un video por actividad.
6. Validar accesibilidad: subtítulos o transcripción, duración apropiada, controles de reproducción y licencia/atribución de recursos externos.

## 5. Qué no hacer

- No copiar un entorno virtual de Windows dentro de los repositorios publicados.
- No cambiar los IDs de video al mover archivos entre carpetas.
- No producir un video independiente por cada cuaderno si una pieza conceptual puede reutilizarse.
- No insertar rutas inventadas ni enlaces rotos en las Colabs: hasta tener los renders, el bloque muestra el ID y el estado pendiente.
- No asumir Kokoro ni otra tecnología del ejemplo. Se integrará Manim de acuerdo con el repositorio real que se comparta.
