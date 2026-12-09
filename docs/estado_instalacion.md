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
- El usuario eligió la voz Alex y confirmó que el audio del portátil volvió a la normalidad tras reiniciarlo.
- Se generó una cortinilla sonora original de dos segundos y se sincronizó la identificación del curso después del hook.
- Escena 2, identidad del curso: preview 854×480, 15 fps, 13.07 s, con cortinilla y voz sincronizada: `media/videos/escena_02/480p15/IdentidadCurso.mp4`.
- Escena 3, secante a decisión: preview 854×480, 15 fps, 43.73 s; video y voz quedan sincronizados: `media/videos/escena_03/480p15/SecanteAlaDecision.mp4`.
- Escena 4, seis aplicaciones: preview 854×480, 15 fps, 35.73 s; video y voz quedan sincronizados: `media/videos/escena_04/480p15/SeisAplicaciones.mp4`.
- La escena 4 anima seis microescenarios enlazados: red eléctrica, condensador, control de dron, mecánica, reactor químico y relieve de pérdida de un modelo.
- Se actualizó la narración maestra y el SRT para incorporar la entrada de dos segundos en la escena de identidad. El audio maestro dura ahora aproximadamente 5 min 53 s.
- Git está inicializado localmente en `master`, sin remoto configurado. Primer commit local: `55a7885` (`Start V000 pilot with Alex narration`). Los WAV, videos renderizados y pesos del modelo se excluyen del repositorio.
- El guion completo quedó convertido en ocho escenas Manim narradas: hook, cortinilla e identidad, secante a decisión, seis aplicaciones, protección de la red británica, casos y promedio semanal, compromiso de error y cierre con el Laboratorio 1.
- Se ensambló el primer corte integrado de revisión: `media/preview/V000_primer_corte_revision.mp4`, 854×480 a 15 fps, 5:53.83, H.264/AAC estéreo 48 kHz y subtítulos seleccionables. El audio de revisión se normalizó aproximadamente a −16 LUFS y −1.5 dBTP; esto no es aún mezcla ni máster final.
- Subtítulos de revisión: `media/preview/V000_preview.srt`. Informe de ensamblaje: `media/preview/reporte_preview.json`. Los archivos grandes de medios siguen fuera de Git.
- Se creó en DaVinci Resolve 21 el proyecto `V000 - La pendiente que puede apagar una ciudad`, con la línea de tiempo `V000_Corte_Revision` que contiene el corte integrado. Resolve lo guarda en su biblioteca local de proyectos; todavía no se exportó un `.drp` portátil.
- Hito para repositorio remoto alcanzado el 2026-12-09: ya existen las ocho escenas y el corte integrado de revisión. El código y la documentación se pueden subir después de elegir proveedor y destino; todavía no hay remoto configurado ni archivos subidos. Avisaré antes de conectar la cuenta y hacer el primer push.

## Pendiente de producción

- Revisar el corte integrado escena por escena: legibilidad, sincronía, transiciones, pronunciación de nombres y subtítulos.
- Ajustar mezcla de voz en Fairlight; la normalización del preview sirve solo para revisión y no sustituye una mezcla final.
- Cuando se elija el remoto, preparar y revisar `.gitignore`, subir el código fuente y documentación, y guardar los medios pesados en almacenamiento adecuado; no incluir WAV ni pesos de Kokoro en Git.
- Exportar una copia portátil `.drp` del proyecto de Resolve y enlazar los medios si se necesita abrir la edición en otro equipo.
- Renderizar el máster a 1080p30 y terminar la exportación en Resolve.

## Nota de terminal

WinGet añadió los directorios de `uv` y FFmpeg al PATH del usuario. La consola que ya estaba abierta no recargó el cambio; una PowerShell nueva debe reconocerlos.
