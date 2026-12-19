# Informe de correcciones aplicadas — Matemáticas Aplicadas III

## Alcance

Se trabajó sobre el repositorio nuevo del rediseño v4. Se conservaron los originales y se corrigieron los archivos activos. La entrega contiene 11 cuadernos troncales, un suplemento opcional de cálculo vectorial, siete Entregas, tres Jornadas en un paquete docente restringido y un proyecto integrador.

## Correcciones de contenido y matemática

1. **Cuaderno 1 — Sistemas y matrices:** convención correcta de la LU de SciPy (`A=PLU`), permutación y lectura de residuo relativo versus error hacia delante en Hilbert.
2. **Cuaderno 2 — Subespacios:** definición no vacía de subespacio; bases y cuatro subespacios; comprobaciones de rango–nulidad y ortogonalidad complementaria; rango exacto frente al numérico.
3. **Cuaderno 3 — Ortogonalidad:** control de tolerancia para Gram–Schmidt, reortogonalización en Gram–Schmidt modificado y QR de Householder; visualizaciones locales que no dependen de un applet remoto.
4. **Cuaderno 4 — Mínimos cuadrados:** validación de dimensiones y rango; resolución triangular con rutina apropiada y contraste con `lstsq`; datos reproducibles.
5. **Cuaderno 5 — Ajuste y validación:** distinción entre MSE y MMSE; ejemplo explícito de prevención de fuga de información al ajustar escalado y transformación solo con entrenamiento.
6. **Cuaderno 6 — Valores propios:** revisión de explicaciones y ejemplos del análisis espectral.
7. **Cuaderno 7 — Diagonalización y SVD:** expansión de la forma cuadrática 3D; clasificación de Hessiana con hipótesis; extremos caracterizados por espacios propios (incluida multiplicidad); uso de `eigh` para matrices simétricas; distinción entre SVD completa, económica y truncada; reducción de resolución de la imagen antes de calcular SVD; reconstrucción sin matriz diagonal densa.
8. **Cuaderno 8 — Métodos espectrales:** iteración de potencias inversas desplazadas resuelta mediante sistemas, sin formar explícitamente inversas; parada verificada con residuo.
9. **Cuaderno 9 — Problemas inversos:** comprobación de estado y residuo en gradiente conjugado; hipótesis de matriz simétrica definida positiva.
10. **Cuaderno 10 — Mínimos cuadrados no lineales:** control de singularidad de Jacobiana, escalamiento y selección coherente entre `lm` y `trf`.
11. **Cuaderno 11 — PCA:** separación entrenamiento/validación/prueba antes de escalar o ajustar PCA; interpretación de Mahalanobis y sus supuestos.
12. **Material complementario:** el antiguo cuaderno de cálculo vectorial se conserva como ampliación opcional, no se elimina ni sustituye el eje U3 del rediseño v4.

## Entregas, Jornadas y proyecto

- Nueve Entregas fuente se consolidaron en siete actividades, preservando consignas y celdas. Las fuentes se archivaron bajo `_archivo/Entregas_originales_9/`.
- Las tres Jornadas se retiraron del repositorio estudiantil y de la navegación MyST. Se creó un paquete docente restringido.
- Jornada 1: se precisan relaciones de ortogonalidad entre cuatro subespacios y dimensiones.
- Jornada 2: se distingue rango algebraico exacto y rango numérico con tolerancia.
- Jornada 3: se corrigió el ejemplo Tikhonov para la convención `||Ax-b||^2 + lambda^2 ||x||^2`. El vector numérico correcto es aproximadamente `(0.9901, 0.9901)^T`.
- El Proyecto Integrador incluye hitos, protocolo de datos y rúbrica interna que suma 100 % del componente institucional de proyecto; el peso oficial del proyecto no se altera.

## Validación

- 20 notebooks estudiantiles pasan `nbformat.validate` y no tienen IDs duplicados.
- 11 cuadernos troncales, un suplemento y siete Entregas pasan ejecución individual en kernel limpio; total 73 celdas de código sin excepciones.
- El proyecto integrador pasa revisión documental (no contiene celdas de código).
- Las tres Jornadas del paquete docente pasan validación estructural.
- `myst.yml` tiene 22 rutas únicas y existentes; no hace referencia a Jornadas.
- No se afirma compilación MyST ni prueba visual de Google Colab; quedan pendientes por disponibilidad del entorno institucional.
