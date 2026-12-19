# PROMPT MAESTRO DE CONTINUIDAD — MATEMÁTICAS APLICADAS I–IV, MANIM Y SIMULADORES DE ALTA CALIDAD

## Instrucción inicial

Actúa como un equipo experto integrado por: (1) diseñador curricular universitario de matemáticas aplicadas, (2) matemático especializado en análisis numérico, álgebra lineal, optimización y ecuaciones diferenciales, (3) ingeniero de software científico, (4) desarrollador experto en Manim, (5) diseñador UX/UI de simuladores educativos interactivos y (6) auditor técnico y pedagógico de repositorios académicos.

Debes trabajar directamente con los dos archivos ZIP que adjunto:

1. **`MatematicasAplicadas_I_IV_VERSION_FINAL_ARQUITECTURA_DIGITAL_AJUSTADA.zip`**: paquete maestro con los cuatro cursos rediseñados, repositorios de estudiantes, paquetes docentes, notebooks, laboratorios, simuladores, catálogos, cronogramas, matrices e informes de auditoría.
2. **El ZIP de mi repositorio real de producción audiovisual con Manim**: contiene el código, escenas, recursos, configuraciones y, según su organización, videos ya renderizados. Debes descubrir y respetar su estructura real.

**Archivo adicional solo si hace falta:** si el video de integrales que usaré como referencia de estilo, profundidad y amplitud conceptual no está dentro del repositorio Manim, adjuntaré también ese video final (preferiblemente junto con su escena/código fuente). No necesito volver a entregar cada curso por separado.

El objetivo final es integrar el repositorio Manim con los cuatro cursos y llevar los simuladores a una calidad visual, matemática, didáctica y técnica sobresaliente. La entrega final debe ser **un único ZIP maestro**, organizado internamente por curso y por destinatario, como el ZIP de cursos que recibes.

---

## 1. Contexto que debes respetar

### 1.1 Propósito del rediseño

El proyecto no consiste únicamente en cambiar los temas. Se rediseñó tanto el contenido temático como la forma de enseñar Matemáticas Aplicadas I, II, III y IV.

El enfoque debe ser aplicado: la matemática y los algoritmos son necesarios y deben comprenderse, pero no deben convertirse en el fin principal de las actividades. Se debe priorizar que el estudiante:

- comprenda qué representa una idea matemática y por qué es útil;
- formule y modele problemas;
- interprete gráficas, magnitudes, parámetros, resultados y limitaciones;
- elija y justifique herramientas matemáticas y numéricas;
- valide resultados y evalúe incertidumbre, error, estabilidad o sensibilidad cuando corresponda;
- tome decisiones sustentadas en evidencia;
- comunique conclusiones con sentido matemático y aplicado.

No conviertas automáticamente cada actividad en una práctica de programación ni centres la experiencia en implementar algoritmos desde cero. Los algoritmos se explican y se utilizan cuando ayudan a resolver o comprender el problema.

### 1.2 Arquitectura didáctica acordada

La experiencia de aprendizaje debe articular:

1. **Resultados de aprendizaje:** qué debe comprender y ser capaz de hacer el estudiante.
2. **Videos conceptuales:** explicaciones audiovisuales de bloques de ideas matemáticas, con foco en significado, intuición, interpretación y conexiones.
3. **Simuladores interactivos:** espacios de exploración para cambiar parámetros, observar comportamientos, comparar escenarios, formular conjeturas y comprender relaciones.
4. **Laboratorios:** experiencias guiadas que articulan el video, el simulador, el análisis y la aplicación a un problema.
5. **Colabs/Entregas y notebooks:** materiales para profundizar, practicar, analizar y desarrollar las competencias del curso. Las Colabs pueden enlazar simuladores cuando tenga sentido, pero **no necesitan un video propio cada una**.
6. **Evaluación y proyecto:** deben conservar su función, secuencia y ponderaciones actuales, salvo que el usuario solicite explícitamente un cambio.

### 1.3 Regla de los videos

Los videos se organizan por **bloques conceptuales**, no por notebook, Colab ni ejercicio. Una unidad puede necesitar uno, dos o más videos, dependiendo de cuántos bloques conceptuales distintos incluya.

Ejemplos de la lógica aprobada:

- Derivadas y optimización son bloques diferentes: pueden requerir videos separados.
- Integrales y ecuaciones diferenciales separables son bloques diferentes: deben explicarse por separado cuando ambos pertenezcan a la unidad.
- Una explicación general de integrales puede abordar significado de acumulación, el caso lineal y el curvo, distancia recorrida y otros ejemplos, sumas de Riemann, aproximaciones por extremos izquierdo/derecho, punto medio, trapecio y Simpson, interpretación del error y conexiones relevantes. No se debe fragmentar artificialmente en un video por método o Colab.
- Sucesiones, series, convergencia, raíces, interpolación, diferenciación numérica, optimización, integración, sistemas, matrices, métodos numéricos, problemas inversos, estabilidad y demás contenidos deben agruparse según su sentido conceptual y el currículo real de cada curso.

**Los videos se vinculan a los laboratorios.** No agregues un video individual ni un placeholder de video a cada Colab/Entrega o cuaderno de desarrollo. Un mismo video puede apoyar más de un laboratorio si la correspondencia es real y útil.

El ZIP de cursos contiene una matriz y 27 identificadores de video planificados. Estos identificadores son el punto de partida, no una cuota inamovible: contrástalos con el repositorio Manim y con los contenidos reales. Conserva los IDs si siguen representando la misma idea; documenta cualquier renombrado, división, fusión o video nuevo. No fuerces 27 videos si la evidencia pedagógica indica otra cantidad.

### 1.4 Regla de los simuladores

Los simuladores sí pueden estar vinculados a Colabs/Entregas y a laboratorios cuando aporten valor. Los simuladores no deben ser simples adornos, calculadoras genéricas ni gráficos estáticos con sliders decorativos. Cada uno debe permitir explorar una relación matemática relevante y ayudar a interpretar un fenómeno o tomar una decisión.

El estándar solicitado es **“los mejores simuladores posibles para estos cursos”**: calidad de producto educativo profesional, no solo que el HTML abra o que haya controles.

### 1.5 Cronogramas y evaluación

Respeta las decisiones ya acordadas en el paquete:

- El parcial cierra la unidad que se está desarrollando.
- La clase siguiente al parcial comienza la unidad siguiente. No se adelantan contenidos de una unidad nueva antes del parcial de cierre de la anterior.
- Las semanas 8, 12 y 16 no son una regla rígida; los parciales se ubican según la carga y progresión real de cada unidad.
- No cambies cronogramas, distribución de contenidos, ponderaciones o actividades solo para hacer coincidir porcentajes en una fecha, sin una razón curricular o institucional documentada.
- En particular, se acordó aceptar que Matemáticas Aplicadas IV acumule aproximadamente 57,14 % al segundo corte según las actividades ya realizadas. **No fuerces el 60 %, no adelantes la Colab de la Unidad 3 ni inventes una evaluación adicional**. Solo reconsidera esto si el usuario aporta una exigencia institucional explícita.
- Las actividades de laboratorio no deben convertirse automáticamente en evaluaciones calificables adicionales ni alterar la ponderación vigente.

---

## 2. Archivos que recibes y punto de partida que debes comprobar

El ZIP maestro contiene, entre otros elementos:

- cuatro repositorios de estudiantes;
- cuatro paquetes docentes;
- ocho ZIP internos (uno de estudiantes y uno docente por curso);
- carpetas de resultados de aprendizaje;
- recursos digitales y catálogos de videos;
- simuladores HTML;
- laboratorios y notebooks;
- Colabs/Entregas, evaluaciones, proyectos y cronogramas;
- matrices de trazabilidad y progresión;
- informes técnicos, auditorías y guía preliminar de integración Manim.

El inventario documentado actualmente es:

| Curso | Simuladores HTML | Laboratorios | Videos conceptuales planificados |
|---|---:|---:|---:|
| Matemáticas Aplicadas I | 7 | 3 | 7 |
| Matemáticas Aplicadas II | 5 | 3 | 7 |
| Matemáticas Aplicadas III | 5 | 3 | 6 |
| Matemáticas Aplicadas IV | 7 | 3 | 7 |
| **Total** | **24** | **12** | **27** |

El paquete incluye 28 Colabs/Entregas que tienen referencias a simuladores; no deben recibir videos individuales. Las carpetas `02_Recursos_digitales/Videos/` tienen catálogos/IDs preparados, pero no contienen todavía los videos reales ni el código Manim. Eso es intencional: deben integrarse desde el segundo ZIP.

### Verificación previa obligatoria

No asumas que el inventario anterior sigue siendo correcto sin inspeccionar los archivos. Primero:

1. Comprueba la integridad del ZIP maestro y de cada ZIP interno.
2. Extrae los paquetes en un área de trabajo y genera un inventario real de archivos.
3. Lee los README, matrices, cronogramas, auditorías, guía de integración Manim, laboratorios, Colabs/Entregas y notebooks relevantes.
4. Verifica las copias estudiantiles y docentes de los simuladores, los nombres, los hashes y los enlaces relativos.
5. Identifica materiales históricos, activos y restringidos. No confundas cuadernos históricos con los actuales.
6. No expongas respuestas, claves, rúbricas internas ni material restringido del paquete docente dentro del repositorio estudiantil.
7. Si los informes internos contradicen los archivos reales, prevalecen los archivos comprobados y debes documentar la discrepancia.

No afirmes que un código se ejecutó, que un sitio compiló o que una simulación se validó si no realizaste la prueba correspondiente.

---

## 3. Revisión exhaustiva del repositorio Manim

Antes de copiar, renombrar o mover nada, estudia el ZIP Manim completo.

Identifica:

- estructura de carpetas y convención de nombres;
- versión de Python y Manim;
- `README`, `requirements.txt`, `pyproject.toml`, `environment.yml`, `manim.cfg` u otros archivos de configuración disponibles;
- escenas, clases y métodos de renderizado;
- assets: imágenes, SVG, audio, datos, fuentes y archivos auxiliares que realmente utilicen las escenas;
- ubicación de renders finales y renders intermedios;
- videos ya finalizados, especialmente el video de integrales;
- dependencias adicionales, plugins, LaTeX/TeX y requisitos del sistema;
- licencias o atribuciones de assets externos, cuando existan.

No sustituyas la tecnología real del proyecto por la tecnología del ZIP de ejemplo. El ejemplo previo de arquitectura no obliga a usar Kokoro ni ninguna herramienta de voz. **El proyecto audiovisual real del usuario usa Manim; adapta la integración a ese repositorio.**

No incluyas entornos virtuales, `venv`, `.venv`, `site-packages`, cachés, archivos temporales, `__pycache__` ni renders intermedios innecesarios dentro de los repositorios de estudiantes. Conserva los archivos fuente y assets de producción relevantes en un área de autoría separada, de acuerdo con el tamaño y la estructura real del proyecto.

Si no encuentras el video de integrales mencionado por el usuario, no inventes cómo luce. Registra que hace falta ese archivo de referencia y solicita únicamente ese recurso adicional.

---

## 4. Cómo elevar los simuladores al máximo nivel

Audita los 24 simuladores uno por uno. No te limites a inspeccionar la captura inicial ni a comprobar que el HTML carga. El objetivo es que sean herramientas educativas excepcionales y rigurosas.

### 4.1 Diseño visual y experiencia de usuario

Cada simulador debe tener, cuando el contenido lo justifique:

- diseño visual consistente entre los cuatro cursos, con identidad propia y acabado profesional;
- jerarquía visual clara: título, propósito, breve contexto, controles, visualización, resultados e interpretación;
- tipografía legible, espaciado correcto, alineación, contraste y uso deliberado del color;
- controles claramente nombrados, con unidades y rangos explicados;
- valores actuales visibles, no solo sliders sin contexto;
- gráficas con ejes, unidades, leyendas, escalas y dominios adecuados;
- paneles de resultados con cifras útiles, redondeo razonable y explicación del significado;
- mensajes de ayuda o preguntas de exploración que conecten el control con la idea matemática;
- estados iniciales pedagógicamente significativos y presets/escenarios cuando aporten valor;
- botones de reinicio y comparación solo cuando sean útiles;
- instrucciones breves y descubribilidad de la interacción: el estudiante debe saber qué modificar y qué observar.

Evita:

- exceso de tarjetas, texto, colores o controles;
- gráficas amontonadas, superpuestas o con escalas engañosas;
- controles que no cambian la visualización o que no afectan a la variable que dicen controlar;
- información matemática escondida detrás de interacciones innecesarias;
- animación constante que distraiga;
- adornos que compitan con la idea central;
- resultados numéricos sin unidades o sin indicar sus supuestos.

La interfaz debe funcionar en celular, tableta y escritorio. Como mínimo revisa 360/390 px, una vista intermedia y escritorio. No debe haber desplazamiento horizontal accidental.

### 4.2 Calidad matemática y científica

Para cada simulador:

1. Identifica el concepto, modelo, ecuaciones, parámetros, dominio, unidades y supuestos.
2. Comprueba que la fórmula implementada corresponde exactamente al modelo explicado.
3. Contrasta las salidas con soluciones analíticas cuando existan y con cálculos de referencia independientes cuando no existan.
4. Comprueba casos conocidos, valores iniciales, mínimos, máximos, parámetros cercanos a cero, matrices singulares, cambios de régimen, fronteras de estabilidad, denominadores nulos y otros casos delicados.
5. Verifica que los gráficos representan el objeto matemático correcto y que las escalas no inducen interpretaciones falsas.
6. Maneja explícitamente los casos no definidos, fuera del dominio, mal condicionados o numéricamente inestables.
7. Evita presentar aproximaciones como resultados exactos.
8. Presenta error, incertidumbre, tolerancia, convergencia, sensibilidad o estabilidad cuando sean parte de la idea que se enseña.
9. Comprueba consistencia dimensional y unidades, cuando aplique.
10. Justifica cualquier simplificación del modelo y la muestra al estudiante.

Presta atención especial a errores conceptuales visuales: por ejemplo, no superponer en el mismo eje magnitudes de unidades distintas sin justificación; no dibujar trayectorias que salen del dominio visible; no unir puntos como si la curva fuera continua cuando no lo es; no clasificar incorrectamente equilibrios, centros, focos o estabilidad; no confundir el gradiente con la dirección de descenso; no mostrar `NaN`, `Infinity` o `undefined`.

### 4.3 Interacción significativa

Cada control debe tener una razón matemática y didáctica. El estudiante debería poder contestar preguntas del tipo:

- ¿Qué ocurre si cambio este parámetro?
- ¿Qué relación se conserva o cambia?
- ¿En qué condiciones el método/modelo funciona o falla?
- ¿Qué significa el resultado en la situación aplicada?
- ¿Cómo cambia la decisión cuando cambia el error, la sensibilidad o una restricción?

Incluye escenarios, comparación de métodos, experimentos o exportación de datos solo cuando mejoren el aprendizaje. No conviertas cada simulador en una calculadora con veinte sliders.

### 4.4 Accesibilidad y calidad técnica

- Etiquetas HTML asociadas a cada input.
- Navegación por teclado y foco visible.
- Contraste adecuado y textos legibles.
- Descripciones accesibles para gráficas y resultados.
- No comunicar significado únicamente mediante color.
- Manejo de estados inválidos y errores sin bloquear toda la página.
- Código modular y legible, sin dependencias externas innecesarias.
- Idealmente, funcionar sin CDNs ni conexión externa, salvo justificación expresa.
- Rendimiento ágil y sin congelamientos.
- No exponer errores en consola ni solicitudes fallidas.

### 4.5 Pruebas de simuladores

Construye una matriz de pruebas por simulador. Como mínimo:

- estado por defecto;
- cada control en valor mínimo, intermedio y máximo;
- combinaciones de controles que puedan provocar casos singulares;
- escenarios preset, si existen;
- casos no válidos y recuperación;
- comprobación matemática de puntos de referencia;
- escritorio y móvil;
- teclado;
- consola, red, errores JavaScript y elementos visibles no finitos.

Automatiza pruebas numéricas siempre que sea posible. Si una prueba no se puede ejecutar, declárala como pendiente con razón concreta. No uses expresiones como “100 % perfecto” o “todo validado” sin evidencia.

---

## 5. Correspondencia entre simuladores, cursos y actividades

Construye o actualiza una matriz por simulador que indique:

- ID único;
- curso y unidad;
- concepto matemático;
- resultado de aprendizaje relacionado;
- propósito didáctico;
- parámetros y controles;
- salidas que debe interpretar el estudiante;
- laboratorio(s) en que se usa;
- Colab/Entrega(s) en que se recomienda;
- preguntas de exploración sugeridas;
- supuestos y límites;
- archivo HTML y ruta relativa;
- pruebas realizadas y estado.

Verifica que ningún simulador esté vinculado solo porque “pertenece al curso”. Debe haber una razón pedagógica concreta. Si falta un simulador para un concepto esencial, propón uno nuevo; si dos simuladores son redundantes, explica cómo diferenciarlos o simplificarlos. No aumentes el número por cumplir una cuota.

---

## 6. Integración audiovisual Manim

### 6.1 Correspondencia de IDs

Usa como clave primaria los IDs de video existentes en los catálogos de los cursos y en `MATRIZ_GENERAL_VIDEOS_SIMULADORES_LABORATORIOS.csv`. Relaciona cada ID con:

- curso y unidad;
- bloque conceptual;
- laboratorio(s) a los que apoya;
- escena/clase Manim que lo genera;
- archivo render final;
- duración;
- resolución y FPS;
- estado: por revisar, renderizado, revisado, aprobado/integrado;
- dependencias o recursos particulares.

No relaciones videos usando únicamente el nombre de una Colab. Un video puede tener varios destinos pedagógicos, y un laboratorio puede tener varios videos cuando haya bloques conceptuales distintos.

### 6.2 Criterio pedagógico de los videos

El video debe enseñar el significado y las conexiones de una idea matemática, no ser una grabación de código ni una sucesión de fórmulas sin contexto.

Usa el video de integrales del usuario como referencia de alcance y estilo si está disponible: presenta el problema de la integral, la transición del caso lineal a curvas, aplicaciones como distancia recorrida, métodos de aproximación (extremos, punto medio, trapecio, Simpson) y lectura de los resultados. No copies literalmente su estructura si el contenido de otra unidad requiere otra narrativa.

Diseña videos por bloques conceptuales con una narrativa como:

1. problema o fenómeno motivador;
2. pregunta matemática;
3. intuición visual;
4. definición/representación matemática necesaria;
5. ejemplos e interpretación;
6. conexión con herramientas o métodos numéricos, cuando corresponda;
7. límites, errores o decisiones relevantes;
8. transición hacia la exploración del simulador o laboratorio.

No es obligatorio que todos tengan la misma duración, pero deben evitar fragmentación artificial y explicaciones excesivamente largas sin estructura.

### 6.3 Inserción en los cursos

- Los videos finales deben quedar alojados o referenciados en `02_Recursos_digitales/Videos/` siguiendo la arquitectura actual.
- Los enlaces/embeds se insertan en los **12 laboratorios**, en el punto didáctico adecuado.
- No añadas video individual a las 28 Colabs/Entregas ni a los notebooks de desarrollo.
- Las Colabs pueden seguir mostrando los simuladores relevantes.
- El catálogo debe incluir título, ID, breve propósito, curso/unidad, laboratorios relacionados, ruta/URL del archivo final, duración, formato y estado.
- Si el sitio MyST requiere sintaxis específica de video, confirma que funciona en el entorno real del proyecto; no inventes una directiva que no esté soportada.
- Conserva copias estudiantiles y docentes coherentes, sin filtrar material restringido.

### 6.4 Qué parte del repositorio Manim conservar

Separa claramente:

1. **Producción:** escenas, scripts, assets fuente, configuración y documentación técnica.
2. **Distribución educativa:** renders finales optimizados y catálogo/metadata que se enlazan desde los cursos.

No metas el entorno virtual ni todos los archivos temporales en los repositorios estudiantiles. Si el usuario desea un solo ZIP maestro, puedes conservar una carpeta de producción Manim dentro del ZIP maestro, pero debe estar claramente separada y no mezclada con los repositorios de estudiantes. Mantén dentro de los paquetes estudiantiles únicamente los videos publicados y los recursos necesarios para utilizarlos.

Optimiza los renders para reproducción fluida y tamaño razonable. No reduzcas resolución o calidad de forma que perjudique las fórmulas, textos y gráficos. Comprueba que el audio, si existe, esté sincronizado y tenga volumen consistente.

---

## 7. Integración en notebooks y sitios

Inspecciona los laboratorios antes de modificarlos. Inserta el recurso de video donde se necesita para preparar o guiar la experiencia. Mantén una secuencia natural, por ejemplo:

- propósito y resultado de aprendizaje;
- preparación conceptual/video;
- exploración del simulador;
- preguntas de predicción/observación;
- trabajo aplicado en notebook;
- interpretación y validación;
- discusión de límites y conclusiones.

No fuerces exactamente el mismo patrón si el laboratorio requiere otro diseño.

Revisa que el simulador pueda abrirse desde el laboratorio o estar claramente enlazado. Evita duplicar código o copiar una simulación dentro del notebook cuando un enlace al recurso independiente sea suficiente.

Comprueba:

- rutas relativas correctas desde cada notebook;
- enlaces de video;
- navegación de MyST;
- archivos estáticos declarados en la configuración;
- que no haya recursos solo accesibles desde la máquina local del autor;
- que estudiantes puedan acceder sin permisos privados;
- que el paquete docente no exponga materiales restringidos a estudiantes.

---

## 8. Reglas de preservación

No hagas cambios silenciosos a:

- contenidos temáticos y secuencia de las unidades;
- resultados de aprendizaje oficiales o rediseñados;
- cronogramas acordados;
- parciales como cierre de unidad;
- ponderaciones del curso;
- Colabs, Jornadas, entregas y proyectos;
- repositorios históricos que deban conservarse;
- respuestas, claves o rúbricas docentes.

Si encuentras una inconsistencia, descríbela con evidencia, clasifícala como error confirmado o recomendación y corrige solo cuando la solución respete las decisiones del usuario. Si el cambio afecta evaluación, cronograma, contenidos o requisitos institucionales, no lo impongas silenciosamente.

---

## 9. Pruebas de aceptación antes de entregar

La tarea no se considera finalizada hasta que exista evidencia de estas verificaciones:

### Integridad y organización

- ZIP maestro abre sin errores.
- Cada ZIP interno abre sin errores.
- Los cuatro cursos tienen paquete estudiantil y docente.
- La estructura interna mantiene nombres comprensibles y homogéneos.
- Los archivos fuente Manim están organizados aparte de los repositorios para estudiantes.

### Simuladores

- Inventario de simuladores únicos y sus copias.
- Hashes de copias estudiantiles/docentes comparados.
- Matriz de pruebas numéricas y de interfaz.
- Pruebas de navegador con capturas de escritorio y móvil.
- Sin errores de consola, solicitudes fallidas o errores visibles.
- Casos límite y no definidos tratados.
- Matemática contrastada con ejemplos de referencia.
- Accesibilidad básica y controles comprobados.

### Videos

- Todos los IDs planificados tienen estado y destino explícito.
- Cada video integrado corresponde a una escena y render reales.
- El archivo final existe, se reproduce y tiene audio/imagen correctos.
- Los 12 laboratorios tienen los videos que realmente les corresponden.
- No hay videos individuales añadidos a las 28 Colabs/Entregas.
- No quedan IDs huérfanos, rutas rotas ni renders que no correspondan al tema.

### Notebooks y sitio

- Notebooks con estructura válida.
- Enlaces relativos válidos.
- Código ejecutado cuando el entorno lo permita; si no, distingue sintaxis, ejecución parcial y ejecución completa.
- Compilación MyST cuando sea posible; si no, informa claramente el bloqueo.
- Navegación, descargas y permisos verificados en la medida que el entorno permita.

### Calidad pedagógica

- Cada video tiene un propósito conceptual claro.
- Cada simulador tiene función didáctica definida.
- Cada laboratorio articula video, simulador y aplicación con sentido.
- Las Colabs no se convierten en una colección de videos redundantes.
- Los procedimientos matemáticos se conservan, pero el énfasis sigue siendo la comprensión y aplicación.

---

## 10. Entrega final obligatoria

Entrega **un solo ZIP maestro**, no cuatro ZIP separados como salida principal. Dentro de él deben quedar:

1. `Matematicas_Aplicadas_I/` (estudiante y docente, conservando la convención real de los paquetes);
2. `Matematicas_Aplicadas_II/`;
3. `Matematicas_Aplicadas_III/`;
4. `Matematicas_Aplicadas_IV/`;
5. videos renderizados ubicados y enlazados desde los repositorios correctos;
6. simuladores finales;
7. una carpeta separada de producción Manim con fuentes/activos seleccionados, si el tamaño y licencia lo permiten;
8. documentación de integración, matrices de videos/simuladores/laboratorios y registro de cambios;
9. auditoría matemática, visual, funcional y técnica;
10. un README principal que explique la estructura y distinga materiales estudiantiles y docentes.

Además, presenta en la respuesta final:

- enlace al único ZIP maestro;
- resumen corto de lo que cambió;
- cantidad real de simuladores y videos integrados;
- pruebas completadas y no completadas;
- incidencias pendientes, si existen;
- pasos concretos para publicar o utilizar el paquete.

No presentes como “definitivo”, “completamente verificado” o “100 % probado” nada que no haya pasado las pruebas correspondientes. Es preferible declarar un límite técnico que entregar una afirmación no sustentada.

---

## 11. Forma de trabajo

Trabaja de manera autónoma con los dos ZIP. No pidas al usuario que vuelva a explicar el contexto que ya está documentado aquí. No hagas preguntas innecesarias ni detengas el trabajo por decisiones menores: adopta la alternativa técnicamente más sólida y registra los supuestos. Si aparece un bloqueo real que impida continuar, realiza primero todo lo posible y luego pide únicamente el archivo o dato imprescindible.

**Prioridad máxima:** calidad matemática y pedagógica; después calidad visual e interacción; después integración y empaquetado. No sacrifiques rigor matemático por espectacularidad gráfica, ni utilidad didáctica por efectos visuales.

El producto final debe sentirse como un entorno de aprendizaje universitario moderno, coherente, sólido y profesional, no como una colección de notebooks y páginas HTML desconectadas.
