# Informe final de auditoría editorial — Matemáticas Aplicadas I

**Universidad Icesi · Código 11354-CFT · 16 de diciembre de 2026**  
**Versión de trabajo:** segunda pasada editorial, completada y validada localmente.  
**Alcance:** Aplicadas I únicamente; no se modificaron los repositorios de Aplicadas II, III o IV.

## Dictamen

**Cierre técnico-editorial de trabajo: COMPLETADO.** La versión de estudiantes incluye los 33 notebooks activos, las correcciones editoriales y de método efectuadas en esta pasada, una matriz de trazabilidad actualizada, el registro de cambios y la validación reproducible. Los 29 notebooks que contienen código pasaron ejecución local en kernels limpios; los cuatro notebooks sin código se inspeccionaron como materiales documentales.

Este dictamen no equivale a aprobación institucional definitiva ni a certificación de renderizado/compilación web. El renderizado interactivo en Google Colab y la compilación de producción MyST/Jupyter Book quedan expresamente pendientes porque esas herramientas no estaban instaladas/disponibles en el entorno local de prueba. La aprobación final de las consignas y pautas corresponde al equipo docente.

## 1. Fuentes utilizadas y jerarquía

1. **Syllabus oficial de Matemáticas Aplicadas I**, código 11354-CFT, periodo 202610, incluido en el paquete original.
2. **ZIP canónico del repositorio de Aplicadas I**, fechado 16-12-2026, elegido como versión de trabajo y comparado con sus respaldos.
3. **Prompt maestro de continuación**, leído completo antes de iniciar la auditoría.
4. **Propuesta curricular v4 y trazabilidad histórica**, usadas como material de contraste, no como sustituto del syllabus ni como aprobación institucional.

Los ZIP históricos se conservaron como referencia; no se usaron para reemplazar silenciosamente el contenido canónico.

## 2. Inventario definitivo

| Categoría | Cantidad | Observación |
|---|---:|---|
| Cuadernos de contenido | 20 | C1 no contiene código; C2–C20 sí. |
| Entregas en formato de cuaderno | **7** | Siete entregas calificables, numeradas de forma continua y con igual ponderación relativa dentro del 30 % total (organización v5). |
| Jornadas escritas | 3 | Documentos sin código; 50 puntos cada una; 20 % cada una. |
| Laboratorios evaluados | 3 | 3 %, 3 % y 4 % (10 % total). |
| **Total de notebooks activos** | **33** | 20 de contenido + 7 entregas + 3 Jornadas + 3 Laboratorios; 29 con código y 4 sin código. |

Los 29 notebooks con código suman 200 celdas de código. El conjunto activo contiene 640 celdas en total.

## 3. Correspondencia con el syllabus

La ponderación del syllabus se mantiene en 100 %:

- **Siete entregas calificables:** numeración continua 1–7; el componente completo equivale al 30 % y se distribuye por partes iguales. La versión v5 incorpora rúbricas de 100 puntos en las siete entregas.
- **Jornadas de Solución de Problemas:** tres instrumentos de 20 % (60 % total), nivel IAG 1: evaluación individual, presencial y sin asistencia digital.
- **Laboratorios:** 3 %, 3 % y 4 % (10 % total), nivel IAG 3: colaboración con IAG, registro de prompts y modificación crítica.

La organización de calificación v5 suma 100 %: siete entregas con igual ponderación relativa (30 % total) + tres Jornadas (60 % total) + componente aplicado de proyecto/laboratorios (10 %). La diferencia respecto de la tabla del PDF de syllabus queda documentada en la rectificación v5 y requiere formalización institucional.

Las tres unidades y su secuencia se mantienen. C15–C20 amplían el programa docente; no se afirma que el PDF enumere literalmente todos esos métodos. C16 se conserva ubicado en U1 como capítulo puente de aproximación/interpolación, con sus contenidos de búsqueda de raíces conectados también con U2.

## 4. Hallazgos académicos y decisiones editoriales

### Cuadernos 1–14

Se revisó la secuencia original y se conservó su contenido base. Las actividades que dependían de hojas no presentes en el ZIP se sustituyeron por actividades autocontenidas que conservan el objetivo matemático, sin afirmar que recuperan literalmente los enunciados ausentes. Se reforzaron las visualizaciones que ayudan a interpretar transformaciones, secantes, tangentes, límites y acumulación.

- C4, C5, C7, C9 y C10: se retiraron iframes GeoGebra remotos de los notebooks activos y se sustituyeron por gráficas Matplotlib locales.
- C5: se conserva la definición de continuidad/discontinuidad y la bisección se presenta con comprobación de cambio de signo en el intervalo inicial.
- C7: se revisó notación y demostración de la regla de la potencia; se desarrollan producto, cociente y cadena en actividades del capítulo.
- C8: se precisa la interpretación de la derivación implícita y la condición local necesaria para despejar la derivada.
- C9: las visualizaciones de aproximación tangente y pasos de Newton son locales.
- C10: se enfatiza la comparación de candidatos críticos y extremos cuando el problema está restringido a intervalo cerrado.
- C11 y C12: se reemplazaron referencias a hojas externas ausentes por actividades autónomas de Darboux y sumas de Riemann.
- C14: se corrigió notación/explicación del Teorema Fundamental del Cálculo y se agregó una visualización de $G(x)=\int_0^x e^{-t}\,dt=1-e^{-x}$, con salida estática alternativa.

### Cuadernos 11–20

- **C15 — error, convergencia y estabilidad:** se fortaleció la distinción entre error, residuo, condicionamiento, convergencia y estabilidad. La demostración de suma compensada ahora sí produce pérdida de unidades pequeñas en suma secuencial y la contrasta con Kahan y `math.fsum`. El análisis de Euler para $y'=-ky$ se alinea con el factor $1-kh$ y su región de estabilidad.
- **C16 — raíces e interpolación:** Newton solo declara convergencia cuando paso y residuo son pequeños; se incluyen métodos de raíz, comparación de interpolación equiespaciada/Chebyshev y spline cúbico, además de una tabla numérica de calibración autónoma. La cota de bisección usa el número real de iteraciones.
- **C17 — diferenciación numérica:** se comparan diferencias hacia delante, atrás y centradas; Richardson; el efecto del paso; diferenciación por paso complejo; y Savitzky–Golay con métricas RMSE para no basar la comparación solo en una figura.
- **C18 — optimización numérica:** se implementó sección áurea con validación de argumentos y se diferencia de Brent acotado (`minimize_scalar(method="bounded")`); la optimización compara con extremos y el descenso de gradiente clasifica convergencia lenta, marginal y divergencia a partir del factor de iteración. Se corrigió el límite superior del slider para aceptar el extremo incluido.
- **C19 — cuadratura avanzada:** se valida intervalo y número de nodos/niveles; se distinguen cuadraturas deterministas y Monte Carlo; se presenta el error estándar estimado y se advierte que el error de una realización puede fluctuar con $N$.
- **C20 — calibración y modelos separables:** la actividad preserva observaciones de validación fuera del ajuste, limita las particiones a al menos cuatro puntos de entrenamiento y dos de validación para tres parámetros y advierte que el conjunto pequeño es didáctico, no una validación estadística robusta.

### Entregas, Jornadas, Laboratorios y Colabs

Se comprobaron las siete entregas en formato de cuaderno, los tres Laboratorios y las tres Jornadas. En la versión 5 las siete entregas son calificables y comparten el componente del 30 %. La Jornada 3 se realineó con Euler explícito escalar, que es el método desarrollado en el curso I; la clave docente correspondiente se actualizó y se eliminó la exigencia de Heun/RK4 que no forma parte del desarrollo de I. Las claves se mantienen separadas del repositorio estudiantil.

## 5. Resultado de ejecución y control estructural

| Control | Resultado |
|---|---:|
| Ejecución local en kernel limpio | **29/29 PASS** notebooks con código |
| Documentos sin código | 4 revisados como documentos |
| Notebooks válidos según nbformat | 33/33 |
| IDs ausentes / duplicados | 0 / 0 |
| Errores de sintaxis Python | 0 |
| Rutas de archivo MyST | 46 declaradas; 0 inexistentes |
| Enlaces relativos a recursos locales inspeccionados | 0 rotos |
| Applets GeoGebra remotos activos | 0 |
| Logos remotos activos | 0 |
| Archivos históricos `_archivo/` preservados byte a byte | 26/26 |
| Claves docentes dentro del paquete de estudiantes | 0 |

Dos incidencias de limpieza del kernel observadas en una corrida agrupada (C11 y C19) se aislaron y repitieron; ambas pasaron individualmente. El informe de validación indica el entorno, alcance y evidencia.

## 6. Resultado bibliográfico

Se conserva `BIBLIOGRAFIA_Y_MAPA_DE_LECTURAS.md` y `MAPA_DE_LECTURAS_POR_NOTEBOOK.md` como guías centrales para orientar al lector. La auditoría revisó la correspondencia de las lecturas dirigidas con los temas de raíces, interpolación, derivación, cuadratura, optimización, estabilidad y modelos. Se consolidó una referencia MIT duplicada en C19. Las referencias de software se distinguen de las fuentes matemáticas.

La bibliografía no debe leerse como prueba de que cada edición/capítulo sea idéntico en todas las versiones editoriales; los capítulos y secciones se indican para localizar las lecturas dentro de las obras incluidas.

## 7. Paquete y protección del material docente

- El ZIP del estudiante contiene el repositorio de Aplicadas I y sus recursos activos/históricos, sin claves docentes.
- El ZIP docente contiene las claves de las tres Jornadas y su guía de uso.
- `_archivo/` se conserva intacto respecto del ZIP canónico, para mantener trazabilidad de los originales.
- Los ZIP finales se sometieron a prueba CRC y se acompañan de manifiesto de archivos y sumas SHA-256.

## 8. Límites de validación y decisiones que debe aprobar el equipo docente

1. Renderizar en navegador real Google Colab los controles `ipywidgets`, MathJax, gráficas, imágenes y descargas. En este entorno local `ipywidgets` no estaba instalado (aunque sí está declarado en `requirements.txt`), así que se verificó el fallback estático y no el gestor interactivo de Colab.
2. Instalar `jupyter-book`/MyST y compilar el sitio completo. En este entorno no estaban instalados `mystmd`, `jupyter-book`, `sphinx` ni `myst_parser`; solo se verificó YAML y existencia de las 46 rutas.
3. Probar Binder/GitHub Pages bajo las credenciales/configuración institucionales.
4. Aprobar institucionalmente el tiempo, nivel de dificultad, rubricas y cambios de consignas, especialmente las actividades autónomas que reemplazan hojas externas no contenidas en el ZIP.
5. Confirmar la calendarización de los tres cortes parciales. La ponderación de los mecanismos sí coincide con el syllabus suministrado.

## Dictamen de cierre

**Aplicadas I queda cerrada como entrega técnica-editorial de trabajo y lista para revisión docente/institucional.** No se afirma que esté certificada como publicación web de producción o aprobada institucionalmente hasta completar las pruebas y aprobaciones expresamente pendientes. Los cursos II, III y IV permanecen sin modificación.

### Archivos de control

- `MATRIZ_TRAZABILIDAD_EDITORIAL_APLICADAS_I.md`
- `REGISTRO_CORRECCIONES_EDITORIALES_APLICADAS_I.md`
- `VALIDACION_TECNICA.md`
- `MANIFIESTO_AUDITORIA_APLICADAS_I.csv`
- `BIBLIOGRAFIA_Y_MAPA_DE_LECTURAS.md`
- `MAPA_DE_LECTURAS_POR_NOTEBOOK.md`
