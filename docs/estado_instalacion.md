# Estado de instalación

Actualizado: 2026-12-09

## Instalado y verificado

- Git ya estaba instalado y la identidad de Git ya estaba configurada.
- `uv` 0.13.13, instalado mediante WinGet.
- Python 3.13.18, administrado por `uv` para este proyecto.
- `uv sync` completó y generó `uv.lock` y el entorno `.venv`.
- Manim Community 0.22.1.
- MiKTeX 25.12; se actualizó la base de paquetes y se aplicaron los paquetes disponibles.
- FFmpeg Essentials 9.0.2, instalado mediante WinGet.
- Audacity 4.0.2.
- DaVinci Resolve 21.2.1.7, instalado en `C:\Program Files\Blackmagic Design\DaVinci Resolve`; Windows lo registra como 21.2.10007.
- Manim `checkhealth`: Python, ejecutable Manim, LaTeX y `dvisvgm` aparecen como aprobados. El proceso terminó con “aborted” únicamente porque preguntó interactivamente si debía renderizar una segunda escena; el render explícito de abajo sí terminó.
- Render de `PrimeraIdea` completado a calidad baja (480p15): `media/videos/escena_01/480p15/PrimeraIdea.mp4`.
- Prueba en Resolve completada: importó video y audio y exportó `PruebaResolve.mp4` en Descargas. El archivo es H.264, 1920×1080, 24 fps, 4.01 s, con audio AAC a 48 kHz estéreo.

## Pendiente

- Para el video final, renderizar Manim en calidad 1080p30; el hook actual es una vista previa 480p30.
- Inkscape, Blender, Motion Canvas y `manim-voiceover`: no instalados; esperar a que una escena concreta los justifique.
- Revisar pronunciación, ritmo y niveles de la narración completa de Alex antes de aceptar el audio maestro.

## Producción del primer video — 2026-12-09

- El usuario definió V000 para la Unidad 1 de Matemáticas Aplicadas: derivada como rapidez de cambio estimada con secantes, aplicaciones, evento eléctrico de Gran Bretaña de 2019, tendencia de casos COVID-19 y compromiso entre tamaño del intervalo y ruido.
- Se redactaron una ficha, un guion narrativo y un storyboard con hook antes de la identidad del curso, escenas vectoriales narrativas y cierre hacia el Laboratorio 1.
- Se verificaron las cifras del evento británico con los informes de Ofgem/ESO: ~350 MW de generación distribuida estimados por RoCoF; 931 MW de demanda desconectados por LFDD al activarse por debajo de 48.8 Hz.
- Se corrigió la distinción conceptual: 6° se refiere históricamente a protección vector shift, mientras 20° se cita en el contexto de ride-through de IEEE 1547-2018; no son ajustes de RoCoF equivalentes.
- Kokoro local instalado como extra opcional reproducible (`kokoro-onnx` y `soundfile`); se generaron audiciones de dos voces españolas sin transmitir el guion a un servicio externo.
- El usuario eligió `em_alex`; se creó un generador de narración por párrafos que prepara WAV por escena, pista maestra, tiempos reales y subtítulos SRT.
- Narración completa generada localmente con Alex, 5 min 50 s; WAV por escena/párrafo, WAV maestro, `timing.json` y SRT: `media/audio/V000_Alex/` (ignorado por Git).
- Hook de Manim renderizado con narración sincronizada: 854×480, 30 fps, 31.0 s, H.264 + AAC estéreo 48 kHz: `media/videos/escena_01/480p30/HookRedBritanica.mp4`. Es una previsualización, no el corte final.
- Pendiente: revisión visual final del hook, elegir voz, desarrollar escenas restantes, sincronizar audio y subtítulos, renderizar fuente a 1080p30 y terminar montaje en Resolve.

## Nota de terminal

WinGet añadió los directorios de `uv` y FFmpeg al PATH del usuario. La consola que ya estaba abierta no recargó el cambio; una PowerShell nueva debe reconocerlos.
