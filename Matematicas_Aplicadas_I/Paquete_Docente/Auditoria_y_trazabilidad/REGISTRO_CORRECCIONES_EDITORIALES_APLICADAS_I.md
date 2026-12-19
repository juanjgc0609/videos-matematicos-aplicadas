# Registro de correcciones editoriales — Matemáticas Aplicadas I

**Segunda pasada: 16 de diciembre de 2026**

| ID | Archivo | Hallazgo | Cambio efectuado | Prueba/evidencia |
|---|---|---|---|---|
| I-ED-041 | Cuaderno 4 | La actividad dependía de una hoja externa no incluida. | Se redactó una actividad autónoma sobre composición, dominio y transformaciones. | Notebook válido y ejecución sin excepciones. |
| I-ED-042 | Cuaderno 4 | El tratamiento de tangente carecía de gráfica dedicada y el texto alternativo de una imagen era genérico. | Se añadió gráfica con asíntotas verticales y texto alternativo descriptivo. | Código ejecutado; imagen base64 comprobada. |
| I-ED-043 | Cuaderno 5 | Un ejemplo de continuidad estaba incompleto; persistía una instrucción de crear un applet sin guía. | Se completaron los casos removible, continuo y de salto; se graficó el salto y se resolvió $c=\sqrt2$ en el ejemplo del valor intermedio. | Ejecución notebook-level sin excepciones. |
| I-ED-044 | Cuaderno 13 | La derivación general de $f(x)=kx$ usaba un punto inconsistente y la regla de potencia tenía notación incorrecta/incompleta. | Se corrigieron los índices y se añadió la derivación de $x^n$ mediante el binomio de Newton. | Ejecución notebook-level sin excepciones. |
| I-ED-045 | Cuaderno 13 | Las reglas de derivación se asignaban desde un documento no incluido. | Se incorporó explicación de linealidad, producto, cociente y cadena, con actividad propia. | Notebook válido; código sin alteración. |
| I-ED-046 | Cuaderno 09 | La actividad dependía de una hoja de problemas ausente. | Se redactaron dos problemas autónomos sobre cotas de Darboux y se añadió código para visualizar las sumas inferior/superior. | Notebook-level sin excepciones; los resultados coinciden con las integrales exactas. |
| I-ED-047 | Cuaderno 10 | La actividad dependía de una hoja de problemas ausente. | Se redactó actividad autónoma para sumas izquierda, derecha y punto medio con valor exacto y análisis de error. | Ejecución individual de las tres celdas de código. |
| I-ED-048 | Notebooks activos | Algunas celdas carecían de ID explícito. | Se asignaron IDs únicos a las celdas que no los tenían. | 33/33 notebooks válidos; 0 IDs ausentes/duplicados. |

Las actividades que sustituyen hojas ausentes son nuevas consignas equivalentes en objetivos; no se afirma que reproduzcan los enunciados originales que no estaban disponibles.


## Registro de cierre — 16 de diciembre de 2026

| ID | Archivos / alcance | Hallazgo confirmado | Cambio aplicado | Evidencia / estado |
|---|---|---|---|---|
| I-CIE-001 | Notebooks 4, 5, 7, 9 y 10 | Los applets GeoGebra en iframe hacían depender la explicación de un servicio externo. | Sustituidos por visualizaciones Matplotlib reproducibles en el notebook. | 0 referencias `geogebra.org` / `IP.IFrame` en los 33 notebooks activos; ejecución PASS. |
| I-CIE-002 | 33 notebooks activos | El logo remitía a un archivo remoto. | Sustituido por `../ICESI_logo.png` local, verificado desde las cinco carpetas activas. | 0 URLs heredadas de logo remoto; 0 recursos relativos rotos. |
| I-CIE-003 | Cuaderno 19 | Faltaba una exploración visual dedicada de la función acumulada. | Añadida actividad de $G(x)=1-e^{-x}$ con widget y fallback estático. | Ejecución local PASS; visualización interactiva de Colab pendiente. |
| I-CIE-004 | Cuaderno 07 | La suma de Kahan anterior no mostraba una pérdida de precisión clara. | Sustituida por suma secuencial de $[10^{16},1,\ldots,1,-10^{16}]$ y contraste con Kahan/`math.fsum`. | El ejemplo produce diferencia verificable entre suma ingenua y compensada. |
| I-CIE-005 | Cuaderno 08 | Criterio Newton centrado en cambio de iterados; actividad de interpolación/calibración incompleta. | Exigir paso y residuo; agregar spline cúbico y datos de calibración; ligar cota de bisección a iteraciones reales. | Notebook PASS; resultados reproducibles. |
| I-CIE-006 | Cuaderno 16 | Faltaba comparación explícita de diferencia hacia atrás y medida del efecto del filtrado. | Añadida diferencia atrás y métricas RMSE para Savitzky–Golay. | Notebook PASS. |
| I-CIE-007 | Cuaderno 18 | Se podía confundir convergencia lenta con divergencia; la búsqueda acotada no explicitaba sección áurea/Brent ni extremos. | Añadida sección áurea y comparación con Brent acotado y extremos; clasificación basada en factor de iteración; extremo de slider validado. | Notebook PASS; se distinguen $|1-lpha a|<1$, $=1$ y $>1$. |
| I-CIE-008 | Cuaderno 12 | Validación de argumentos y distinción de error de Monte Carlo insuficientes; referencia MIT duplicada. | Validación de entradas en Gauss–Legendre, Romberg y trapecio periódico; error estándar y advertencia de fluctuación; referencia consolidada. | Notebook PASS. |
| I-CIE-009 | Cuaderno 20 | El control podía dejar validación demasiado pequeña y el mismo conjunto se podía interpretar sin cautela. | Split 5/3 predeterminado, widget con fin de ajuste 4–5, mínimos 4/2 y advertencia de muestra didáctica. | Notebook PASS. |
| I-CIE-010 | Evaluación Colab 3 | La explicación de estabilidad no separaba correctamente estabilidad asintótica y caso frontera. | Se explicitó $0<h<2/k$ y el caso $h=2/k$ con factor $-1$. | Notebook PASS. |
| I-CIE-011 | Jornada 3 y claves docentes | La tarea pedía métodos (Heun/RK4) no desarrollados en el curso I. | Reemplazada por análisis de Euler escalar, convergencia y estabilidad; clave docente actualizada. | Preguntas y clave alineadas. |
| I-CIE-012 | README e inventario | Se afirmaba un número equivocado de notebooks con código. | Corregido a 29 ejecutables y cuatro documentos sin código. | 33 notebooks activos: 29 con código + C1 y 3 Jornadas sin código. |
| I-CIE-013 | Cuaderno 19 | Celdas añadidas carecían de ID explícito. | Asignados IDs de celda únicos. | 33/33 notebooks nbformat válidos; 0 IDs ausentes/duplicados. |
| I-CIE-014 | Documentación editorial | Los informes y matriz anteriores no reflejaban la corrida final ni las limitaciones actuales. | Consolidado informe final, matriz de trazabilidad, validación técnica y manifiesto CSV. | 29/29 notebooks con código ejecutados localmente; MyST y Colab real quedan señalados como pendientes. |

**Integridad histórica:** los 26 archivos dentro de `_archivo/` permanecen byte por byte iguales a sus versiones del ZIP canónico. No se incorporaron claves docentes al paquete del estudiante.


## Actualización v6 — 16 de diciembre de 2026

### Correcciones añadidas o verificadas

- C1: se aclara que es un material de inducción en Markdown sin celdas Python; la instrucción de ejecutar código aplica a los cuadernos posteriores.
- C2–C3: se confirma el flujo de introducción a Python y se corrige la interpretación de índices Python (base cero) frente a índices matemáticos (base uno), junto con la justificación analítica de la cota de convergencia.
- C6: se incorpora cuadro de leyes de límites e hipótesis, se explicita la indeterminación 0/0 y se documentan ambos límites laterales en 1/(x−1). Sloughter pasa a capítulo 2, sección 2.3.
- C7: se explicita que el punto debe ser de acumulación del dominio. C7 y C8 citan Lax–Terrell, capítulo 4, según el índice oficial de la obra citada.
- C10–C12: correcciones de ortografía y claridad; C11 distingue integral con signo de área geométrica; C12 define explícitamente el punto medio y la suma correspondiente.
- C18: se separa mínimo muestreado de cota analítica demostrada para la segunda derivada.
- C20: el control de partición exige al menos tres datos de validación.
- Paquete docente: se preservan las tres Jornadas históricas y el `myst_original.yml` en archivo reservado, excluido del repositorio estudiantil.

### Rectificación bibliográfica

La auditoría histórica señalaba que “Differentiation” en Lax–Terrell era capítulo 3. Para la obra *Multivariable Calculus with Applications* (2017), DOI 10.1007/978-3-319-74073-7, Springer muestra que el capítulo 3 es “Functions” y el capítulo 4 “Differentiation”; el capítulo 4 queda confirmado.


### Ajustes residuales tras cotejo integral — cierre v6

| ID | Archivo | Hallazgo | Cambio efectuado | Prueba/evidencia |
|---|---|---|---|---|
| I-CIE-015 | Cuaderno 17 | La primera proposición sobre extremos locales era tautológica y no enseñaba el criterio práctico de clasificación. | Sustituida por el criterio de la primera derivada: cambios de signo de $f'$ a ambos lados del punto crítico. | Ejecución en kernel limpio: PASS. |
| I-CIE-016 | Cuaderno 09 | Un carácter `3` sobrante aparecía después de la fórmula de cota inferior del área. | Eliminado el carácter y normalizada la fórmula. | Ejecución en kernel limpio: PASS. |
| I-CIE-017 | Informe de auditoría | La fórmula del punto medio en la tabla C12 tenía un error tipográfico de transcripción (`x_35`). | Corregido el informe a $c_i=(x_{i-1}+x_i)/2$; el notebook ya contenía la fórmula correcta. | Cotejo directo del notebook C12. |
