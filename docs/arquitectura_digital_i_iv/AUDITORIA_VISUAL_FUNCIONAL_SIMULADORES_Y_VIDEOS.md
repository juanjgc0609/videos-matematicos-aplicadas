# Auditoría visual y funcional de simuladores y recursos audiovisuales

**Fecha:** 17 de diciembre de 2026  
**Versión:** ajuste de arquitectura didáctica digital I–IV

## Resumen

La arquitectura final contiene 24 simuladores HTML y 27 bloques de video conceptual planificados para los cuatro cursos. Los videos están vinculados a los 12 laboratorios (no a las 28 Colabs/Entregas). Los simuladores pueden acompañar tanto laboratorios como Colabs cuando su uso se justifica.

| Curso | Simuladores | Videos conceptuales | Laboratorios |
|---|---:|---:|---:|
| Aplicadas I | 7 | 7 | 3 |
| Aplicadas II | 5 | 7 | 3 |
| Aplicadas III | 5 | 6 | 3 |
| Aplicadas IV | 7 | 7 | 3 |
| **Total** | **24** | **27** | **12** |

## Qué se inspeccionó

1. Presentación: jerarquía de títulos, distribución entre controles y gráficos, legibilidad, etiquetas, unidades y tarjetas de resultados.
2. Interacción: controles de rango en valores mínimos y máximos, selectores en opciones alternativas y actualización de la vista.
3. Ejecución: errores JavaScript de página, consola, solicitudes fallidas y resultados visibles no finitos.
4. Adaptación: vista de escritorio y pantalla estrecha de 390 px.
5. Accesibilidad básica: asociación de etiquetas con controles, foco de teclado y atributos descriptivos para gráficos.
6. Integración: enlaces relativos desde notebooks hacia los archivos HTML reales en los paquetes estudiantiles y docentes.

## Resultado de pruebas de navegador

| Indicador | Resultado |
|---|---:|
| HTML de simuladores comprobados | 24/24 |
| Errores JavaScript en la página | 0 |
| Errores de consola | 0 |
| Fallos de solicitudes de recursos | 0 |
| `NaN`, `Infinity` o `undefined` visibles en pruebas | 0 |
| Controles sin etiqueta asociada | 0 |
| Recursos externos o CDNs necesarios | 0 |
| Desbordamiento horizontal en 390 px | 0 |
| Controles de rango/selectores ejercitados | 137 |
| Notebooks inspeccionados en los 8 paquetes | 134 |
| Enlaces locales a HTML comprobados | 137 |
| Enlaces rotos restantes | 0 |
| Colabs/Entregas con al menos un simulador | 28/28 |
| Notebooks con formato nbformat válido | 134/134 |
| Celdas de código presentes (no ejecutadas en esta auditoría) | 546 |

## Mejoras relevantes incorporadas

- Se separaron recursos combinados de Aplicadas I para distinguir convergencia/error, derivada, optimización unidimensional, raíces, interpolación, cuadratura y EDO separables.
- Se creó un simulador diferenciado de optimización multivariable para Aplicadas II, separado del simulador de superficies, curvas de nivel y gradiente.
- Se corrigió la construcción de curvas de nivel y vectores del gradiente para evitar uniones o segmentos engañosos.
- SVD gestiona matrices singulares sin emitir valores infinitos y muestra direcciones singulares.
- Markov distingue convergencia de la cadena y existencia de una distribución estacionaria.
- Campos de dirección de EDO utiliza una solución logística exacta como referencia visual.
- Se corrigió la clasificación de centros y focos en sistemas lineales.
- Rigidez representa las escalas lenta y rápida en una comparación legible y distingue el caso de frontera de estabilidad.
- Lyapunov muestra el potencial y la evolución temporal en ejes separados, evitando superponer magnitudes distintas.
- El modelo depredador–presa usa integración RK4, límites gráficos adaptables y la clasificación apropiada del centro neutro ideal.
- Se agregaron/normalizaron etiquetas asociadas a controles y ayudas de foco/lectura para teclado y tecnología asistiva.

## Organización de videos

- Los videos se diseñan como explicaciones generales de bloques conceptuales dentro de una unidad.
- Una unidad puede requerir más de una pieza cuando incluye ideas diferentes que conviene explicar por separado (por ejemplo, derivadas y optimización; integrales y EDO separables).
- Una pieza puede servir a más de un laboratorio; el ID es estable y se reutiliza.
- Los 27 IDs se encuentran en los catálogos `02_Recursos_digitales/Videos/README.md` y en la matriz `MATRIZ_GENERAL_VIDEOS_SIMULADORES_LABORATORIOS.csv`.
- Los únicos notebooks con referencia a estos IDs son los 12 laboratorios. No hay ID, bloque ni placeholder de video en las 28 Colabs/Entregas ni en los cuadernos de desarrollo.
- Las carpetas `Videos/` tienen únicamente el README/catálogo. La producción audiovisual y la fusión con el repositorio Manim quedan para una fase posterior.

## Límites y cautelas

Los resultados confirman que los simuladores cargan, responden a los controles ejercitados y mantienen una presentación utilizable en las vistas probadas. No constituyen una demostración formal de todos los modelos, una validación de todo el espacio continuo de parámetros ni una revisión docente de cada afirmación matemática especializada. Los resultados se deben leer junto con la inspección visual y el sentido de las actividades.

No se ejecutaron exhaustivamente los 134 notebooks en Google Colab ni se compiló todo el sitio MyST. La prueba de enlaces verifica los archivos locales referenciados desde los notebooks; la publicación final requiere comprobar URL, navegación y permisos en el hosting institucional. No se incluyen videos ni se afirma que estén producidos.
