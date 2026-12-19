# Registro de cambios — arquitectura digital ajustada I–IV

**Fecha:** 17 de diciembre de 2026

## Cambios pedagógicos y de organización

- Se definió que los videos son explicaciones de bloques conceptuales amplios dentro de las unidades, destinados a preparar los 12 laboratorios.
- Se retiraron las referencias de video de las 28 Colabs/Entregas y de los notebooks de desarrollo. Las Colabs mantienen referencias a simuladores cuando aportan exploración.
- Se estabilizó un catálogo de 27 IDs de video (I: 7; II: 7; III: 6; IV: 7). Los IDs se pueden reutilizar entre laboratorios.
- La carpeta `02_Recursos_digitales/Videos/` permanece reservada para integrar el repositorio Manim real cuando se entregue. No se incorporó Kokoro ni software audiovisual del ejemplo.

## Cambios en simuladores

- Auditoría y corrección de 24 simuladores HTML, con 7 en I, 5 en II, 5 en III y 7 en IV.
- Separación de temas combinados en Aplicadas I (derivada/optimización, raíces/interpolación, cuadratura/EDO separables).
- Nuevo simulador dedicado a optimización multivariable en Aplicadas II.
- Correcciones de escala, estabilidad, singularidad, clasificación de equilibrios, integración numérica, representación gráfica y accesibilidad básica descritas en `AUDITORIA_VISUAL_FUNCIONAL_SIMULADORES_Y_VIDEOS.md`.

## Correcciones de integración

- Se normalizaron 137 enlaces locales a simuladores en 134 notebooks de los ocho paquetes.
- Se comprobó que no queden IDs o placeholders de video fuera de los 12 laboratorios.
- Se sincronizaron los recursos digitales y laboratorios correspondientes entre repositorios estudiantiles y paquetes docentes.
- Se mantienen las ponderaciones, entregas y Jornadas existentes; esta arquitectura no agrega evaluaciones.

## Alcance de las pruebas

Los 24 simuladores se abrieron en navegador, se probaron 137 interacciones de controles, se revisó su presentación en escritorio y ancho móvil, y no se observaron errores de página/consola, salidas no finitas ni desbordamientos horizontales. Se validó la estructura nbformat de 134 notebooks, sin afirmar su ejecución integral en Colab.
