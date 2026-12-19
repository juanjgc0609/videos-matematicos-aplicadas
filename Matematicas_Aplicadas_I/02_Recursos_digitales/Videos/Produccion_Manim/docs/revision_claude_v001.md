# Revisión externa de animación — V001

## Alcance de la revisión

Claude revisó una hoja de nueve fotogramas del animatic previo. La hoja permitía evaluar composición y legibilidad, no juzgar por completo el movimiento ni la sincronía temporal. Se aplican aquí sus recomendaciones visuales; el nuevo corte necesita una segunda revisión antes de producir la voz.

## Cambios realizados a partir de esa revisión

- **Integral acumulada:** el límite móvil (b) recorre la curva, llena el área desde el origen y termina en (D(2)=160/3\approx53.33\,\mathrm{km}). Se separó la fórmula de la curva y se quitaron rótulos apilados.
- **Tanque:** la fase de la gráfica mantiene un tanque visible. El caudal disminuye pero sigue positivo, así que el agua continúa subiendo; se distinguen el incremento (\Delta V) y el volumen inicial.
- **Población:** se presentan (L_6\approx101.5), (R_6\approx107.4) y el valor exacto aproximado (109.0) en una recta numérica con el intervalo temporal señalado. El cambio neto se distingue de (N_0=250) y de (N(8)\approx359\).
- **Cierre:** tres tarjetas consistentes resumen electricidad, tanque y población con unidades. El cierre muestra (Q(b)=Q(a)+\int_a^b r(t)\,dt) y (Q_0=Q(a)), y conecta el tema con el laboratorio y Colab 12.
- **Primer ejemplo:** el área se acumula mientras avanza un límite temporal; al cambiar la velocidad, se retira el rectángulo anterior para evitar sugerir que el total sigue bajo la curva nueva.
- **Ritmo del animatic:** se corrigió el factor temporal del ensamblador para que complete los movimientos al ajustar cada escena a la narración; el primer armado estaba recortando animaciones.

## Verificación de ejemplos y fuente académica

El syllabus oficial organiza Matemáticas Aplicadas I en tres unidades y sitúa operadores integrales, tasas de cambio y condiciones iniciales en la Unidad 3. El Cuaderno Colab 12 verifica el ejemplo de sumas de Riemann (x^2+1) en ([-1,2]), con (n=6): izquierda (5.375), exacta (6), derecha (6.875). Los casos del edificio, el tanque y la población y sus cifras proceden del material complementario heredado y no aparecen verificados en los cuadernos oficiales; el video los identifica como **modelos ilustrativos**, no como cifras oficiales del curso.

## Estado

El animatic visual revisión 8 está en 1280×720, 30 fps, dura 359.233 s (5:59.2) y no tiene pistas de audio ni subtítulos. La tercera revisión de Claude (sobre una hoja fija de 18 fotogramas, revisión 7) volvió a señalar que la hoja no mostraba el último estado de `b`; al inspeccionar directamente el último fotograma del render, sí se conservan `b=2` y `D(2)=160/3≈53.33 km`. Claude también recomendó conectar el área bajo el caudal con `ΔV`, distinguir `ΔE` de `E` en la aplicación eléctrica y escribir `Δx` en el laboratorio de `x²+1`. Esas correcciones quedaron en la revisión 8. La escena 7 inicia con su gráfica sin sombrear y la traza antes de añadir las comparaciones; el cuadro de 24.7 s muestra la curva en progreso y confirma que sí se está dibujando, no que el render esté ausente. Falta que el usuario revise el corte; aún no se genera audio, máster final ni publicación en GitHub.
