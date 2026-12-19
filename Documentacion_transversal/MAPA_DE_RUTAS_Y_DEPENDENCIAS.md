# Mapa de rutas y dependencias

| Área | Ruta canónica | Relación / publicación |
|---|---|---|
| Cursos I–IV | `Matematicas_Aplicadas_{I,II,III,IV}/` en raíz | Cada uno conserva su identidad curricular. |
| Resultados de aprendizaje | `01_Resultados_de_aprendizaje/` | Catálogo y resultados del curso. |
| Recursos digitales | `02_Recursos_digitales/` | Contiene `Videos/` y `Simuladores_y_herramientas/` (o `Simuladores/` según material fuente). |
| Guiones y cortes | `02_Recursos_digitales/Videos/` | Guiones editoriales excluidos de Pages; solo cortes finales aprobados enlazados. |
| Experimentos | `03_Experimentos_de_aprendizaje/` | Laboratorios y notebooks por unidad. |
| Evaluación | `04_Evaluacion_de_resultados/` | Entregas, Colabs, jornadas/proyectos según curso. |
| Documentación | `05_Documentacion_y_archivo/` | Material curricular, mapas, fuentes y evidencias; `_archivo/` y `_paquetes_fuente/` excluidos de Pages. |
| Docencia | `Paquete_Docente/` | Soluciones y recursos docentes; excluidos completamente de Pages. |
| Producción Manim | `Matematicas_Aplicadas_I/02_Recursos_digitales/Videos/Produccion_Manim/` | Fuentes del piloto V000 derivadas y V001 integrales; no se copia al sitio público. |
| Portal web | `Documentacion_transversal/sitio/index.html` | El workflow publica portal y cuatro sitios MyST estudiantiles. |

El workflow usa `BASE_URL=/{nombre_repo}/{nombre_curso}` y copia cada `myst build --html` en una subruta propia. El índice de navegación define qué cuadernos se publican; `project.exclude` mantiene fuera el paquete docente, el archivo de correcciones, los ZIP fuente, los guiones y Manim.
