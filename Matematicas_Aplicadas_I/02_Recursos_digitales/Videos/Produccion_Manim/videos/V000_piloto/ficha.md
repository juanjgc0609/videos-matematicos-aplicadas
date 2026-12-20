# Ficha de episodio — V000

- **Título de trabajo vigente:** Cuando la frecuencia cambia demasiado rápido.
- **Código de producción:** V000.
- **Curso / unidad operativa de catálogo:** Matemáticas Aplicadas I — Unidad 2.
- **ID curricular:** `VID-MAI-U2-01`.
- **Resultado de aprendizaje:** RA3.
- **Bloque conceptual:** derivada como tasa instantánea de cambio, estimación mediante datos muestreados y compromiso entre resolución temporal y ruido.
- **Pregunta central:** ¿cómo distinguimos el valor actual de una señal de la rapidez con que está cambiando?
- **Material y conexión:** referencias de producción originales V000; Laboratorio 2 como transferencia del signo de la pendiente hacia la optimización de V005.
- **Extensión y duración estimada:** 926 palabras habladas en 9 escenas; 6:23 de locución a 145 ppm y aproximadamente 6:54 con una reserva del 8 % para pausas. No son timestamps ni un plan de montaje.
- **Escenas del guion:** 9.
- **Casos utilizados:** perturbación eléctrica de Gran Bretaña del 9 de agosto de 2019; señal sintética de frecuencia con ruido para explicar muestreo. La antigua excursión de COVID-19 ya no forma parte del guion vigente.
- **Requisitos previos:** funciones, pendiente de una recta, cociente de cambios y lectura de gráficas.
- **Límites:** `Δf/Δt` es una aproximación didáctica a la tasa; no se presenta como algoritmo universal de los relés. Vector shift, RoCoF y LFDD son mecanismos distintos. No se afirma un intervalo óptimo de muestreo de 0.02 s.
- **Tratamiento visual escrito:** una sola curva de frecuencia mantiene el hilo; secante a tangente; cronología de caída, frenado, meseta y segundo descenso; umbrales de RoCoF y LFDD separados; ventana corta/larga con ruido sintético; transferencia final a `J(q)` del Laboratorio 2.
- **Voz de referencia registrada:** Andrés, según la biblia de voz vigente del repositorio Manim. La ficha histórica que menciona Kokoro `em_alex` se conserva como antecedente, no como selección vigente.
- **Estado:** piloto con guion de trabajo revisado v1.5; no hay máster final V000 en el material recibido. No se ha grabado voz ni producido animación para esta revisión.

## Verificación matemática y factual

- La pendiente de secante entre `t` y `t+h` es `[f(t+h)-f(t)]/h`; bajo las condiciones apropiadas, su límite cuando `h→0` es `f'(t)`.
- La frecuencia se expresa en Hz y RoCoF en Hz/s. Un umbral de tasa y un umbral de valor no son intercambiables.
- En el caso del Laboratorio 2, `J(q)=0.4q²+50/q`; `J'(2)=−10.9` y `J'(5)=2`. El signo de la pendiente permite anticipar si aumentar ligeramente q reduce o aumenta J, sin revelar el óptimo de V005.
- Para el evento de 2019, las fuentes describen ≈150 MW asociados a vector shift; 350–430 MW adicionales estimados por protecciones RoCoF; caída inicial conjunta superior a 1,130 MW; umbral RoCoF de 0.125 Hz/s; recuperación inicial a ≈49.1/49.2 Hz; pérdida posterior de 210 MW en GT1A; segunda caída y LFDD al cruzar 48.8 Hz.
- Ofgem final registra 892 MW de demanda neta desconectada localmente; el informe técnico ESO registra 931 MW reportados por DNO. Son bases de registro distintas. La reducción neta de ≈350 MW vista desde transmisión tampoco equivale a esas cifras.
- No aparece en el guion una cifra de 0.02 s. El compromiso ventana–ruido se ilustra cualitativamente con señal sintética y sin afirmar un óptimo universal.

## Estado de producción

Esta ficha describe exclusivamente el guion y sus límites. La voz, el animatic, los renders y el máster quedan fuera de esta etapa.
