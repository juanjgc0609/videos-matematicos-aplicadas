# Ficha de producción — V001

- **Título:** La integral: sumar lo que cambia
- **Curso:** Unidad 3 — Matemáticas Aplicadas I
- **Pregunta guía:** Si solo medimos una tasa cambiante, ¿cómo reconstruimos el total y cómo sabemos si la aproximación basta?
- **Duración:** 5:59 en animatic; medir el audio real de Andrés antes de sincronizar.
- **Formato de revisión:** 720p, 30 fps, sin subtítulos y sin presentador.
- **Animatic visual:** `media/videos/v001_revision/V001_animatic_visual_sin_voz_revision8_720p30.mp4`, 5:59, sin narración ni subtítulos; duraciones estimadas a 122 palabras por minuto.
- **Máster futuro:** 1920×1080, 30 fps; solo después de recibir retroalimentación del corte de revisión.
- **Voz:** Andrés; curiosa, interpretativa y enérgica, sin correr ni susurrar.
- **Dirección visual:** metáforas animadas y procesos reales; ecuaciones MathTex junto al fenómeno; evitar elementos superpuestos.

## Ajuste solicitado

El siguiente corte debe partir del guion y storyboard actuales. Revalidar las nueve escenas, las marcas temporales, los cues de audio y la lectura de fórmulas; no reutilizar la etiqueta “máster final” para la exportación histórica.

## Arco didáctico

1. Tasa constante → rectángulo → total de distancia.
2. Antes de los rectángulos, un montaje presenta ejemplos narrativos de tasas y cantidades acumuladas. Energía, volumen, desplazamiento, dosis y población son una selección de referencia, no un listado prescrito por el syllabus oficial.
3. Velocidad variable → intervalos → rectángulos y sumas izquierda/derecha.
4. Refinamiento visual → brecha que se cierra → integral definida.
5. Después de definir la integral, se desarrollan los casos de demanda eléctrica (elección de n), tanque (caudal decreciente y condición inicial), y población (tasa no monótona y cambio neto).
6. El cierre conecta las ideas de acumulación con el Laboratorio 3: cuadratura de energía y enfriamiento de Newton con Euler. Colab 12 queda como recurso independiente.

## Verificación de los datos

- Ejemplo núcleo: `v(t)=20+5t² km/h`, `0≤t≤2 h`, con t en horas.
- n=4: izquierda `48.75 km`, derecha `58.75 km`, valor exacto `160/3≈53.333 km`.
- La brecha de estas dos sumas es `Δt·[v(2)−v(0)]`; para n=4,8,16,32 vale 10, 5, 2.5 y 1.25 km.
- Demanda: el material complementario heredado da, con n=6, 338.9 y 368.9 kWh; exacto 354.6; y n=26 para error menor a 1 %. Cifras pendientes de cotejo con el Cuaderno Colab oficial; si se conservan, presentar la curva como esquema, no como función fuente.
- Tanque: el material complementario da entrada 63.6 m³, V₀=50 → final 113.6 m³; con V₀=20/80, finales 83.6/143.6. Para n=6, izquierda 116.3 y derecha 111.1 m³. Caudal sintético sin `q(t)` especificada; valores pendientes de cotejo oficial.
- Población: cambio neto exacto 109; n=6, izquierda 101.5 y derecha 107.4; ambas quedan por debajo. Con N₀=250, N(8)≈359.
- Infusión: `r(t)=15+5√t mg/h`, de 0 a 9 h; acumulación 225 mg, o 265 mg con 40 mg iniciales.
- Vehículo del material complementario: `v(t)=0.5t(12−t) m/s`, de 0 a 8 s; acumulación exacta 106.7 m. Ejemplo opcional; el ejemplo núcleo del video usa otro viaje.
- Colab 12: `x²+1` en `[-1,2]`, n=6, Δx=0.5; izquierda 5.375, exacta 6, derecha 6.875.

## Flujo de revisión

El syllabus oficial asigna integración a la Unidad 3. El Cuaderno Colab 12 oficial verifica las sumas de Riemann para `x²+1`; no verifica los datos de demanda, tanque, población, infusión ni vehículo heredados. Por eso los casos de este video se presentan como modelos ilustrativos, no como datos o ejercicios oficiales. La tercera revisión de Claude recomendó conectar visualmente el área de caudal con el incremento del volumen, distinguir `ΔE` de la energía acumulada `E` y usar `Δx` en el laboratorio; esos cambios están en el animatic visual 8. Se comprobó el fotograma final de la escena 5: conserva `b=2` y `D(2)=160/3≈53.33 km`. La escena 7 inicia con el gráfico vacío y lo traza durante la animación; no es un fallo de render. Se conserva el cuerpo del episodio y solo se actualiza el cierre para describir el Laboratorio 3 vigente. Hay que generar y sincronizar la nueva voz de esa escena antes del corte de revisión; el máster histórico no representa esta corrección.
