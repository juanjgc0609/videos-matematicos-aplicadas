# Flujo de producción de un episodio

Este flujo es independiente del tema. Conserva las compuertas; adapta programas, formatos, servicios y técnicas al equipo disponible. El orden importa porque un cambio temprano puede invalidar trabajo posterior.

## Fase 0 — Preparar el proyecto y conocer el estado

1. Lee las instrucciones del repositorio y la skill completa.
2. Inspecciona el proyecto, archivos existentes, versiones previas, herramientas, fuentes, entorno, sistema de control de versiones y estado Git. No sobrescribas trabajo del usuario.
3. Identifica archivos no versionados o cambios ajenos; no los incluyas en la entrega.
4. Crea una carpeta/ID de episodio, una ficha y una estructura para fuentes, guion, cálculo, storyboard, escenas, voz, montaje, revisión y entrega.
5. Registra qué software puede operar directamente el agente y cuál requiere acción manual real.

## Fase 1 — Alcance y verificación

1. Lee syllabus oficial, unidad, laboratorio y entregables. Resuelve discrepancias curriculares antes de desarrollar el tema.
2. Completa la ficha del episodio con problema, objetivos observables, audiencia, límites, aplicaciones, datos/supuestos, unidades, fuente y condiciones de evaluación.
3. Desarrolla el modelo matemático y comprueba sus resultados con código reproducible y revisión manual independiente.
4. Marca claramente afirmaciones demostradas, afirmaciones externas y ejemplos hipotéticos.

**Compuerta:** no pases a una narración cerrada mientras haya resultados, alcance curricular o datos decisivos dudosos.

## Fase 2 — Guion y revisión de contenido

1. Escribe el diálogo oral y la estructura de actos/escenas. No escribas desde diapositivas; toma de ellas solo contenido validado.
2. Enlaza cada número, frase matemática y aplicación con la tabla/script y la ficha.
3. Revisa oralidad, curiosidad, profundidad explicativa, ritmo, ejemplos, transiciones y pausas reales.
4. Pide a Claude revisión acotada del diálogo y el contenido **antes de producir voz**. Adjunta el guion y el contexto, pregunta por problemas concretos y solicita límites de lo que no puede comprobar.
5. Contrasta cada comentario con el syllabus, el laboratorio y el cálculo. Acepta, modifica o rechaza con razón registrada.

**Compuerta:** guion, cifras y orden conceptual aprobados internamente antes de storyboard definitivo o compra/consumo de créditos de voz.

## Fase 3 — Storyboard y animatic

1. Desglosa el diálogo por frases/unidades de sentido y diseña acciones sincronizadas. Usa `plantillas/storyboard.csv`.
2. Especifica estado inicial, cambio observable, punto de énfasis, duración de lectura, cue verbal, unidades, posición, objetos que permanecen y transición.
3. Construye primero un animatic que recorra todo el episodio. Revisa lógica, composición, variedad, claridad de movimiento y ritmo aproximado.
4. Pide a Claude revisión visual en un pase separado del diálogo. Para composición comparte fotogramas; para movimiento comparte evidencia temporal/clip. No atribuyas a una hoja de contacto verificación de fluidez.
5. Atiende solapamientos, títulos tapados, fórmulas incorrectas, lectura difícil, escenas repetitivas, promesas visuales no cumplidas y huecos narrativos.

**Compuerta:** intención visual y estructura de escenas estables antes de gastar créditos de generación final de voz, excepto una muestra de prueba aprobada.

## Fase 4 — Voz y dirección interpretativa

1. Usa la identidad de Andrés y la configuración creativa ya aprobada para la serie, con parámetros recuperados del archivo/biblia de voz del proyecto. No adivines ni sustituyas el perfil.
2. Añade marcas de actuación y énfasis en un campo separado del texto pronunciado. Conserva curiosidad, intención, ligereza y claridad académica; evita susurro, monotonía y lectura acelerada.
3. Genera por unidades de sentido y mantén correspondencia inequívoca entre archivo, escena, fragmento y texto final.
4. Escucha cada toma para pronunciación, continuidad, énfasis, velocidad y pausas. Mide palabras por minuto usando el texto hablado y duración real como diagnóstico; compáralo con la referencia aprobada de esta serie y escucha. No uses WPM para situar cues.
5. Si falta saldo, no pagues ni cambies de voz. Respeta cualquier autorización previa de captura local en el mismo contexto de proveedor/voz; si la cuenta o método cambia, confirma antes de proceder.

**Compuerta:** audio final aprobado para sincronización; cualquier cambio posterior de texto, voz, velocidad, pausa o montaje invalida las alineaciones afectadas.

## Fase 5 — Alineación voz/imagen por evidencia

1. Obtén marcas de tiempo de palabras del audio final mediante alineador/fuerza alineadora fiable o datos equivalentes del proveedor. Guarda original, idioma, versión del texto y método.
2. Mantén texto pronunciado normalizado por separado de metadatos actorales y pausas. Las anclas deben usar la forma hablada («cuarenta y ocho coma setenta y cinco»), no una fórmula escrita si el motor no la pronuncia así.
3. Para frases repetidas, indica índice de ocurrencia/contexto. Comprueba manualmente nombres propios, números, palabras de alta importancia y puntos de corte entre fragmentos.
4. Deriva los cues de palabras/alineación reales. Cuantiza el inicio a un fotograma válido, añade preroll solo si es necesario, y deja duración suficiente para dibujar y leer.
5. Construye la animación por cues semánticos: entrada, énfasis, progreso, pausa/lectura, retención y salida. Evita estirar globalmente una escena o acelerar voz para corregir desfases.
6. Si cambia voz o guion, vuelve a alinear las pistas tocadas y reconstruye las claves/manifiestos dependientes.

La sincronía técnica por palabra es necesaria, no suficiente. Reproduce y mira el conjunto para juzgar si la acción acompaña intención, energía y tiempo de procesamiento.

## Fase 6 — Montaje, mezcla y revisión interna

1. Ensambla escenas con la pista final correcta, pausas, cortinilla y música con licencia/permiso adecuado. La voz siempre se entiende primero; no tapes consonantes, nombres ni pausas útiles.
2. Comprueba niveles, clipping, canales, sample rate, transiciones, silencios, principio y cola. Documenta archivo/versión de cada pista.
3. Si DaVinci Resolve es parte del flujo autorizado, carga/actualiza el material correcto allí y preserva proyecto y timeline. Si no se puede operar esa instalación, usa el render local acordado o pide la intervención manual concreta; no digas que Resolve se actualizó sin evidencia.
4. Haz revisión propia completa con audio y video desde el primer fotograma hasta el último. Barrido: contenido, unidades, cuadros clave, transiciones, voz, sincronía, legibilidad, música, títulos, objetos residuales, render y duración. Corrige lo evidente antes de pedir evaluación.
5. Si corriges cues/escenas, vuelve a recorrer el episodio completo y verifica los segmentos afectados con margen antes/después.

## Fase 7 — Revisión de usuario, aprobación y entrega

1. Entrega un **corte de revisión** local claramente nombrado y explica qué se verificó. El usuario revisa la versión concreta y da retroalimentación.
2. Incorpora las correcciones y repite revisión completa. No delegues en el usuario errores que el control interno puede detectar.
3. **Antes de la aprobación del corte no generes máster ni hagas commit/push/publicación.** Se permite un render local de revisión para que el usuario pueda inspeccionarlo. La aprobación se refiere a esa versión y a la salida final acordada.
4. Tras aprobación, abre/actualiza el montaje final en DaVinci Resolve cuando ese paso se haya acordado, exporta el máster con preset explícito y conserva el proyecto reproducible.
5. Verifica el archivo real: existencia, tamaño, resolución, frame rate, códecs, canales/frecuencia, duración, decodificación completa y reproducción visual/sonora representativa; vuelve a revisar el corte entero si hubo cambios.
6. Prepara Git: compara la versión aprobada, revisa diff/status, excluye credenciales, cachés, proxies y temporales; añade solo fuentes/artefactos solicitados. Push solo con autorización explícita ya otorgada. Confirma hash local/remoto y estado de publicación; no cambies la visibilidad.
7. Informa rutas, versión, parámetros, controles hechos, commit y push solo si cada acción ocurrió. No llames final a un animatic, preview ni archivo no reproducido.

## Dependencias e invalidación

Syllabus/ficha → cálculo/modelo → guion → storyboard → voz → alineación → cues/animación → montaje → render → revisión/aprobación → máster/Git.

Si una etapa cambia, identifica todo lo que depende de ella y vuelve a validarlo. Por ejemplo, cambios de datos invalidan voz/etiquetas/cálculo visual; cambio de guion invalida voz y alineación; cambio de una acción puede invalidar solo cues/render afectados; cambios de render no alteran el repositorio hasta revalidar el corte aprobado.
