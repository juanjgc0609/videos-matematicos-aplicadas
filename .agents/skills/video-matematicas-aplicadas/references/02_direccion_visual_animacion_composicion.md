# Dirección visual, animación y composición

## Identidad editorial

Combina tres cualidades que pidió el usuario: intuición visual y transformaciones comprensibles inspiradas en 3Blue1Brown; curiosidad, investigación y revelación al estilo de Veritasium; y energía narrativa clara como Codist. Son referencias de principios, no permiso para copiar frases, música, personajes, marca, secuencias o diseño. Construye identidad propia del curso.

Sin avatar ni presentador en pantalla. Sin subtítulos/transcripción. Sí se permiten títulos breves, variables, unidades, etiquetas y fórmulas que ayuden a pensar.

## Del diálogo a la acción

Antes de animar, crea storyboard con voz y acción en paralelo. Por cada frase o cláusula registra: estado visual antes, acción que empieza, desarrollo y transformación, qué afirmación demuestra, qué queda en pantalla, cue de voz y salida/transición. Una ecuación inmóvil con narración encima no cuenta automáticamente como demostración.

Elige representaciones que expongan causalidad o relación: objeto medido y sensor, proceso material, campo/vector, señal con respuesta, simulación, gráfica coordinada, diagrama de flujo, mapa, conservación/cambio de cantidad, antes/después, etc. Cuando la idea sea dinámica, anima el cambio y conserva referencias para poder compararlo. Usa metáforas distintas entre conceptos; repite un gesto solo si su repetición construye una comparación o recapitulación.

La acción debe empezar mientras la voz presenta el objeto o la pregunta, avanzar durante la explicación y permanecer lo suficiente para interpretar. No muestres una respuesta completa antes de nombrarla. Revela un cálculo por etapas, pero conserva visibles los elementos necesarios para entender relaciones. Cada afirmación visual debe corresponder al estado narrado en ese momento.

## Plano y jerarquía espacial

Haz layout por escena considerando la composición que realmente existe. No pegues fórmulas a coordenadas genéricas.

Prioridad de ubicación:

1. Reserva banda segura para título y objetos principales.
2. Si la gráfica ocupa el centro, prueba el espacio libre bajo el título para cálculos/resultado, siempre que no invada título, curva, eje ni objeto.
3. Si esa zona no funciona, ancla la expresión junto a la magnitud con guía visual inequívoca.
4. No la dejes flotando en una esquina ni apretada contra una gráfica.

Mantén textos dentro de margen seguro; títulos no se ocultan con bloques, pestañas, etiquetas o fórmulas. Rótulos de ejes cerca de sus ejes. Resultado intermedio y cotas en posiciones que expresen su relación (p.ej. entre L y R, centrado); no detrás de una etiqueta. Si no cabe, cambia tamaño con criterio, reubica o presenta por fases.

Verifica cada plano en los estados de entrada, máxima densidad, proceso intermedio, salida y transición. Revisa también si la escena completa tiene equilibrio: una hoja estática ayuda con colisiones, pero no demuestra fluidez.

## Notación matemática en pantalla

- Renderiza matemáticas con LaTeX real (`MathTex` o equivalente), nunca texto plano que imite notación. Revisa subíndices, exponentes, signos, límites, diferenciales, paréntesis, decimales, restricciones y unidades.
- Sigue la convención oficial del curso y usa la misma notación en voz, pantalla, cálculo y laboratorio. Define símbolos antes de exigir que se interpreten.
- Ancla una expresión a su magnitud, intervalo o curva. Evita fórmulas que aparezcan antes de construir/nombrar el objeto matemático.
- Comprueba contraste y tamaño en la resolución de reproducción y al 100 %. No presentes 28 px como medición o mínimo universal. Define una escala relativa al cuadro, inspecciona en pantalla real y ajusta según lectura.
- Ejes deben tener longitud y flechas adecuadas; añade marcas, horizonte, unidades y valores cuando ayuden a leer escala. No inventes ticks.
- Líneas, colores, rellenos y objetos deben tener semántica consistente. Elimina trazos residuales o cambios de color que parezcan accidente.

## Evidencia y revisión de movimiento

Produce animatic de todas las escenas. Usa hojas de contacto para composición y capturas de inicio/mitad/final para cambio espacial. Para juzgar ritmo y sincronía, revisa el clip en movimiento con la voz final. Si el agente de revisión no puede operar la herramienta de edición, conserva un flujo alternativo basado en archivos/renders y solicita al usuario solo las acciones manuales que realmente requiera la aplicación.

Registra casos concretos V000/V001 como ejemplos en `examples/`; son aprendizajes transferibles, no escenas obligatorias para cada tema.
