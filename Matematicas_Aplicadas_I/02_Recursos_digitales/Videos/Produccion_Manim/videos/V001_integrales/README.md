# V001 — Integral definida y aplicaciones

## Estado

El corte hablado de revisión fue aprobado tras corregir la sincronía y el ritmo. El máster final usa la voz Andrés de Fish Audio Drama 3 Creative, con el tempo aprobado de 0.97, en nueve escenas. Se conservaron los archivos fuente, la narración y las decisiones de sincronía junto al MP4 final 1080p30.

## Archivos

- `guion.md`: narración, puesta visual y datos a verificar.
- `storyboard.yaml`: escenas, tiempos aproximados, fórmulas y convenciones visuales.
- `voz_textos_revision.json`: narración vigente por escena. Mantenerlo sincronizado con las secciones Narración de `guion.md`.
- `ficha.md`: alcance, arco didáctico, datos verificados y pendientes.
- `escenas/riemann.py`: implementación anterior conservada como referencia.
- `escenas/v001_revision.py`: nueve escenas nuevas con curvas, rectángulos, aplicaciones y fórmulas MathTex.
- `voz_textos.json`: copia de trabajo que genera `preparar_voz_v001.py` a partir de la narración vigente.
- `media/audio/V001_Andres/`: voz del primer corte rechazado; conservar intacta y no reutilizar.
- `media/audio/V001_Andres_revision_ritmo/`: WAV por escena, MP3 fuente y `timing.json` de la voz aprobada.
- `media/videos/v001_revision/V001_revision_hablada_720p30.mp4`: corte hablado de revisión anterior al añadido de la explicación oral del punto medio; 5:50.8, 1280×720, 30 fps, H.264/AAC, sin subtítulos.
- `media/masters/V001_final_1080p30.mp4`: máster final, 6:01.2, 1920×1080, 30 fps, H.264/AAC, sin subtítulos.
- `media/masters/V001_reporte_master.json`: inspección técnica del máster y duraciones por escena.
- `media/masters/V001_fuentes_y_audio.zip`: paquete con las fuentes MP3 de Andrés y los datos para reconstruir las pistas WAV.

## Criterios del corte de revisión

- Aproximadamente seis minutos; una extensión breve es aceptable si mantiene la explicación clara y da tiempo para leer las animaciones. Revisar que la voz conserve la interpretación acordada y que cada movimiento coincida con lo que se nombra.
- El corte de revisión fue 720p; el máster publicado es 1080p30.
- Sin subtítulos ni presentador. Fórmulas en LaTeX real y asociadas a su objeto.
- Animaciones dinámicas con cambios de composición, procesos y metáforas; nada debe tapar curvas, textos o instrumentos.
- Sincronizar cada aparición con la palabra correspondiente.
- El syllabus oficial es la fuente de alcance: V001 corresponde a la Unidad 3, «Operadores integrales, tasas de cambio y condiciones iniciales».
- Antes de explicar rectángulos, presentar ejemplos de tasas y cantidades acumuladas como motivación; las cinco aplicaciones heredadas son una selección narrativa, no una lista oficial del syllabus.
- Después de definir la integral, retomar ejemplos de energía, tanque, movimiento, infusión y población solo como aplicaciones representativas y tras cotejar los valores con el Cuaderno Colab oficial o con el profesor. En las curvas esquemáticas, distinguir los datos comprobados de la forma visual ilustrativa.
- La cortinilla de dos segundos separa el gancho inicial de la presentación del curso.
- Claude revisó tres hojas de fotogramas. Sus observaciones sobre el tanque, la energía acumulada, el límite superior `b`, las unidades y la pregunta del laboratorio se incorporaron. El cierre de la escena 5 conserva `b=2` y el resultado `D(2)=160/3≈53.33 km`; la escena del tanque vincula el área bajo `q(t)` con `ΔV≈63.6 m³`.
- El laboratorio usa `x²+1` con paso `Δx=(b−a)/n`; la demanda muestra `ΔE=∫P(t)dt`, separada de la energía acumulada `E`.
- El preparador copia las 21 tomas identificadas en `voz_mp3_map_revision_ritmo.json`, incorpora pausas por fragmento y registra duraciones y preroll en `timing.json`.
- La narración aprobada suma aproximadamente 341.9 s hablados (144.6 palabras por minuto). Nombra y explica las tres reglas del laboratorio: izquierda, derecha y punto medio. La frase adicional se generó con Andrés, Fish Audio Drama 3 Creative, énfasis marcado y velocidad 1x; el audio se postprocesa al tempo aprobado de 0.97.
- Tras la revisión del usuario, se retimaron las acciones a partir de los tiempos de palabra. Las pistas de imagen y voz por escena difieren menos de 0.13 s.
- Se inspeccionaron los fotogramas del máster completo, con atención a la cota entre `L_4` y `R_4`, la separación de `N_0=250`, la aproximación de dos y cuatro trapecios, la regla del punto medio y su suma `M_4≈53.125 km`, la parábola de Simpson sobre los rectángulos y el caso del pico estrecho con 12 intervalos.
- El máster final se verificó: H.264/AAC, 1920×1080, 30 fps, 6:01.2, sin pista de subtítulos; la extensión de un segundo mantiene las pausas de explicación. El ensamblador usa el `timing.json` de esta versión de voz.
