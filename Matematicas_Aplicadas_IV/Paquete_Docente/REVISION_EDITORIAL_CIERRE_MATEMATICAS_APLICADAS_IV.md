# Informe de cierre editorial y técnico — Matemáticas Aplicadas IV

**Universidad Icesi · Código 11357–CFT · 15 de diciembre de 2026**

> **Actualización que prevalece para el cierre final (17 de diciembre de 2026):** este informe registra la auditoría del 15 de diciembre y conserva hallazgos históricos. La organización activa se actualizó después: **siete Colabs calificables en `Evaluaciones/` conforman conjuntamente el 30 %**, tres Jornadas aportan 60 % (20 % cada una) y el proyecto 10 %. Las diez Entregas complementarias y los tres Colabs anteriores se integraron en las siete evaluaciones actuales y se conservan como fuentes históricas; no son notas adicionales. La propuesta de calendario ubica las Jornadas en semanas 5, 11 y 16 y la entrega del proyecto en semana 15. El PDF de sílabo no está incluido en el ZIP recibido; la coordinación debe confirmar el esquema y las fechas contra el sílabo vigente y el gradebook.

## Alcance de la intervención

La revisión se realizó sobre el repositorio editorial de Matemáticas Aplicadas IV y se contrastó la estructura de evaluación con el sílabo oficial de la asignatura. Se conservaron los cuadernos y actividades existentes; las versiones anteriores permanecen archivadas dentro de `_archivo/`.

El repositorio resultante contiene 16 cuadernos de contenido, 10 entregas formativas, tres Jornadas escritas, tres evaluaciones oficiales Colab y un proyecto final. Las diez entregas se presentan como ejercicios de preparación y profundización; no se convierten en mecanismos de evaluación adicionales al esquema institucional.

## Correcciones matemáticas y editoriales destacadas

- **Cuaderno 1:** se completó la discusión de las soluciones de equilibrio en ecuaciones separables. En el modelo `P' = kP`, el estado inicial nulo produce la solución `P(t) = 0`; no se afirma que la derivada sea distinta de cero cuando la población se anula. También se distingue la solución de equilibrio `y = 0` que se pierde al dividir por `y` en `y' = y²`, y se precisa el intervalo máximo de la solución particular.
- **Cuaderno 6:** se corrigió la definición de equilibrio en sistemas depredador–presa y se revisaron los equilibrios de los modelos incluidos.
- **Cuaderno 11:** se corrigió una etiqueta matemática de la gráfica del péndulo amortiguado para que el eje angular se renderice correctamente.
- **Cuaderno 12:** se corrigió la representación de la perturbación vectorial en el desarrollo de Taylor de la linealización.
- **Cuaderno 14:** se diferenciaron estabilidad absoluta, A-estabilidad y L-estabilidad. Se explicó que la familia BDF de orden variable no tiene una propiedad de A-estabilidad uniforme para todos sus órdenes; se separó ese comportamiento del método Radau IIA.
- **Cuaderno 15:** se hicieron explícitas las hipótesis locales y globales de los argumentos de Lyapunov y el uso del principio de invariancia de LaSalle.
- **Entrega 9:** se precisó el valor crítico `r = 0` del modelo logístico. En ese valor el campo vectorial se anula para todo estado y no es correcto clasificar las ramas con el criterio lineal hiperbólico; la visualización ahora marca ese caso como no hiperbólico.

## Evaluaciones — organización operativa final

Las siete evaluaciones activas están en `Evaluaciones/`. Cada una se califica sobre 100 puntos y las siete conforman conjuntamente el **30 %** del curso, con igual peso relativo. Las diez Entregas complementarias y los tres Colabs del repositorio previo fueron integrados temáticamente en estas siete actividades y se conservan como fuentes históricas, no como notas adicionales.

| Componente | Ponderación | Organización |
|---|---:|---|
| Colabs 1–7 | 30 % | Siete evaluaciones, igual peso relativo. |
| Jornadas 1–3 | 60 % | 20 % cada una; instrumentos y claves en el paquete docente. |
| Proyecto integrador | 10 % | Rúbrica única sobre 100 puntos; entrega formal en semana 15. |

Las referencias a niveles de IAG en documentos anteriores deben contrastarse con el sílabo institucional vigente. El PDF no está incluido en el ZIP recibido, por lo que este cierre no certifica que las reglas de IAG descritas históricamente sigan siendo la versión institucional vigente.

## Bibliografía y lecturas orientadas

Se conserva la bibliografía señalada por el sílabo y se especifica la lectura pertinente en cada cuaderno, entrega, Colab, Jornada y proyecto. Para los temas especializados se añadieron referencias de mayor profundidad:

- Blanchard, Devaney y Hall, *Differential Equations*, capítulos de EDO de primer orden, sistemas lineales, sistemas no lineales y métodos numéricos.
- Strang, *Differential Equations and Linear Algebra*, para valores propios y sistemas lineales.
- Edwards, Penney y Calvis, *Differential Equations & Linear Algebra*, como texto complementario.
- Khalil, *Nonlinear Systems*, capítulo 4, §§4.1–4.3, para estabilidad de Lyapunov y principio de invariancia.
- Strogatz, *Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering*, capítulo 6, para retratos de fase, sistemas conservativos y péndulo.
- Hairer, Wanner y Lubich, *Geometric Numerical Integration: Structure-Preserving Algorithms for Ordinary Differential Equations*, capítulos 5 y 7, para conservación de primeras integrales e integración simpléctica.
- Hairer y Wanner, *Solving Ordinary Differential Equations II: Stiff and Differential-Algebraic Problems*, para métodos de problemas rígidos.

La bibliografía de software se mantiene separada de la fundamentación matemática.

## Verificación técnica del cierre final

La verificación reproducible de esta versión está consolidada en `VALIDACION_TECNICA.md` y en `VERIFICACION_TECNICA_FINAL.md` del paquete raíz. En el cierre final, los ocho paquetes se comprobaron de forma estática: 154/154 notebooks activos pasan `nbformat.validate`, 574 celdas Python se analizaron sintácticamente sin errores y una celda con magia IPython se omitió de la prueba Python estándar. Las ocho copias de los cronogramas coinciden con sus cuatro documentos maestros.

Los resultados de ejecución que aparecían en este informe del 15 de diciembre corresponden a una versión anterior y no deben interpretarse como certificación de runtime de la versión final. No se ejecutaron todas las celdas tras las últimas ediciones ni se compiló MyST/Jupyter Book.

## Límites y publicación

No se certifica una compilación de producción ni un despliegue remoto. El entorno de trabajo no dispone del CLI de MyST (`myst`/`mystmd`), por lo que queda pendiente ejecutar el build del sitio en el repositorio institucional y probar la navegación, las imágenes y la representación de los widgets en GitHub Pages/Binder. La revisión de esta entrega tampoco sustituye la revisión académica final de los docentes responsables.
