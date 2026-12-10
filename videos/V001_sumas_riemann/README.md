# V001 — De una tasa a un total

Video de la Unidad 3 de Matemáticas Aplicadas I sobre sumas de Riemann, integral definida y acumulación.

## Archivos fuente

- `guion.md`: narración de ocho escenas y guía visual.
- `storyboard.yaml`: orden, objetivos y datos principales.
- `ficha.md`: alcance, cálculos y comprobaciones didácticas.
- `escenas/riemann.py`: escenas vectoriales en Manim.
- `voz_textos.json`: texto exacto entregado a Fish Audio.
- El ZIP de entrega incluye los ocho MP3 de origen de la voz Andrés y el registro de tiempos.

## Render reproducible

Desde la raíz del repositorio, con el entorno del proyecto instalado:

```powershell
.\.venv\Scripts\python.exe tools\preparar_voz_v001.py
.\.venv\Scripts\manim.exe -qh --fps 30 --media_dir media videos\V001_sumas_riemann\escenas\riemann.py HookMedidor IdentidadCurso TasaAIntegral CondicionInicial Aplicaciones EjemploColab12 Precision CierreLaboratorio
.\.venv\Scripts\python.exe tools\ensamblar_master_v001.py
```

El máster se guarda en `media/masters/V001_final_1080p30.mp4`. Manim, FFmpeg y Fish Audio Andrés son necesarios para rehacer todos los medios; el paquete de fuentes conserva los audios ya generados para poder volver a ensamblar sin consumir créditos.

## Decisiones audiovisuales

- 1920×1080, 30 fps, H.264 y AAC a 48 kHz.
- Voz sintética Andrés de Fish Audio, con énfasis y pausas automáticas.
- Sin subtítulos incrustados ni pista de subtítulos.
- Narración y efectos se incorporan por escena; los huecos entre escenas son de 0,28 s.
- Los valores del medidor son una simulación didáctica, no mediciones reales.
