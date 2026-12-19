> **Rectificación v6 de Matemáticas Aplicadas I:** las referencias históricas en este registro a “tres Colabs de 10 % + cuatro Entregas formativas” describen el esquema anterior a la v5 y no la organización pública vigente. En v5, las siete actividades son Entrega 1–7, todas calificables y con igual participación en el 30 % total. Las Jornadas (20 % cada una) y el componente aplicado (10 %) permanecen separados. La organización de II–IV no se modifica.

# Registro de correcciones editoriales y matemáticas — Colección I–IV

**Corte de auditoría: 15 de diciembre de 2026.** Se describen cambios efectuados en los repositorios activos y se distingue el tipo de corrección. Los originales permanecen preservados en las carpetas `_archivo/`.

## Matemáticas Aplicadas I

- **Cuaderno 3 — Sucesiones y límites:** correcciones ortográficas y sintácticas; precisión sobre convergencia finita y divergencia a infinito; se reformuló la frase que sugería que estimar límites exige generalmente cómputo; se añadió una serie geométrica con resto explícito y actividades de epsilon–N, orden de convergencia y límite de observación gráfica.
- **Cuaderno 5 — Límites y continuidad:** se sustituyó la prohibición de SymPy/SciPy por una regla pedagógica adecuada: el estudiante debe desarrollar primero el argumento y puede usar software como verificación posterior. Se corrigieron erratas visibles en la explicación de bisección.
- **Cuaderno 20 — Calibración y modelos:** se aisló la nomenclatura del ejemplo de enfriamiento para que no sobrescriba variables usadas por el experimento de calibración; se conserva la separación de entrenamiento y validación.
- **Cuadernos 9–10 y 15–20:** se incorporaron ejemplos interpretados y experimentos sobre error, convergencia, búsqueda de raíces, interpolación, diferenciación numérica, optimización y cuadratura avanzada.

## Matemáticas Aplicadas II

- **Cuaderno 10 — Covarianza y condicionamiento:** se añadió la justificación de semidefinitud positiva y preguntas para distinguir covarianza de independencia, residuo de error y distribución estacionaria de convergencia en cadenas de Markov.
- **Cuaderno 19 — Monte Carlo:** se conservó la construcción de la integral como esperanza, el error estándar \(s/\sqrt{N}\), la transformación con Jacobiano, la comparación cuasi-Monte Carlo y la discusión explícita de presupuestos de evaluación.
- **Proyecto integrador:** se reforzó la reproducibilidad con conjunto sintético de respaldo; la partición de entrenamiento/validación antecede al escalamiento; el modelo base usa predictores numéricos declarados y no trata variables categóricas como si fueran numéricas; se corrigió indexación de columnas por nombre y se limpiaron restos de texto ajeno al material docente.
- **Navegación:** el notebook del proyecto se incluye en el índice MyST; se sustituyó el mapa bibliográfico global mal rotulado por un mapa local de II, y el mapa completo de I–IV se mueve al nivel de la colección.

## Matemáticas Aplicadas III

- **Nb5/Nb6/Nb7:** se desarrollaron las conexiones entre sistemas lineales, espacios y condiciones de mínimos cuadrados, con reconstrucción y residuo como pruebas independientes.
- **Nb11 — Gauss–Newton y Levenberg–Marquardt:** se añadió la derivación de la linealización del residual, la condición de estacionariedad, el paso de Gauss–Newton, el amortiguamiento y la formulación aumentada que evita formar ecuaciones normales; se incorporó un ejemplo numérico de un paso y preguntas diagnósticas.
- **Nb12 — PCA:** se amplió la interpretación de componentes y validación, con énfasis en centrado, relación entre SVD y covarianza y selección de particiones acordes al diseño de datos.
- **Nb14 — Cálculo vectorial:** se añadieron ejercicios de circulación, flujo, parametrización y verificación de hipótesis de Green/Stokes/divergencia.
- **Entrega 8:** el punto inicial de optimización quedó dentro de las cotas declaradas, evitando fallos de ejecución por una inicialización inadmisible.
- **Proyecto:** se distingue reconstrucción sintética reproducible de una aplicación con datos reales o simulados justificados; se incluyen validación, identificabilidad y limitaciones.

## Matemáticas Aplicadas IV

- **Cuaderno 14:** se separó el caso de un valor propio repetido con dos vectores propios independientes del caso defectivo con bloque de Jordan; se corrigió la forma de la solución que incluye \(t e^{\lambda t}\) únicamente en el caso defectivo.
- **Cuadernos 10, 14, 16 y otros capítulos:** se añadieron desarrollos sobre masa–resorte, estabilidad absoluta, métodos implícitos, calibración, Jacobiano de sensibilidad y lectura de parámetros.
- **Entrega 10:** se ubicó en la Unidad 2 y se enlazó en `myst.yml`; antes existía en el ZIP, pero no aparecía en la navegación del libro.
- **Entregas de Aplicadas I:** se aclara el conteo de siete entregas en formato de cuaderno: tres entregas evaluativas en Google Colab (10 % cada una; 30 % total) y cuatro entregas prácticas formativas (sin porcentaje adicional). Las rúbricas de los Colab conservan su escala interna de 100 puntos.
- **Modelos no lineales:** se corrigió el caso crítico \(r=0\), donde el campo logístico se anula para todos los estados y no se debe inferir estabilidad de ramas mediante una linealización no hiperbólica.

## Correcciones transversales

- Cada curso tiene un `project.id` independiente en `myst.yml`.
- Los índices MyST incluyen todos los notebooks activos, materiales de referencias y trazabilidad, sin rutas inexistentes.
- La navegación distingue unidades, entregas formativas, Jornadas, evaluaciones oficiales, laboratorios y proyecto.
- Se elaboró un índice bibliográfico por cada notebook activo; el mapa global incluye ahora las 123 piezas activas (no solo los 110 materiales que aparecían en el registro global anterior).
- Se mantiene la evaluación institucional: I = 30 % Colab + 60 % Jornadas + 10 % laboratorios; II–IV = 30 % Colab + 60 % Jornadas + 10 % proyecto.


## Registro de correcciones verificadas en la auditoría focalizada de Matemáticas Aplicadas I (16 de diciembre de 2026)

| Ubicación | Hallazgo | Intervención | Verificación |
|---|---|---|---|
| `Evaluaciones/Colab1...` | La consigna anunciaba comparar métodos para raíces, pero el código original implementaba solo bisección. | Se incorporaron bisección y Newton, la cota de error, tabla, gráfica y la distinción residuo/error verdadero. | Ejecución completa del notebook en kernel limpio: PASS. |
| `Evaluaciones/Colab2...` | La consigna exigía comparar diferencias hacia delante, atrás y centradas, así como una optimización, pero el experimento no cubría la consigna completa. | Se implementaron las tres diferencias, comparación de error, Richardson, ruido y optimización acotada. | Ejecución completa del notebook en kernel limpio: PASS. |
| `Evaluaciones/Colab3...` | La actividad anunciaba cuadratura y Euler, pero no presentaba la implementación de Euler. | Se añadieron comparación de reglas, Simpson con requisito de paridad, estimación de orden, modelo de enfriamiento y Euler con estudio de estabilidad. | Ejecución completa del notebook en kernel limpio: PASS. |
| `Notebooks/Cuaderno_05_limites_y_continuidad_de_funciones.ipynb` | Permanecía un punto sin resolver señalado a los estudiantes. | Se sustituyó por ejemplo resuelto de continuidad en empalme, con límites laterales, valor y gráfica. | Ejecución de Cuaderno 5: PASS. |
| `Notebooks/Cuaderno_19_teorema_fundamental_del_calculo.ipynb` | Consignas vagas y problemas de notación/ortografía. | Se corrigió notación, prosa y actividades de comprensión sobre TFC, antiderivadas, EDO y Euler. | Ejecución de Cuaderno 19: PASS. |
| `Notebooks/Cuaderno_03_sucesiones_y_limites_de_sucesiones.ipynb` | Erratas y formulación editorial mejorable en el capítulo de sucesiones. | Corrección de texto matemático y terminología. | Ejecución de Cuaderno 3: PASS. |
| `README.md`, `Entregas/README.md`, navegación y calendario (v5) | La documentación previa separaba indebidamente tres Colabs y cuatro Entregas de práctica. | Se consolidan siete actividades calificables en una sola secuencia Entrega 1–7, con 30 % total distribuido en partes iguales; se protegen las Jornadas y se publica el ciclo de asignación, trabajo acompañado y envío. | Conteo público 20 cuadernos + 7 entregas + 3 guías de laboratorio = 30 notebooks; los tres instrumentos de Jornada permanecen en paquete docente. |
| Referencias de Jornadas y evaluaciones | Lecturas genéricas o poco específicas. | Lecturas dirigidas precisadas por capítulos/secciones y documentación técnica separada. | Contraste con índices editoriales e institucionales. |

Las correcciones anteriores se aplicaron al repositorio activo. Las versiones previas y originales permanecen archivadas; el contenido histórico no se sobrescribió.
