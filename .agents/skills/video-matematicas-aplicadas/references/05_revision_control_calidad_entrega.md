# Revisión, colaboración, control de calidad y entrega

## Claude como colaborador

Cuando el usuario pide trabajar con Claude y la sesión está autorizada, haz revisiones deliberadas en puntos del flujo, no una petición genérica de “mejorarlo”. Claude aporta una crítica independiente; no aprueba el trabajo ni verifica por sí solo el cálculo.

### Selección de evidencia y prompt

- **Diálogo/contenido:** texto vigente, ficha, objetivos y tabla de cálculo. Pregunta por orden conceptual, oralidad, datos, supuestos, afirmaciones y lo que no puede verificar.
- **Storyboard/visual:** guion técnico, capturas numeradas, animatic/video si está disponible, intención por escena y restricciones. Pregunta por alineación narrativa, legibilidad, solapamiento, escala, estados intermedios y correspondencia voz-acción.
- **Código/números:** script/notebook reproducible, entradas, resultados esperados y error que se investiga. Pide revisar lógica; verifica tú con fuente/cálculo independiente.
- **Montaje:** clip completo o tiempos focales más evidencia de que se recorrió el resto. Una captura no permite certificar movimiento, sincronía ni mezcla.

Especifica versión, contexto, pregunta, tarea y alcance. Pide hallazgos priorizados con escena/timecode, riesgo didáctico, arreglo concreto y límites. No le pidas que reescriba todo si solo necesitas una revisión focal. No compartas claves, tokens ni material privado innecesario.

Para cada sugerencia, registra: hallazgo; evidencia; decisión (aceptada/modificada/rechazada); razón; archivos afectados; nueva verificación. Comprueba si Claude vio el archivo actualizado y el material adecuado; una hoja visual no puede validar el guion, un guion no valida el render, y un clip corto no valida lo que queda fuera de él.

## Control de calidad propio

### Currículo y contenido

- Alcance cotejado con syllabus y laboratorio oficial.
- Modelo, derivación/argumento, cálculos, cifras, signos, unidades, condiciones, restricciones y resultados reproducidos desde el código fuente.
- Distinción entre datos, supuestos, aproximaciones y conclusiones, incluyendo límites del método.
- Notación coherente entre texto hablado, animación y actividad; términos explicados antes de usarse.
- Guion fluido, comprensible y con tiempo real para preguntas y pausas.

### Visual y movimiento

- Recorre toda escena buscando título tapado, fórmula o texto superpuesto, glifo residual, eje corto, escala confusa, objeto cortado, etiqueta desplazada, línea accidental y cambio de color sin significado.
- Comprueba puntos/ticks/barras en sus coordenadas, condiciones iniciales, leyendas, consistencia de unidades y el estado narrado.
- Revisa entrada, mitad, máximo de densidad, salida y transiciones; prueba resolución real, margen seguro, contraste y tamaño legible.
- Asegúrate de que cada aplicación tenga una acción visual que explique el fenómeno; que el movimiento sea variado y no decorativo/repetitivo.
- Una hoja de contactos inspecciona composición, no movimiento. El clip completo verifica ritmo y continuidad.

### Voz y sincronía

- Reproduce el corte completo con la voz final. Escucha pronunciación, energía, pausas, inteligibilidad, clipping, saltos de edición, mezcla, música y cierre.
- Comprueba cues palabra/frase a palabra/frase contra alineación real. Cada cifra, término y transición debe ocurrir cuando se narra.
- Si corriges una escena o grupo de cues, vuelve a inspeccionar el episodio completo y el segmento con margen antes/después.
- No presentes al usuario defectos evidentes para que los encuentre. Pide su revisión para criterio creativo final y aprobación de la versión concreta.

## Compuertas de aprobación

1. Revisión de contenido/cálculos antes de storyboard cerrado.
2. Revisión del diálogo con Claude y verificación propia antes de voz final.
3. Revisión del animatic con Claude y correcciones antes de la voz completa.
4. Voz final aprobada antes de alinear; cambios posteriores implican realinear lo afectado.
5. Revisión interna completa de audio y video antes de enviar corte.
6. Entrega al usuario de corte de revisión local (`*_REV`) con estado y límites claros. Se permite ese render para revisión.
7. Recibe feedback del usuario; realiza cambios y re-verifica el corte entero.
8. Solo tras aprobación explícita de ese corte produce el máster final. No hagas commit, push o publicación antes de esa aprobación.

La aprobación de Claude no sustituye la del usuario. No preguntes otra vez por una autorización ya dada para acciones posteriores, pero sí respeta la compuerta de que el corte concreto debe aprobarse antes del máster/Git.

## DaVinci Resolve y render final

Cuando el flujo acordado incluya Resolve:

1. Abre el proyecto y confirma timeline, medios, sincronía, In/Out y pistas correctas.
2. Importa/actualiza la secuencia ya revisada y sitúala en la línea de tiempo. No confundas preview de Manim con montaje/exportación de Resolve.
3. Preset de esta serie, salvo instrucción vigente distinta: MP4 H.264, 1920×1080, 30 fps, AAC estéreo 48 kHz, sin subtítulos.
4. Revisa rango completo, calidad y ruta/nombre de salida antes de renderizar. Conserva el proyecto y la versión de revisión.
5. Espera a que la cola termine y confirma el archivo creado.
6. Verifica propiedades reales con herramienta multimedia disponible: existencia, decodificación, duración, resolución, fps, streams, canales, sample rate y audio/video reproducibles. Revisa puntos clave y escucha; si cambió algo, reproduce entero.

Si no hay control directo de Resolve, no alegues que se realizó el paso. Prepara la secuencia y da pasos concretos para la acción manual requerida o usa solo la alternativa local que el usuario haya autorizado.

## Git y preservación

- No cambies la visibilidad del repositorio. Usa el estado real de la cuenta y no infieras que es privado o público.
- Mantén fuentes reproducibles, guion, ficha, storyboard, metadatos útiles, licencias y entregables acordados. No añadas credenciales, caches, envs, proxies, temporales, capturas de trabajo ni renders gigantes por costumbre.
- MP4 puede estar excluido: confirma el destino esperado antes de forzar la inclusión.
- Antes de stage/commit, revisa `git status`, diff y lista exacta de rutas; no incluyas modificaciones ajenas.
- Un máster requiere la aprobación del corte concreto. Commit, push y publicación requieren autorización explícita aplicable a la acción; si ya fue otorgada y sigue vigente, no vuelvas a pedirla. Añade solo lo solicitado.
- Confirma que el repo remoto está actualizado con el commit local y proporciona hash, rutas reales y estado del push.

## Matriz breve de salida

| Capa | Evidencia mínima | No basta |
|---|---|---|
| Currículo | syllabus + laboratorio + ficha | presentación heredada sola |
| Matemática | script/tablas + revisión manual | respuesta de un LLM |
| Visual | animatic/clip + estados por escena | una imagen fija |
| Voz | pista final escuchada + texto/configuración | guion o nombre de voz |
| Sincronía | word timing + reproducción completa | ppm o duración estimada |
| Render | propiedades reales + reproducción | barra de progreso/preview |
| Git | diff revisado + hash remoto | “se subió” sin confirmación |
