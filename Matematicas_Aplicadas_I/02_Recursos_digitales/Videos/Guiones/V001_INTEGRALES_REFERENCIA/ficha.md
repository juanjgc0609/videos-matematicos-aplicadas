# Ficha de producción — V001

- **Extensión de la narración aprobada:** 824 palabras distribuidas en nueve bloques; el máster final dura 6:01. El conteo no sustituye la duración del máster.

- **Título:** La integral: sumar lo que cambia
- **Curso:** Matemáticas Aplicadas I — Unidad 3
- **ID curricular:** `VID-MAI-U1-04` (identificador legado; se conserva hasta una migración coordinada de catálogos y enlaces)
- **Pregunta guía:** Si solo medimos una tasa cambiante, ¿cómo reconstruimos el total y cómo sabemos si la aproximación basta?
- **Estado audiovisual:** el cuerpo de ocho escenas se conserva; la escena final se actualizó para describir el Laboratorio 3 vigente. Regenerar y sincronizar el audio del cierre antes del corte de revisión.
- **Máster:** `V001_final_1080p30.mp4`, 1920×1080, 30 fps, según README de producción del repositorio Manim.
- **Voz:** Andrés; narración aprobada en `narracion_aprobada_por_escena.md` y `voz_textos_revision_original.json`.
- **Dirección visual:** animación narrativa y matemática; ecuaciones MathTex ancladas al vehículo, medidor, tanque y curvas; sin subtítulos ni presentador.

## Arco didáctico

1. Tasa constante → rectángulo → recorrido.
2. Tasa cambiante → problema de acumulación.
3. Partición en rectángulos y sumas izquierda/derecha.
4. Brecha entre aproximaciones y refinamiento.
5. Definición de integral definida como límite de sumas.
6. Potencia y energía; reglas de cuadratura y elección de resolución.
7. Caudal y volumen inicial.
8. Población con tasa no monótona.
9. Transferencia al Laboratorio 3: cuadratura de energía y simulación del enfriamiento de Newton con Euler. Colab 12 es un recurso separado.

## Modelos y resultados documentados desde el código fuente Manim

### Viaje

- `v(t)=20+5t²` km/h, `0≤t≤2` h.
- `n=4`: izquierda `48.75 km`, derecha `58.75 km`, punto medio `53.125 km`; exacto `160/3≈53.333 km`.

### Demanda eléctrica

La escena `DemandaElectrica` define explícitamente, con tiempo local `s=t−6` (horas desde las 6:00),

`P(s)=40+5s+(41/60)s(6−s)`, `0≤s≤6`, en kW.

Es una función cuadrática, con `P(0)=40 kW`, `P(6)=70 kW` y

`∫₀⁶ P(s) ds = 354.6 kWh`.

Para `n=6`, las sumas izquierda y derecha son `338.9167` y `368.9167 kWh` (redondeadas en la narración a 338.9 y 368.9). Para `n=26`, los resultados son aproximadamente `351.1021` y `358.0251 kWh`; ambos tienen error relativo menor al 1 % respecto de 354.6 kWh. Como `P` es cuadrática, Simpson simple aplicado a los tres puntos igualmente espaciados pertinentes recupera exactamente la integral de esa parábola; la frase aprobada «En esta curva suave y cuadrática, recupera el valor exacto» se refiere a este modelo `P(s)`, no a una fórmula de potencia omitida.

### Tanque

La escena `TanqueCondicionInicial` define en el código:

`q(t)=14−(6583/3885)t+(554/3885)t²−t⁴/7770`, `0≤t≤6`, en m³/h.

Se verifica `q(0)=14`, `q(6)=8.8` y

`ΔV=∫₀⁶ q(t)dt≈63.56664 m³` (≈63.6 m³).

Con seis intervalos, las sumas aproximadas del **incremento de volumen** son `L₆=66.3 m³` y `R₆=61.1 m³`. Con `V₀=50 m³`, los **niveles finales aproximados** son `116.3 m³` (izquierda) y `111.1 m³` (derecha); el nivel final del modelo exacto es aproximadamente `113.56664 m³`. No etiquetar 116.3/111.1 como incrementos.

### Población

La escena y storyboard usan el modelo sintético `r(t)=30t e^(−t/2)` entre 0 y 8 años. Su acumulación exacta es aproximadamente 109.011; los resultados de sumas izquierda/derecha se rotulan como aproximaciones del modelo. Mantener visible «modelo ilustrativo/sintético».

### Colab 12

Para `f(x)=x²+1` en `[-1,2]`, `n=6` y `Δx=0.5`: izquierda `5.375`, punto medio `5.9375`, exacto `6`, derecha `6.875`.

## Decisiones de fidelidad

- El modelo de potencia y el de caudal se han recuperado del código Manim original; no son funciones inventadas para esta ficha.
- La fórmula del audio aprobado se conserva exactamente. En la escena 6, mostrar la fórmula de `P(s)` en pantalla antes de afirmar que la curva es cuadrática.
- La frase sobre Simpson exacto es correcta para el modelo cuadrático de potencia definido arriba; el guion viejo no lo hacía visible, por eso se alinea la documentación y se conserva el borrador antiguo para historial.
- Distinguir incremento de volumen de nivel final del tanque.
- Los ejemplos de edificio, tanque y población son modelos ilustrativos; no presentarlos como mediciones reales de infraestructura.
- Se conserva el cuerpo del video. La narración de la escena final se actualizó; su audio y sincronía anteriores ya no corresponden.
