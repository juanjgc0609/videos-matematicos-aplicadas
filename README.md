# Estudio de videos matemáticos

Proyecto reproducible para diseñar, verificar y producir videos matemáticos universitarios con Manim Community.

## Requisitos del proyecto

- Windows 11
- Python 3.13 administrado por `uv` (independiente del Python global/Conda)
- Cursor ya está instalado; VS Code también sirve si se prefiere
- Git

## Preparar el entorno

Desde PowerShell, en esta carpeta:

```powershell
uv python install 3.13
uv sync
uv run manim checkhealth
```

Para abrir el proyecto en Cursor:

```powershell
cursor .
```

## Render de revisión

```powershell
uv run manim -ql --fps 15 videos/V000_piloto/escenas/escena_01.py HookRedBritanica
```

## Render maestro de V000

Renderiza cada escena a 1080p30 y luego ensambla el máster sin subtítulos:

```powershell
uv run manim -qh --fps 30 videos/V000_piloto/escenas/escena_01.py HookRedBritanica
uv run python tools/ensamblar_master_v000.py
```

Repite el primer comando para las demás clases listadas en `tools/ensamblar_master_v000.py`. El máster queda en `media/masters/V000_final_1080p30.mp4`.

Los renders, medios generados y cachés quedan fuera de Git; el código, las fichas, los guiones, el storyboard y las configuraciones sí se versionan. Los medios finales se distribuyen como adjuntos de una publicación privada del repositorio.

## Estructura

- `src/estudio/`: funciones visuales compartidas
- `videos/V000_piloto/`: ficha, guion, storyboard, escenas y documentación del primer video
- `recursos/`: recursos con licencia registrada
- `docs/`: instalación y decisiones de producción

La guía detallada de instalación está en [`docs/instalacion_windows.md`](docs/instalacion_windows.md).
