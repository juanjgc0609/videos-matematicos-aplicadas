> **Versión editorial corregida v2 · 17 de diciembre de 2026.** Las correcciones se aplicaron sobre los cuadernos nuevos del rediseño v4; los materiales de origen se preservan en el archivo.

# Matemáticas Aplicadas III

**Universidad Icesi**  
Departamento de Ciencias Físicas, Exactas y Energía  
Facultad de Ingeniería, Diseño y Ciencias Aplicadas  
Código de asignatura: 11356 - CFT

## Información general del curso

| Dato | Información |
|---|---:|
| Créditos académicos | **4** |
| Intensidad semanal | **5 horas** |
| Duración | **16 semanas** |
| Horas del semestre | **80 horas** |
| Cuadernos troncales | 11 |
| Material complementario | 1 |
| Unidades | 3 |

## Evaluación del curso

Las **Entregas 1–7** conforman conjuntamente el 30 % del curso y tienen igual peso relativo. Las tres Jornadas presenciales representan el 60 % (20 % cada una) y el proyecto integrador el 10 %. Las Jornadas cierran cada unidad: semana 5 (Jornada 1), semana 11 (Jornada 2) y semana 16 (Jornada 3). U2 comienza en la primera clase de la semana 6 y U3 en la primera clase de la semana 12; sus instrumentos se conservan en el paquete docente restringido.

## Presentación

El curso desarrolla herramientas de álgebra lineal numérica y análisis de datos para formular, analizar y resolver problemas de ingeniería y ciencias. La secuencia parte de sistemas lineales, subespacios y ortogonalidad; continúa con mínimos cuadrados, valores propios y SVD; y culmina con problemas inversos, regularización, optimización numérica y análisis de datos.

## Organización curricular

1. **Unidad 1. Sistemas lineales, subespacios y ortogonalidad:** cuadernos 1–3.
2. **Unidad 2. Mínimos cuadrados, valores propios y SVD:** cuadernos 4–8.
3. **Unidad 3. Problemas inversos, regularización, optimización numérica y análisis de datos:** cuadernos 9–11.
4. **Material complementario:** cálculo vectorial aplicado (integrales de línea y superficie, Green, Stokes y divergencia). Este material se conserva como ampliación y no reemplaza los resultados centrales de la U3 del rediseño v4.

## Evaluación

Las siete Entregas son actividades calificables integradas en el 30 % global de Colab; no añaden un porcentaje por encima de ese componente. Las Jornadas 1–3 valen 20 % cada una y el proyecto integrador 10 %. Los nueve archivos originales se conservan en el histórico, pero no constituyen nueve notas adicionales.


## Arquitectura didáctica y recursos digitales

El curso articula cuatro piezas: **resultados de aprendizaje**, **recursos digitales**, **laboratorios** y **cuadernos/entregas**. La ruta sugerida para los conceptos centrales es video conceptual (una pieza puede reutilizarse en varios cuadernos), exploración del simulador y aplicación en una guía de laboratorio o Colab. El video introduce la idea; el simulador permite experimentar; el estudiante debe explicar y validar sus observaciones.

- [`01_Resultados_de_aprendizaje/`](01_Resultados_de_aprendizaje/README.md): resultados operativos y matriz de evidencias.
- [`02_Recursos_digitales/`](02_Recursos_digitales/README.md): catálogo de videos previstos y simuladores interactivos funcionales. La carpeta de videos queda reservada para la integración posterior del repositorio Manim; esta entrega no incorpora medios audiovisuales.
- [`Laboratorios/`](Laboratorios/README.md): guías con espacio de video, simulador asociado y actividades de aplicación.
- `Notebooks/` y `Entregas/`/`Evaluaciones/`: contenidos y evidencias calificables vigentes.

Los nuevos laboratorios no modifican por sí mismos la ponderación del curso. La evaluación conserva la distribución descrita en el cronograma y el README.

## Uso del repositorio

- `Notebooks/`: once cuadernos troncales en secuencia continua 1–11.
- `Entregas/`: siete actividades consolidadas a partir de las nueve fuentes originales.
- `Proyecto/`: proyecto integrador de problemas inversos y análisis de datos, con hitos y rúbrica.
- `Notebooks/Material_complementario_...`: ampliación de cálculo vectorial aplicado, preservada separadamente.
- `_archivo/`: material de origen e histórico no incluido en la secuencia activa.

**Las Jornadas son instrumentos de evaluación presenciales y no se publican en este repositorio de estudiantes.** Los archivos de Jornada y los instrumentos históricos se distribuyen exclusivamente mediante el paquete docente restringido. No se incluyen claves de solución porque no se localizaron claves oficiales en el material fuente.

## Calendario y entregas

Consulte `DISTRIBUCION_PROPUESTA_16_SEMANAS.md`. La secuencia de entrega sigue el ciclo de explicación, asignación, trabajo y fecha de entrega posterior; las fechas propuestas requieren aprobación docente.

## Entorno computacional

Las dependencias principales están en `requirements.txt`. Los cuadernos incluyen visualizaciones locales y alternativas estáticas; los controles `ipywidgets` se habilitan en Colab/Jupyter cuando la extensión está disponible. Las figuras no dependen de applets GeoGebra remotos.

## Trazabilidad y validación

Consulte `MATRIZ_TRAZABILIDAD_EDITORIAL_APLICADAS_III.md`, `INFORME_AUDITORIA_CORRECCIONES_APLICADAS_III.md`, `VALIDACION_TECNICA.md` y los manifiestos CSV. La compilación institucional MyST/Binder y la comprobación visual final en Google Colab deben realizarse antes del despliegue público.


## Organización de este repositorio de trabajo

La raíz de este curso conserva la arquitectura estudiantil del paquete: `01_Resultados_de_aprendizaje/`, `02_Recursos_digitales/` (incluye `Videos/` y `Simuladores/`), `Laboratorios/`, `Notebooks/`, `Entregas/` o `Evaluaciones/`, `Proyecto/` y `_archivo/` cuando aplica. El material docente está separado en [`Paquete_Docente/`](Paquete_Docente/); contiene recursos e instrumentos de circulación restringida.
Los proyectos audiovisuales de este curso están en [`../../videos/Matematicas_Aplicadas_III/`](../../videos/Matematicas_Aplicadas_III/). La documentación transversal está en [`../../docs/arquitectura_digital_i_iv/`](../../docs/arquitectura_digital_i_iv/).
