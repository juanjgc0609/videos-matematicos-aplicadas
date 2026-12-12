# Voz, actuación y sincronía

Este documento fija principios de serie y un método reproducible. El perfil aprobado de Andrés se conserva en una biblia/configuración de voz del proyecto; la herramienta y los parámetros pueden cambiar si el usuario los aprueba.

## Biblia de voz de la serie

- Identidad: voz de Andrés ya aprobada por el usuario. Mantener la misma identidad vocal en todos los episodios; no reemplazarla por una voz genérica de locutor.
- Perfil histórico: Fish Audio, voz Andrés, Drama 3 Creative y A3 fueron seleccionados por el usuario tras escuchar muestras. Reutiliza la configuración efectiva documentada por proyecto. Si cuenta, créditos, disponibilidad o controles cambian, pregunta antes de cambiar proveedor, pagar o sustituir voz.
- Interpretación: curiosa, interesada, ligera y enérgica en el contexto académico; no susurrada, aburrida, robótica ni “voz para dormir”. La emoción debe apoyar la comprensión.
- Ritmo: el usuario rechazó un montaje cercano a 194 palabras/minuto y aprobó una lectura mucho más procesable, alrededor de 150–155 ppm para el caso que evaluó. Trata ese dato como referencia inicial de la serie, no una constante. Comprueba cada voz escuchándola y midiendo duración real; permite variación para preguntas, cifras, énfasis y términos nuevos.
- Tempo/estabilidad: guarda cualquier velocidad, prompt, preset, versión de modelo, semillas, etiquetas y ajustes de una toma aprobada en `config/voz_serie.md` o la configuración real del repo. No fijes un factor (p.ej. 0.97) como norma universal.

## Texto interpretativo y segmentación

Mantén dos representaciones:

1. **Texto pronunciado limpio:** lo que realmente debe decirse, con números y nombres escritos de la forma que el proveedor vocaliza correctamente.
2. **Dirección actoral/metadatos:** emoción, intención, intensidad, pausa y marcas técnicas. Nunca deben leerse literalmente ni pasar al alineador de palabras.

Marca énfasis sobre palabras semánticamente relevantes, curiosidad en preguntas, sorpresa contenida donde la demostración lo justifique y pausas de comprensión. Evita etiquetar cada frase con la misma emoción o poner marcas que cambien timbre sin motivo. Escucha una muestra antes de generar todo el episodio. Segmenta por unidades de sentido que preserven prosodia; las uniones entre clips no deben cortar palabras, respiración o intención.

## Producción y control de voz

1. Congela el diálogo corregido y registra hash/versión antes de generar la toma final.
2. Guarda texto exacto y parámetros junto a cada archivo de audio, con nombres estables por episodio/escena/fragmento.
3. Inspecciona duración, picos, silencio, ruido, clipping, canales, sample rate, pronunciación de números/unidades, respiraciones, energía y consistencia entre fragmentos.
4. Mide palabras/minuto desde el texto realmente pronunciado y la duración real de la pista. Sirve para encontrar aceleración inesperada; no reemplaza la escucha ni ubica cues.
5. Si el proveedor cambia el resultado al regenerar, compara la toma nueva con la referencia aprobada antes de reemplazar.
6. Sin créditos o acceso habilitado, no pagues ni sustituyas la voz. Si ya existe autorización del usuario para capturar la reproducción local del proveedor de voz aprobado, úsala dentro de ese mismo contexto; no vuelvas a pedirla. Si cambia proveedor, cuenta o método, confirma antes de hacerlo. No grabes una interfaz sin autorización aplicable.

## Alineación con acciones

- Obtén word timestamps del audio final con idioma y texto limpio correctos. Conserva JSON original y versión procesada.
- Para cada acción, define una frase ancla pronunciada, contexto/índice cuando se repita, offset de preroll, duración mínima de dibujo, intervalo de lectura y retención.
- Haz cue de números según la sílaba/forma hablada; evita que una cifra aparezca antes de que el narrador la mencione. Ancla inicio/énfasis al término pertinente y el fin al punto en que concluye la idea, no a una palabra homónima anterior.
- Divide texto muy largo en ventanas sin perder contexto. Revisa manualmente nombres, cifras, frases repetidas, límites de fragmento y pausas.
- Cuantiza tiempos de animación al frame rate. No conviertas timestamps por palabra en una secuencia de gestos nerviosos: agrupa por intención y permite que cada visual se lea.
- No uses WPM, duración total estimada, animatic mudo ni estiramiento global para fijar la animación. Ajusta acciones locales a las marcas reales.
- Si texto, voz, tempo, orden de clips o pausas cambian, rehace alineaciones y manifiestos dependientes y vuelve a escuchar el montaje.

## Revisión perceptual

Reproduce desde el inicio al final con imagen y audio. Comprueba que la acción empiece cuando se introduce la idea, se desarrolle mientras la voz la explica, destaque el término correcto y permanezca el tiempo suficiente. Verifica las pausas, preguntas, cifras, énfasis, transiciones, cortinilla, música y final de pista. Una alineación matemática puede ser exacta y aun así sonar visualmente apurada; la revisión perceptual sigue siendo obligatoria.

La implementación histórica de V001 y sus límites se registra en `examples/V001_integrales.md`. Los nombres de scripts y tiempos de ese episodio son evidencia de una técnica, no contratos para otros videos.
