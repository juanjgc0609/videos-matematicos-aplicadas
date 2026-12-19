# Auditoría de arquitectura didáctica digital — Matemáticas Aplicadas I–IV

**Fecha de revisión:** 17 de diciembre de 2026.  
**Alcance:** estructura de carpetas, resultados de aprendizaje, catálogo audiovisual, simuladores, laboratorios, Colabs/Entregas, enlaces y comportamiento de los simuladores en navegador.

## Inventario final

| Curso | Resultados de aprendizaje | Videos conceptuales previstos | Simuladores | Laboratorios |
|---|---:|---:|---:|---:|
| Matemáticas Aplicadas I | 5 | 7 | 7 | 3 |
| Matemáticas Aplicadas II | 5 | 7 | 5 | 3 |
| Matemáticas Aplicadas III | 5 | 6 | 5 | 3 |
| Matemáticas Aplicadas IV | 6 | 7 | 7 | 3 |
| **Total** | **21** | **27** | **24** | **12** |

Los 27 videos son identificadores de piezas conceptuales por bloque y unidad, no 27 videos por curso ni videos para cada Colab. Se referencian únicamente desde los 12 laboratorios. Una pieza puede apoyar más de una actividad.

## Arquitectura audiovisual

- Cada curso tiene `02_Recursos_digitales/Videos/README.md` con el catálogo por unidad, identificador, alcance y estado.
- Las carpetas de videos no contienen multimedia, escenas Manim, scripts ni entornos virtuales. Se mantienen reservadas hasta recibir el repositorio de producción del usuario.
- Los 12 notebooks de laboratorio incluyen la preparación audiovisual por IDs y los simuladores asociados.
- Las 28 actividades calificables (siete por curso; en IV dentro de `Evaluaciones/`) no contienen IDs ni placeholders de video; **las 28 sí tienen al menos un enlace a simulador** cuando se usa la exploración correspondiente.
- Los cuadernos de desarrollo tampoco reciben referencias de video por defecto.

## Simuladores: auditoría visual y funcional

Se revisaron 24 simuladores únicos en navegador, en tamaño de escritorio y en vista móvil de 390 px. Se probaron controles deslizantes en valores mínimos y máximos, y selectores en una opción alternativa.

| Prueba automatizada | Resultado |
|---|---:|
| Simuladores revisados | 24/24 |
| Errores JavaScript de página | 0 |
| Errores de consola | 0 |
| Fallos de solicitudes de recursos | 0 |
| Salidas visibles `NaN`, `Infinity` o `undefined` | 0 |
| Controles interactivos sin etiqueta asociada | 0 |
| Dependencias externas/CDN | 0 |
| Desbordamiento horizontal a 390 px | 0 |
| Controles de rango/selectores probados | 137 |

Además de la prueba de navegador, se revisó visualmente una hoja de contacto de los 24 simuladores para comprobar jerarquía, legibilidad, panel de controles, área gráfica y tarjetas de resultados.

### Correcciones matemáticas/visuales incorporadas

- Separación de simuladores antes combinados en Aplicadas I: derivada y optimización unidimensional; raíces e interpolación; cuadratura y EDO separables. Esto evita que un mismo recurso confunda temas distintos.
- Incorporación de un simulador específico de optimización multivariable en Aplicadas II, distinto del explorador de superficies/gradiente.
- Curvas de nivel y flechas del gradiente ajustadas para evitar segmentos visuales falsos.
- Tratamiento de matrices singulares en SVD sin mostrar valores infinitos y con representación de direcciones singulares.
- Distinción entre existencia de distribución estacionaria y convergencia en cadenas de Markov.
- Campo logístico de EDO representado con la solución exacta de referencia.
- Clasificación corregida de centros/focos en retratos de fase lineales.
- Representaciones separadas para potencial de Lyapunov y trayectoria temporal, evitando mezclar escalas y magnitudes distintas.
- Integración de sistemas rígidos ajustada para visualizar la escala rápida/lenta y la condición de estabilidad.
- Trayectorias depredador–presa integradas con RK4, escalas dinámicas y clasificación de centro neutro para el modelo ideal usado.
- Etiquetas asociadas a controles, foco visible de teclado y textos accesibles en los elementos gráficos.

## Enlaces y sincronización

- Se validaron **134 notebooks** con `nbformat` (formato y estructura) y **137 enlaces locales a HTML** en los ocho paquetes (estudiantes y docentes).
- Los enlaces relativos de simuladores se normalizaron respecto a la carpeta de cada notebook.
- Resultado final: **cero enlaces locales rotos**. Los 546 bloques de código de esos notebooks no se ejecutaron en esta revisión; la comprobación fue del formato del notebook y sus recursos vinculados.
- Los recursos digitales y laboratorios revisados se sincronizaron entre los repositorios estudiantiles y los paquetes docentes.
- Los ocho ZIP internos se reconstruirán desde estas carpetas revisadas y se validará su CRC dentro del ZIP maestro.

## Límites de la revisión

La auditoría de navegador verifica renderizado, controles en extremos, ausencia de errores de ejecución observables, etiquetas, recursos externos y adaptación al ancho móvil. La revisión visual es una inspección de presentación y coherencia general. No equivale a una demostración formal de todos los modelos matemáticos ni a una prueba exhaustiva de cada estado continuo posible.

No se ejecutaron exhaustivamente todos los notebooks en Google Colab ni se compiló el sitio completo con MyST. Esas verificaciones requieren sus respectivos entornos de publicación. Los videos no se han producido todavía: los IDs y sus alcances quedan preparados para la integración posterior del repositorio Manim.
