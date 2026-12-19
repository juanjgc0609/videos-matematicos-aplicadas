# Verificación técnica — arquitectura digital final I–IV

**Fecha:** 17 de diciembre de 2026

## Verificado

- 4 repositorios estudiantiles y 4 paquetes docentes organizados.
- 24 simuladores HTML únicos; las copias estudiantiles/docentes son idénticas por SHA-256.
- 27 IDs únicos en `MATRIZ_GENERAL_VIDEOS_SIMULADORES_LABORATORIOS.csv`.
- 12 laboratorios: todos contienen los IDs de video y los enlaces de simulador previstos.
- 28 Colabs/Entregas: 28/28 contienen al menos una referencia a simulador y 0/28 contienen ID o placeholder de video.
- Notebooks de desarrollo: sin referencias de video.
- Carpetas `Videos/`: únicamente `README.md`, sin multimedia ni código/entorno Manim.
- 134 notebooks aceptados por `nbformat.validate`.
- 137 enlaces locales a páginas de simulador, verificados respecto a la ubicación real de cada notebook; 0 rotos.
- 24/24 simuladores abiertos en navegador; 0 errores de página/consola o solicitudes fallidas; 0 salidas visibles `NaN`, `Infinity` o `undefined` en estados probados; 0 controles sin etiqueta; 0 desbordamientos horizontales a 390 px.
- 137 cambios de controles de rango/selectores probados.
- YAML de `myst.yml` válido en los cuatro repositorios; los recursos digitales están declarados como archivos estáticos del proyecto.

## No afirmado

- No se ejecutaron exhaustivamente las 546 celdas de código de los 134 notebooks.
- No se compiló el sitio completo con MyST ni se verificó el hosting institucional.
- No se produjeron ni incorporaron videos; se integrarán cuando el repositorio real de Manim esté disponible.
- Las pruebas de los simuladores cubren estados iniciales y extremos seleccionados, no todos los valores posibles ni una demostración formal de cada modelo.
