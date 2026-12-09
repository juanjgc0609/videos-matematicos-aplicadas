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

## Render de prueba

```powershell
uv run manim -pql videos/V000_piloto/escenas/escena_01.py PrimeraIdea
```

Los renders y las cachés quedan fuera de Git. El código, fichas, guiones, storyboards y configuraciones sí se versionan.

## Estructura

- `src/estudio/`: funciones visuales compartidas
- `videos/V000_piloto/`: ficha, guion, storyboard, escenas y documentación del primer video
- `recursos/`: recursos con licencia registrada
- `docs/`: instalación y decisiones de producción

La guía detallada de instalación está en [`docs/instalacion_windows.md`](docs/instalacion_windows.md).
