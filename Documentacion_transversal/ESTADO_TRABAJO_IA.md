# Estado de trabajo: Matemáticas Aplicadas I–IV

## Presentación y navegación de los cursos

Se integraron resultados y licencia en las portadas de los cuatro cursos. La cabecera enlaza al menú de cursos y Recursos digitales ofrece acceso al índice SIP y a los videos disponibles. Los calendarios, la organización curricular y los mapas de lecturas usan bloques adaptables con estilos compartidos. Los cuatro sitios MyST se compilaron con la ruta base de Pages.

**Actualizado:** 2026-12-20
**Base:** rama `master`; barrido editorial global de contenido completado localmente.

## Fase actual: simuladores I–IV

Se revisaron los notebooks activos, evaluaciones y laboratorios de los cuatro cursos. Se eliminaron títulos duplicados con inicial perdida, se retiraron notas editoriales estudiantiles, se corrigieron fórmulas de matrices y fracciones, se completaron explicaciones puntuales y se sincronizó el orden de las entregas con sus prerrequisitos. En Aplicadas II, Entrega 5 está después del Cuaderno 8; en Aplicadas IV, Entregas 5 y 6 aparecen en ese orden. Los bloques computacionales de IV se presentan como casos aplicados o integradores.

La skill incluye reglas contra encabezados Setext accidentales, duplicados `uaderno`/`ntrega`, consignas incompletas y la confusión entre celdas demostrativas que deben mostrar salidas y celdas de trabajo del estudiante.

Se ejecutaron y guardaron salidas demostrativas completas de Aplicadas I (Cuadernos 3, 10, 13, 15 y 19) y la figura de subespacios de III (Cuaderno 2). Se conservan vacías las respuestas y plantillas que debe resolver el estudiante.

## Validación local

- `python .agents/skills/matematicas-aplicadas/scripts/audit_structure.py`: 102 notebooks activos; 0 errores y 0 avisos.
- `git diff --check`: sin errores.
- `npx --yes mystmd build --html` en cada carpeta de curso: construcciones locales de I, II, III y IV completadas.
- NotebookClient: celdas demostrativas completas ejecutadas; no se usó para rellenar celdas de respuesta.
- El paquete local de la skill se regeneró con `python .agents/skills/matematicas-aplicadas/scripts/package_skill.py`.

## Auditoría de simuladores

Se revisaron los 54 simuladores de los cuatro cursos. Los 54 enlaces incluidos en notebooks activos se normalizaron a las rutas de despliegue bajo `/<curso>/simuladores/` y se validó que cada enlace corresponda al archivo existente del mismo curso. En Aplicadas III y IV se reemplazaron los indicadores genéricos y los controles ambiguos por nombres de magnitudes, leyendas y una pregunta de exploración ligada al concepto de cada modelo.

Validación técnica: 108 scripts JavaScript incrustados sin errores de sintaxis, 48 referencias locales de recursos sin rutas rotas, cuatro construcciones MyST completadas y `git diff --check` sin errores. El despliegue de GitHub Pages se completó; las 54 rutas públicas de simuladores responden HTTP 200. Las simulaciones de II para superficies y cuadratura incluyen rotación 3D, curvas/secciones o prismas y lectura matemática explícita.

La comprobación HTTP posterior al despliegue confirmó las 54 rutas de la versión anterior. Las reconstrucciones y mejoras descritas abajo son cambios locales posteriores y todavía no están desplegadas; por ello, la respuesta HTTP del sitio no refleja el estado local de este trabajo. No se hizo una prueba visual automatizada de todas las combinaciones posibles de controles.

## Revisión complementaria de ejecución y representación

Tras la revisión del estudiante, se confirmó que Unidad 1 de Aplicadas III enumera Cuaderno 3 (ortogonalidad, proyecciones y QR) antes de Entrega 3; la ruta también está en `myst.yml`. En el Cuaderno 1 se capturó la advertencia esperada de mal condicionamiento y se añadieron gráficas de número de condición, error hacia delante y residuo frente al tamaño de la matriz de Hilbert.

En Aplicadas III, las exploraciones que antes terminaban con `No module named 'ipywidgets'` ahora conservan una visualización estática con parámetros de referencia. En Aplicadas II se añadió la misma salida estática a los Cuadernos 6 y 8. Se reejecutaron los 12 notebooks activos de III, los 16 notebooks de contenido de IV, sus siete entregas y el proyecto; también los Cuadernos 6 y 8 de II. Las celdas de respuesta y de laboratorio que debe completar el estudiante siguen vacías.

Validación complementaria: 0 errores de ejecución; 0 salidas activas de Aplicadas III con error de importación de `ipywidgets`; todos los notebooks activos que contienen código de gráfica dejan una imagen renderizada.

El sitio público no mostraba Cuaderno 3 porque MyST usaba cinco rutas de archivos con capitalización distinta a la que Git registra (QR, SVD, Gershgorin, GN_LM y PCA). Se corrigieron las rutas en la navegación y los índices; el auditor de estructura ahora compara las rutas MyST con el índice exacto de Git para detectar este problema también desde Windows.

## Reconstrucción aprobada de A3-C8

Se reemplazó localmente el simulador heredado genérico por una experiencia propia para el Cuaderno 8: predicción antes de revelar, tres retos diagnósticos, reproducción/pausa/paso, plano de estados, espectro complejo con discos de Gershgorin, residuo absoluto y relativo, razón espectral y costo explícito de productos matriz-vector. El contrato pedagógico enlaza sus afirmaciones con pruebas numéricas identificadas; el HTML ofrece resúmenes textuales de las gráficas y funciona sin dependencias externas.

Validación local: nueve autopruebas matemáticas, harness headless con extremos de seis controles, los tres retos, respuesta errónea, avance/reproducción, rango, URL compartible y comprobación de trazabilidad; `git diff --check` limpio. Revisión independiente según nueve criterios: fidelidad/dinámica/representaciones 5; matemáticas/profundidad/feedback/legibilidad/robustez/accesibilidad 4; media 4,33, global 4. Las brechas concretas están en `arquitectura_digital_i_iv/REGISTRO_CALIDAD_SIMULADORES.md`. Este cambio aún no está publicado.

## Reconstrucción aprobada de A3-C12

Se reemplazó el HTML genérico con CDN por un simulador propio del Cuaderno 12. La vista 2D muestra el campo, el recorrido, la tangente y la normal; la 3D presenta un cilindro manipulable. El estudiante compara circulación, flujo radial y flujo cerrado con las integrales de Green, Stokes y divergencia, con tres retos predictivos, acumulación por paso, orientación invertible, cuadratura y costo.

Validación local: nueve autopruebas identificadas en el contrato, dos referencias mpmath a 50 dígitos cotejadas contra la UI, harness headless con siete controles, tres retos, respuesta errónea, cámara, paso/reproducción, orientación, URL y claims; construcción MyST de III completada. Revisión independiente: 5 en fidelidad, matemáticas, dinámica, representaciones y robustez; 4 en profundidad, feedback, legibilidad y accesibilidad; media 4,44, global 4. La autorización general del usuario cubre la reconstrucción del resto; continuar de un simulador por vez según prioridad del triaje. A3-C12 todavía no está publicado.

## Reconstrucciones posteriores: A1-C7 y A4-C7

A1-C7 ahora ejecuta bisección, Newton y Newton amortiguado sobre `f(x)=x²−2`; grafica error, orden, intervalo, residuo y costo. La bisección se detiene al certificar la tolerancia por semilongitud del intervalo. Harness: 9 autopruebas y retos/controles aprobados. Revisión independiente: 5 en fidelidad, corrección matemática, dinámica, representaciones y robustez; 4 en profundidad, feedback, legibilidad y accesibilidad. Media 4,56; fase de primera ronda 4/5.

A4-C7 sustituye el control genérico por trayectorias exactas para `A=[[0,−δ],[1,τ]]` y clasificación en el plano traza–determinante. Distingue sillas, nodos, focos, centros y la línea de equilibrios cuando `det(A)=0`. Harness: cinco autopruebas, cinco controles extremos y tres retos aprobados; MyST de Aplicadas IV construye correctamente. Revisión independiente: matemática/dinámica/representaciones 5; las seis restantes 4. Media 4,33; fase de primera ronda 4/5. El registro guarda las brechas que se abordarán para llevar cada criterio a cinco.

A4-C6 ahora visualiza `X′=AX+b` con solución exacta para una matriz de crecimiento/rotación, componentes temporales, retrato de fase, equilibrio afín y deriva cuando A=0. Harness: cinco autopruebas, siete controles extremos y tres retos aprobados. Revisión independiente: fidelidad/matemáticas/dinámica/representaciones 5; los otros cinco criterios 4. Media 4,44; fase de primera ronda 4/5.

A4-C9 ahora compara soluciones exactas de los casos diagonal, escalar, Jordan y complejo. La norma temporal y el retrato permiten distinguir estabilidad de estabilidad asintótica, incluido el crecimiento lineal de Jordan en λ=0. Harness: nueve autopruebas, seis controles y tres retos aprobados; MyST de IV construye correctamente. Revisión independiente: cinco primeros criterios 5; feedback, legibilidad, robustez y accesibilidad 4. Media 4,44; fase de primera ronda 4/5.

A3-C4 reconstruye mínimos cuadrados como proyección en ℝ³. La cizalla cambia la base/coordenadas y el condicionamiento sin mover el subespacio; el control d desplaza b en la normal y enactúa el reto sobre p y r. Se contrastan QR, ecuaciones normales, ortogonalidad y Pythagoras en una vista geométrica interactiva. Harness: nueve autopruebas, seis controles y tres retos aprobados; MyST de III construye. Revisión independiente: fidelidad, matemática, representaciones y tarea/feedback 5; profundidad, dinámica, legibilidad, robustez y accesibilidad 4. Media 4,44; fase 4/5.

## Reconstrucciones aprobadas: A3-C10 y A3-C3

A3-C10 ahora ajusta el modelo exponencial con Gauss–Newton y Levenberg–Marquardt, compara pérdidas L2/Huber, residuos y sensibilidad en intervalos cortos. La revisión independiente confirmó Jacobiano, ecuación normal, amortiguamiento y pesos Huber. Se eliminó el antiguo mensaje de aceptación no sustentado y el cálculo se controla paso a paso. Harness: 9 autopruebas, 6 controles extremos y 3 retos; revisión: media 4,44, fase 4/5. Las brechas de identificabilidad, feedback, trayectoria gráfica, navegadores/lector de pantalla y nuevas pruebas quedan en el registro.

A3-C3 ahora compara Gram–Schmidt clásico, modificado y Householder para A=[[1,1,1],[1,1+ε,1],[1,1,1+ε]], con det(A)=ε². El usuario distingue reconstrucción y ortogonalidad mientras varía ε logarítmicamente. El harness pasa 4/4 autopruebas, extremos y tres retos. La revisión independiente comprobó los coeficientes R de cada algoritmo y asignó media 4,33, fase 4/5. Quedan registradas para la ronda siguiente la explicación de pérdida de ortogonalidad, pasos internos de los algoritmos, accesibilidad/visualización avanzada y pruebas sobre el barrido.
A3-C2 fue reconstruido como una matriz 3×2 con separación logarítmica entre columnas y un control de dependencia exacta. Se visualizan Col(A), N(Aᵀ), Row(A) y N(A), con rango, valores singulares y condición. Revisión independiente: seis autopruebas, casos α=0 y rangos 1/2, todos los criterios al menos 4/5 (media 4,00). El registro conserva brechas sobre umbral visible, validación cuantitativa y accesibilidad textual.

A4-C10 reemplaza el retrato de fase genérico por soluciones cerradas subamortiguada, crítica y sobreamortiguada de m=1. Se sincronizan desplazamiento y fase con el tiempo, y la energía tiene escala independiente. La revisión detectó y permitió arreglar la gráfica que ocultaba E/E0 con amplitud baja. Harness: cuatro autopruebas y extremos físicos, incluyendo x0=.2, v0=0, c=0; revisión final, media 4,11 y fase 4/5.


A4-C5 reconstruido para el PVI y′=−ky: compara Euler, Heun y RK4 con solución exacta, orden empírico y factores de estabilidad; el eje de trayectoria se adapta para incluir divergencias. Harness 4/4 y extremos k/n; la revisión confirmó que el límite de Euler se explica como decaimiento asintótico 0<kh<2, con kh=2 neutral. Global de primera ronda: 4/5.

A1-C16 reconstruido para P(t)=2+0,5t+0,08t²; corrige el valor exacto a 215/3 kWh y compara extremos, punto medio y trapecio por geometría y convergencia logarítmica. Harness 5/5; cuenta las formas renderizadas y verifica fórmulas exactas de los errores cuadráticos. Revisión independiente: matemáticas 5, otros ocho criterios 4; media 4,11, fase 4/5.

## Primer pase adicional de simuladores de Aplicadas I

Se reconstruyeron A1-C3, A1-C8b y A1-C13. C3 separa gráficamente términos discretos y sumas parciales, alinea la convención de N y reporta correctamente los casos de convergencia y divergencia; C8b usa interpolación baricéntrica, escala adaptada sin recortes, error en un segundo gráfico y un reto predictivo; C13 calcula el óptimo factible, derivada y sentido de mejora para minimización o maximización. A1-C14 reporta contrato inválido y mínimo fuera del intervalo; A1-C18 reutiliza evaluaciones y cuenta 4L+1 para L hojas.

Validación: 39 harnesses headless pasan, incluidos los cuatro nuevos/actualizados; `git diff --check` sin errores de whitespace. Revisión independiente: todos los nueve criterios quedan ≥4 en C3, C8b, C13, C14 y C18. Sus notas y brechas concretas para la ronda 5/5 constan en `arquitectura_digital_i_iv/REGISTRO_CALIDAD_SIMULADORES.md`. Las rutas locales y manifiesto estudiantil de Aplicadas I se actualizaron; no se ha desplegado esta tanda ni revisado visualmente en todos los navegadores.

La primera ronda total aún continúa: quedan por abordar A2-C2–C6 y C9–C12; A3-C5, C6 y C9; A4-C1, C3 y C4.

## Reconstrucción incremental A2-C2–C4

A2-C2 reemplaza la falsa clasificación por un umbral absoluto de determinante con rango, valores singulares, área y orientación; añade navegación espacial por arrastre/zoom y resumen accesible. A2-C3 ahora compara una cadena regular con alerta absorbente, presenta las transiciones, la leyenda de trayectorias/equilibrio y la distancia L₁ a estacionariedad. A2-C4 identifica niveles numéricos, adapta el eje z de los perfiles y corrige cruces de nivel exactos en marching squares; se comprobó explícitamente la silla z=0.

Validación local en ese corte intermedio: 42 harnesses headless pasaban y los manifiestos de I y II se habían recalculado. El cierre vigente de este lote está resumido en la sección final de este archivo: 54 harnesses aprobados, revisión de A2-C2 completada y cuatro builds locales correctos.

## Cierre de la primera ronda técnica de los 54 simuladores

El inventario confirmado es I: 15, II: 11, III: 12 y IV: 16 simuladores. Se ejecutaron los 54 harnesses headless del registro; resultado actual: **54 aprobados, 0 fallidos**. Los harnesses comprueban comportamiento matemático, cambios de controles y casos límite específicos de cada herramienta. `git diff --check` no reporta errores de whitespace; las advertencias que muestra Git son únicamente normalización LF/CRLF.

Los cuatro cursos compilaron con MyST en local: I 38 páginas, II 31, III 31 y IV 35. Se recalcularon los manifiestos SHA-256 estudiantiles afectados. Estos resultados validan la copia local actual; las mejoras recientes no se han desplegado al sitio público y no se afirma que la versión pública refleje este estado. La segunda ronda de diseño sigue siendo llevar las brechas de 4/5 a 5/5; las fichas detalladas y sus razones están en `arquitectura_digital_i_iv/REGISTRO_CALIDAD_SIMULADORES.md`.

## Segunda ronda 5/5 en curso

Se avanzaron brechas verificables en A1-C3 (contraejemplo armónico, tabla accesible y suma término a término), A1-C13 (modelos distintos, óptimo libre/factible y búsqueda ternaria por pasos), A1-C14 (modelos unimodal/multimodal e historial accesible), A1-C8b (interpolación progresiva, tabla de nodos y feedback matemático), A2-C2 (reto de determinante y orientación, marcas y navegación por teclado), A2-C4 (asymptotic decider, reto de derivada parcial, ticks y rotación accesible), A2-C3 (reto de absorbencia y P(Alerta) explícita), A2-C6 (dos funciones, reto de clasificación que comprueba primero ∇f=0, avance direccional y tabla comparativa), A2-C9 (dos integrandos, refinamiento por pasos, reto del costo cuadrático y ejes x/y/z marcados), A2-C10 (dos integrandos, dos órdenes, reto de continuidad y corte por pasos), A2-C11 (controles geométricos θ y φ y reto del Jacobiano) y A3-C8 (fórmula estable de autovalores y feedback de reto específico). Se cerraron a 5/5 A1-C3, A1-C8b, A1-C14, A2-C2, A2-C3, A2-C4, A2-C5, A2-C6, A2-C9, A2-C10, A2-C11, A2-C12, A3-C8 y A3-C12. A4-C7 avanzó a 4,89 con aviso de recorte, marcas, feedback contextual y tres regresiones de frontera; falta comparar otro representante matricial. Se añadieron navegación por teclado, forma de elipse al Monte Carlo, condiciones teóricas y resumen de flujos.

Nueva evidencia: pasan los 54 harnesses de simulador y el auditor estructural de accesibilidad de 89 canvas; 108 vistas de navegador (54 simuladores en escritorio y móvil) se abren sin errores, desbordamientos ni canvas sin descripción. Los cuatro sitios MyST se reconstruyeron en local. A1-C3, A1-C8b, A1-C13, A1-C14, A2-C2, A2-C3, A2-C4, A2-C6, A2-C9, A2-C10, A2-C11 y A3-C8 pasan harnesses ampliados. Se ejecutaron los 54 harnesses tras los últimos cambios: 54 aprobados. Playwright confirmó A2-C12 en escritorio/móvil (círculo y elipse, sin overflow ni errores) y A3-C12 a 390 px, sin overflow ni errores; se inspeccionaron capturas móviles. Las mejoras siguen locales. A4-C7 y otros simuladores conservan criterios 4/5 registrados, así que el despliegue queda pendiente hasta cerrar toda la rúbrica.

## Integración de colecciones SIP

Se incorporaron los paquetes entregados para I v12 y II–IV v4. Los 54 simuladores se publican desde la subcarpeta `SIP` de cada curso y los cuadernos enlazan a esa colección. Las versiones anteriores permanecen en sus rutas originales para conservar la trazabilidad de las pruebas previas. El inventario `arquitectura_digital_i_iv/INVENTARIO_SIP.csv` registra las huellas de los archivos recibidos.

La validación estructural comprobó los 54 propietarios únicos, recursos locales y manifiestos. Los 54 HTML abrieron en Chromium con controles y fórmulas, sin errores de JavaScript. Los cuatro sitios MyST compilaron localmente. Esta comprobación confirma la integración técnica y no sustituye la evaluación pedagógica de cada SIP.

## Índices de los SIP

Se generó un índice ejecutable por simulador y un catálogo por curso ordenado por unidad y cuaderno. Los enlaces de los cuadernos apuntan a las URL publicadas de los índices para evitar que MyST separe los HTML de sus recursos. Se comprobaron los 54 índices en Chromium local con gráfica visible. La verificación de publicación se realiza con `arquitectura_digital_i_iv/verificar_navegacion_sip.py`.

## Actualización de SIP I–IV

Se integraron I v14 y II–IV v6, incluidos sus recursos de guía. Los índices recuperan el diseño azul de los paquetes y muestran unidad, cuaderno y tema. La navegación MyST conserva una sola entrada de Recursos digitales, cuyo enlace abre el índice del curso. Se comprobaron los 54 índices y sus gráficas en Chromium.
