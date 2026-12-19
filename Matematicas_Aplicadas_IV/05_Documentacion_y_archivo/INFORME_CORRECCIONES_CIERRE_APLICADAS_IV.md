# Informe de correcciones y cierre técnico-editorial — Matemáticas Aplicadas IV

**Versión de trabajo:** v2 corregida  
**Referencia curricular:** rediseño v4  
**Estado:** correcciones aplicadas; validación local completa; publicación institucional externa pendiente.

## 1. Alcance

Se trabajó sobre los notebooks nuevos del repositorio canónico. Los archivos originales, las diez Entregas fuente, los tres Colabs previos y las versiones anteriores se conservaron en el archivo docente. No se reconstruyó el curso desde los materiales anteriores.

La versión de estudiantes contiene 16 cuadernos de contenido, siete Colabs calificables y un proyecto integrador (24 notebooks). Las tres Jornadas se mantienen separadas en el paquete docente. La estructura de evaluación es: siete Colabs que en conjunto representan 30 %; tres Jornadas que en conjunto representan 60 % (20 % cada una); y un proyecto integrador que representa 10 %. En total son ocho entregas académicas principales (siete Colabs y un proyecto), además de las tres Jornadas presenciales.

## 2. Correcciones de contenido aplicadas

### Cuadernos de contenido

- **C1:** se aclaró que la presentación institucional enlazada es un recurso complementario y que el cuaderno no depende de ese enlace para desarrollar sus contenidos.
- **C3:** se corrigieron erratas y se agregó un puente explícito entre los campos de direcciones escalares y los sistemas de EDO vectoriales.
- **C4:** se precisó el dominio de validez del ejemplo $ty'+y=1$. La forma normal solo puede usarse en intervalos que no contienen $t=0$; la solución general en esos intervalos es $y=1+C/t$.
- **C5:** se reescribieron las implementaciones de Heun y RK4 con validación de `n`, datos finitos, intervalo temporal no degenerado y derivadas escalares finitas. La comparación con Euler reutiliza las rutinas validadas para evitar definiciones duplicadas y divergentes.
- **C8:** los integradores vectoriales Euler y RK4 ahora verifican que el campo devuelva vectores finitos de la dimensión correcta y que los estados calculados permanezcan finitos.
- **C9:** se corrigió la expresión de la solución general para evitar multiplicar accidentalmente el vector de estado por los coeficientes de combinación.
- **C10:** se unificó la notación del coeficiente de amortiguamiento como $\beta$, se corrigieron unidades y se aclaró físicamente que la fuerza viscosa actúa en sentido contrario a la velocidad.
- **C13:** se añadieron los supuestos del modelo de competencia, se distingue la clasificación local de las conclusiones globales y se comprueba el estado de las integraciones numéricas.
- **C14:** el problema rígido ahora usa $y(0)=0$, con solución exacta $y(t)=\cos t-e^{-1000t}$, lo que excita explícitamente el modo rápido. La exploración interactiva compara integradores con la misma condición y referencia exacta. El método de líneas para difusión integra el sistema semidiscreto y compara con la solución continua exacta.
- **C16:** se corrigió una secuencia de control ASCII que dañaba la fórmula LaTeX del modelo de dos compartimentos; ahora la ecuación se representa correctamente.
- **C7 y C11:** se conserva la corrección de la fórmula general de la fila n de un sistema lineal, donde el coeficiente $a_{n2}$ multiplica $x_2$.
- **C11:** se añadió una ilustración local del péndulo y se distinguió el modelo ideal del amortiguado.
- **C12:** se uniformó la notación de perturbaciones y linealización.
- **C15:** se incorporó un experimento SINDy con ruido, suavizado y comparación de la identificación dispersa.

### Evaluaciones Colab

Se consolidaron las diez actividades complementarias originales y los tres Colabs del repositorio previo en siete Colabs nuevos, sin contarlos como notas adicionales. Las siete actividades quedaron secuenciadas de acuerdo con las unidades:

1. EDO lineales de primer orden y modelación.
2. Heun, RK4, error y convergencia.
3. Sistemas lineales, espectro y exponencial matricial.
4. Retratos de fase, Euler vectorial y eventos.
5. Calibración, validación e identificabilidad dinámica.
6. Sistemas no lineales, poblaciones y energía.
7. Lyapunov, bifurcaciones y rigidez.

Se preservaron las diez Entregas fuente y los tres Colabs anteriores en el paquete docente/histórico. Se corrigió también la fórmula LaTeX de dos compartimentos en el Entrega 5, que contenía un carácter de control y no se renderizaba correctamente.

### Jornadas y proyecto

- La Jornada 1 mantiene $y(0)=1$ en las tareas A y B, de acuerdo con las tablas numéricas suministradas; la tarea C usa $y(0)=0$ para excitar el modo rápido y su tabla se contrastó con los resultados reproducidos.
- Las tres Jornadas no aparecen en la tabla de contenidos pública y no forman parte del paquete estudiantil. Se incluyen en el paquete docente restringido.
- La revisión del archivo actual de la Jornada 3 no encontró un ejercicio de Tikhonov. Por tanto, la observación preliminar de auditoría sobre una fórmula de Tikhonov en esa Jornada no se reproduce en el instrumento vigente y no se aplicó una modificación inexistente.
- El proyecto se reorientó hacia un problema aplicado de dos estados con equilibrio, Jacobiana/estabilidad local, calibración o análisis de identificabilidad y validación. La rúbrica prioriza la interpretación y la decisión informada; Runge–Kutta, sistemas forzados y exponencial matricial son herramientas de apoyo, no listas obligatorias de ejercicios. El proyecto se entrega en semana 15, separado de Jornada 3.

## 3. Calendario y ponderación

El cronograma final contempla 16 semanas y el ciclo de cada Colab: asignación, trabajo guiado en sesiones posteriores y entrega en la semana de cierre. Las Jornadas quedan en las semanas **5, 11 y 16**: U1 se desarrolla en semanas 1–4 y cierra con Jornada 1; la primera clase posterior, semana 6, inicia U2. U2 se desarrolla en semanas 6–10 y cierra con Jornada 2; la primera clase posterior, semana 12, inicia U3. U3 se desarrolla en semanas 12–15 y cierra con Jornada 3 en semana 16. La propuesta de fechas requiere confirmación del docente y coordinación.

| Componente | Número | Ponderación |
|---|---:|---:|
| Colabs | 7 | 30 % en conjunto |
| Jornadas | 3 | 60 % en conjunto; 20 % cada una |
| Proyecto integrador | 1 | 10 % |
| **Total académico** | **8 entregas + 3 Jornadas** | **100 %** |

## 4. Validación técnica

El informe técnico anterior del repositorio conserva los resultados de una ejecución local realizada en una versión previa del paquete. **No se repitió la ejecución completa de todos los notebooks después de este cierre editorial**, por lo que dichos resultados no deben interpretarse como una certificación de ejecución de esta versión final.

En la verificación estática global de los ocho paquetes de esta entrega:

- **154 notebooks activos** pasaron validación estructural `nbformat`.
- **574 celdas Python** se comprobaron sintácticamente, sin errores.
- Una celda que contiene sintaxis mágica de IPython se omitió de la comprobación estática.
- Los notebooks históricos se conservaron aparte; los paquetes no archivados se mantuvieron separados por curso y por público.

No se ejecutaron todas las celdas, no se descargaron datasets externos y no se compiló MyST/Jupyter Book. Tampoco se certificó el renderizado de widgets en Google Colab/Binder. La validación es estructural y sintáctica, no una certificación de ejecución o publicación.

## 5. Distribución de los paquetes

- **Paquete estudiantil:** README, 16 cuadernos, siete Colabs, proyecto, documentación pública, requisitos y recursos locales. No incluye `Jornadas/`, `_archivo/`, claves docentes ni las fuentes históricas.
- **Paquete docente restringido:** incluye las tres Jornadas actuales, las claves docentes, el archivo fuente completo, las diez Entregas originales, los tres Colabs anteriores y versiones históricas para trazabilidad.

## 6. Pendientes externos

1. Compilar el libro con MyST/Jupyter Book en el entorno institucional.
2. Probar los widgets visualmente en Google Colab y Binder.
3. Confirmar con el docente las fechas exactas del cronograma de 16 semanas.

La versión queda preparada como cierre técnico-editorial, pendiente de esas tres comprobaciones externas y de la aprobación académica final.
