# Caso histórico V001 — integración, acumulación y aproximación

Este documento conserva decisiones del video de integrales y de sus muchas revisiones. La skill generaliza el proceso; las reglas de sumas, trapecio y Simpson aplican solo si el tema/laboratorio lo requiere.

## Secuencia conceptual que funcionó para esta explicación

1. Velocidad constante como rectángulo.
2. Tasa curva/variable y pregunta de cuánto se acumula.
3. Particiones y rectángulos como aproximaciones locales.
4. Comparación y refinamiento de sumas.
5. Límite y definición/símbolo de integral solo después de construir intuición.
6. Aplicación a potencia/energía, caudal/volumen, población y movimiento.
7. Transferencia al laboratorio.

No adelantar el símbolo integral antes de introducirlo. Esta secuencia es una lección para explicación de acumulación, no una plantilla para EDO u otros temas.

## Contenido y visualización de métodos (condicional al currículo)

- Si el laboratorio exige izquierda, derecha y punto medio, enseñar las tres y ubicar muestras correctamente. Punto medio evalúa en centro de cada subintervalo.
- Si se enseña brecha izquierda/derecha, situar la brecha visualmente entre ambas cotas y explicar sus unidades. Para la secuencia con 4 tramos, el diferencial del ejemplo debía verse centrado, no detrás de la etiqueta R.
- Para el ejemplo de trapecios, iniciar con 2 o 4 visibles antes de aumentar cantidad; seis ya se parecían demasiado a una zona sombreada continua.
- Mostrar cómo se construyen trapecios desde las lecturas; luego más particiones y convergencia. Una imagen final sombreada sin construcción no demuestra el método.
- Para Simpson, primero mostrar rectángulos; sobreponer y remarcar la parábola ajustada cuando aparece; explicar qué área representa. En un caso cuadrático el resultado del modelo era exacto; no generalizar exactitud a toda función.
- Contrastar curva suave con pico estrecho solo para explicar dependencia de forma/muestreo. Distinguir función real de parábola aproximante, poner lecturas exactamente sobre la función y no afirmar que Simpson falla universalmente. Si se afirma que mayor densidad sigue mejor el pico, mostrarla (p.ej. 6→12) o decir solo “las nuevas muestras pueden seguirlo mejor”.
- Si se muestran sumas L/exacto/R, agrupar en columna o recta numérica, con todos los rótulos visibles dentro del margen. Especificar horizonte temporal, espaciamiento y unidades.
- Animación de condición inicial: cantidad añadida y estado inicial son objetos diferentes. Mantener `N₀=250`, `V₀`, `ΔV` y el total separados; en una revisión el 250 quedó tapado.

## Incidencias de sincronía anotadas por el usuario

- El usuario encontró un patrón de desfasamiento en los primeros minutos: el audio nombraba un rectángulo antes de formarse; la función `20+5t²` llegaba después de la narración; dos rectángulos completos aparecían antes de describir sus alturas; pregunta fugaz que no podía leerse; cuatro tramos aparecían tarde; resultados aparecían antes/después de su mención; cues para “izquierda/derecha” estaban en escena incorrecta; una fórmula de `Δt` se veía demasiado rápido.
- Una etiqueta azul tapaba “cómo aproximamos el recorrido”. La zona superior bajo el título resultó preferible para cálculos cuando era segura y libre.
- Corrección que funcionó: anclar la acción al alineamiento real palabra/frase del audio final, no escalar una escena completa a WPM. Los scripts instrumentaban `start_voice`, `wait_for_phrase`, `play_cue`, `wait_until` y `finish_voice`, con duración real, offsets, pausas y retención final.
- Tras alinear por palabras y hacer barrido completo, el usuario confirmó que el resto estaba bien sincronizado; indicó mover una cota al medio entre L/R y despejar `N₀=250` en 5:06.
- Se registró diferencia menor de 0.13 s para cues medidos en esa versión. Es evidencia de un corte, no garantía para nuevos episodios.

## Artefactos históricos

La implementación concreta estuvo en `videos/V001_sumas_riemann/escenas/v001_revision.py`, `tools/preparar_voz_v001.py`, `tools/ensamblar_revision_hablada_v001.py`, junto a manifiestos, word timestamps, timing por fragmentos y pausa. Inspecciona que esos paths existan antes de usarlos como referencia técnica; cambia texto, marcas, rutas y cues para cada episodio.

## Observación de voz

Juan aprobó la voz Andrés, Fish Audio Drama 3 Creative y ajuste A3, después de comparar opciones. Más adelante señaló que la voz estaba bien y que el problema restante era el movimiento frente al audio. No cambiar perfil por propia iniciativa; revisa `voice_bible.md` y el archivo de configuración/toma realmente aprobada.
