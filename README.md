# Matemáticas Aplicadas I–IV

Repositorio de trabajo para los cuatro cursos de Matemáticas Aplicadas. Reúne sus materiales de curso y conserva el entorno Manim para producir videos conceptuales que apoyan los laboratorios.

## Cursos

Los materiales recibidos el 17 de diciembre de 2026 están organizados por curso y audiencia:

- [`cursos/Matematicas_Aplicadas_I/`](cursos/Matematicas_Aplicadas_I/)
- [`cursos/Matematicas_Aplicadas_II/`](cursos/Matematicas_Aplicadas_II/)
- [`cursos/Matematicas_Aplicadas_III/`](cursos/Matematicas_Aplicadas_III/)
- [`cursos/Matematicas_Aplicadas_IV/`](cursos/Matematicas_Aplicadas_IV/)

Cada carpeta de curso muestra en su raíz los resultados de aprendizaje, recursos digitales, laboratorios, notebooks, entregas/evaluaciones y proyecto. `Paquete_Docente/` contiene por separado los materiales docentes de circulación restringida; revisar permisos antes de publicar o compartir este repositorio.

La arquitectura, auditorías, matrices, cronogramas, archivos fuente y los ocho ZIP originales están en [`docs/arquitectura_digital_i_iv/`](docs/arquitectura_digital_i_iv/). El resumen del estado y los límites de la entrega está en [`docs/estado_repositorio_i_iv.md`](docs/estado_repositorio_i_iv.md).

## Arquitectura de recursos

La entrega organiza 21 resultados de aprendizaje, 24 simuladores HTML autocontenidos, 12 laboratorios y 27 IDs de videos conceptuales (I: 7, II: 7, III: 6, IV: 7). Los videos se agrupan por bloques conceptuales y se referencian desde los laboratorios; no se asigna uno a cada Colab o cuaderno. Los simuladores pueden apoyar laboratorios y actividades calificables cuando aportan valor.

Los archivos multimedia y proyectos Manim de esos 27 videos aún no forman parte de los paquetes de cursos. Se integrarán conservando sus IDs cuando se incorpore el material audiovisual correspondiente.

## Producción audiovisual

El entorno del repositorio sigue usando Windows 11, Python 3.13 administrado por `uv` y Manim Community.

```powershell
uv python install 3.13
uv sync
uv run manim checkhealth
```

La producción audiovisual también está organizada por curso: [`videos/Matematicas_Aplicadas_I/`](videos/Matematicas_Aplicadas_I/) contiene V000, sobre derivadas, y V001, sobre sumas de Riemann. Ambos son parte de Aplicadas I. Para vincular proyectos y renders con los catálogos de los cursos, se mantienen los IDs estables y el contrato de [`docs/arquitectura_digital_i_iv/GUIA_INTEGRACION_REPOSITORIO_MANIM.md`](docs/arquitectura_digital_i_iv/GUIA_INTEGRACION_REPOSITORIO_MANIM.md).

Las instrucciones completas de entorno están en [`docs/instalacion_windows.md`](docs/instalacion_windows.md). Los renders, medios generados y cachés siguen excluidos de Git por `.gitignore`.
