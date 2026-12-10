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

## Estado de V000

- El usuario aprobó la voz Andrés y el corte integrado de revisión, sin subtítulos ni personaje en pantalla.
- Máster final renderizado y verificado: `media/masters/V000_final_1080p30.mp4`, H.264, 1920×1080, 30 fps constantes, AAC estéreo a 48 kHz, 6:03.30, sin subtítulos ni pista de subtítulos.
- El máster se normalizó a aproximadamente −16 LUFS integrados; la medición da un pico verdadero de −2.63 dBTP.
- Las duraciones de video y audio difieren en 0.10 s; los cambios de escena y la narración por párrafos usan el mismo mapa temporal de Andrés. Se inspeccionaron las escenas del relé, los 931 MW, la gráfica semanal y el cierre en el máster.
- El paquete de medios fuente `V000_audio_fuente_Andres.zip` contiene los 36 MP3 originales, los WAV sincronizados y `timing.json`.
- Código y documentación subidos a [videos-matematicos-aplicadas](https://github.com/juanjgc0609/videos-matematicos-aplicadas), repositorio privado en la rama `master`.
- Publicación privada `v000-final` creada con el máster 1080p30 y el ZIP de audio fuente; ambos archivos se descargaron desde GitHub y sus SHA-256 coinciden con los locales.
- Inkscape, Blender, Motion Canvas y `manim-voiceover`: no instalados; esperar a que una escena concreta los justifique.

## Producción del primer video — 2026-12-09

- El usuario definió V000 para la Unidad 1 de Matemáticas Aplicadas: derivada como rapidez de cambio estimada con secantes, aplicaciones, evento eléctrico de Gran Bretaña de 2019, tendencia de casos COVID-19 y compromiso entre tamaño del intervalo y ruido.
- Se redactaron una ficha, un guion narrativo y un storyboard con hook antes de la identidad del curso, escenas vectoriales narrativas y cierre hacia el Laboratorio 1.
- Se verificaron las cifras del evento británico con los informes de Ofgem/ESO: ~350 MW de generación distribuida estimados por RoCoF; 931 MW de demanda desconectados por LFDD al activarse por debajo de 48.8 Hz.
- Se corrigió la distinción conceptual: 6° se refiere históricamente a protección vector shift, mientras 20° se cita en el contexto de ride-through de IEEE 1547-2018; no son ajustes de RoCoF equivalentes.
- Kokoro local instalado como extra opcional reproducible (`kokoro-onnx` y `soundfile`); se generaron audiciones de dos voces españolas sin transmitir el guion a un servicio externo.
- El usuario eligió `em_alex`; se creó un generador de narración por párrafos que prepara WAV por escena, pista maestra, tiempos reales y subtítulos SRT.
- Narración completa generada localmente con Alex; WAV por escena/párrafo, WAV maestro y `timing.json`: `media/audio/V000_Alex/` (ignorado por Git). La versión de video se entrega sin subtítulos.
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
- Se ensambló una nueva versión de revisión después de la retroalimentación: `media/preview/V000_primer_corte_revision.mp4`, 854×480 a 15 fps, 6:03.34, H.264/AAC estéreo 48 kHz, sin subtítulos ni pista de subtítulos. El audio se normalizó aproximadamente a −16 LUFS y −1.5 dBTP; todavía es una mezcla de revisión, no el máster final.
- Se revisaron fotogramas en 00:58, 01:02, 01:37, 02:03, 02:07, 03:25, 03:34, 03:49, 05:40 y 05:44. Se ajustaron posiciones y rastros para que la secante larga se distinga, las líneas convergentes queden limitadas a su explicación, los títulos no se encimen y las comparaciones de RoCoF/vector shift no arrastren gráficos de otra escena.
- Las escenas 4, 5 y 8 se volvieron a renderizar tras la inspección; las ocho escenas del nuevo corte corresponden a la voz Alex y sus tiempos por frase. Los medios grandes siguen fuera de Git.
- En una revisión posterior, se quitó el conector rojo que cruzaba del relé a los generadores; tres marcas × identifican ahora las fuentes que se desconectan. En la gráfica de notificaciones, los datos sintéticos muestran ambos domingos bajos y el repunte del lunes; la altura de cada barra se calcula con la escala exacta del eje para que todas toquen la base.
- Tras revisar la referencia visual de Codist, se volvió a pulir la escena 4: posición, velocidad y aceleración se trazan a la vez que se mueve la bola; la concentración del reactor se dibuja conforme avanza la reacción; las transiciones despejan el título anterior antes de introducir el nuevo. Se renderizó y se incorporó al corte de revisión actualizado.
- Se generó en Fish Audio una prueba de 410 caracteres con la voz Andrés y Drama 3, usando dirección de actuación en español y énfasis explícito; la herramienta produjo dos tomas de 16 s y 15 s. El usuario aprobó la voz y pidió revisar su sincronía con las animaciones.
- La narración actual de Alex suma aproximadamente 911 palabras en 344.3 s hablados (159 ppm). La prueba de Andrés tiene 37 palabras en 15–16 s (139–148 ppm), entre 7 % y 12 % más lenta; sus duraciones reales por frase harán falta para recalibrar el video completo.
- Se creó en DaVinci Resolve 21 el proyecto `V000 - La pendiente que puede apagar una ciudad`, con la línea de tiempo `V000_Corte_Revision` que contiene el corte integrado. Resolve lo guarda en su biblioteca local de proyectos; todavía no se exportó un `.drp` portátil.
- Hito para repositorio remoto alcanzado el 2026-12-09: ya existen las ocho escenas y el corte integrado de revisión. El código y la documentación se pueden subir después de elegir proveedor y destino; todavía no hay remoto configurado ni archivos subidos. Avisaré antes de conectar la cuenta y hacer el primer push.

## Pendiente de producción

- Revisar el nuevo corte completo: legibilidad, sincronía, transiciones y pronunciación de nombres. La versión entregada va sin subtítulos y sin personaje en pantalla.
- Ajustar mezcla de voz en Fairlight; la normalización del preview sirve solo para revisión y no sustituye una mezcla final.
- Cuando se elija el remoto, preparar y revisar `.gitignore`, subir el código fuente y documentación, y guardar los medios pesados en almacenamiento adecuado; no incluir WAV ni pesos de Kokoro en Git.
- Exportar una copia portátil `.drp` de Resolve solo si se requiere continuar la edición de la línea de tiempo de revisión en otro equipo; el máster final se ensambló desde las escenas de Manim.

## Nota de terminal

WinGet añadió los directorios de `uv` y FFmpeg al PATH del usuario. La consola que ya estaba abierta no recargó el cambio; una PowerShell nueva debe reconocerlos.
