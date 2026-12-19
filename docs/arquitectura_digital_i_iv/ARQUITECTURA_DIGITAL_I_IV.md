# Arquitectura didáctica digital — Matemáticas Aplicadas I–IV

## Propósito

El rediseño incorpora dos dimensiones complementarias: **qué se enseña** y **cómo se aprende**. Los cuatro cursos mantienen la progresión temática definida en el rediseño curricular y la acompañan con resultados de aprendizaje, recursos digitales, simuladores, laboratorios y cuadernos de aplicación.

La secuencia no busca convertir cada Colab en una actividad audiovisual. Los videos explican bloques conceptuales amplios y se preparan para los laboratorios; los simuladores apoyan la exploración tanto en laboratorios como en Colabs cuando aportan valor.

## Estructura homogénea de cada repositorio

```text
Curso/
├── 01_Resultados_de_aprendizaje/
│   ├── README.md
│   ├── RESULTADOS_DE_APRENDIZAJE.md
│   └── MATRIZ_RA_CONTENIDOS_RECURSOS.csv
├── 02_Recursos_digitales/
│   ├── README.md
│   ├── Videos/                 # reservada; solo catálogo/IDs hasta integrar Manim
│   │   └── README.md
│   └── Simuladores/            # HTML autocontenidos y ejecutables en navegador
│       └── README.md
├── Laboratorios/               # guías de exploración, aplicación y análisis
├── Notebooks/                  # desarrollo conceptual y ejemplos
├── Entregas/ o Evaluaciones/   # Colabs calificables existentes
├── Proyecto/
└── _archivo/                   # materiales históricos
```

## Secuencia didáctica

**En los laboratorios:**

1. **Situar el problema:** presentar el fenómeno, la pregunta aplicada y lo que se espera observar.
2. **Comprender el bloque conceptual:** consultar uno o varios videos generales que expliquen las ideas que necesita el laboratorio. No se produce un video por Colab ni por cuaderno.
3. **Explorar:** manipular los simuladores asociados y registrar qué cambia, qué permanece y qué patrones aparecen.
4. **Aplicar:** desarrollar la guía, seleccionar y justificar métodos, analizar datos y validar resultados.
5. **Comunicar:** interpretar conclusiones, supuestos, error y límites del modelo.

**En las Colabs/Entregas:**

- Se conserva el planteamiento de la actividad y su desarrollo aplicado.
- Se enlaza el simulador pertinente cuando la exploración interactiva ayuda a comprender, comparar o validar.
- No se inserta un video específico en cada Colab. La explicación audiovisual se concentra en los laboratorios.

## Criterios para los videos

- Los videos se organizan por **bloques conceptuales dentro de las unidades**, no por número de cuaderno.
- Una unidad puede necesitar más de un video cuando contiene ideas amplias que conviene distinguir (por ejemplo, derivación y optimización; integración y EDO separables).
- Una misma pieza puede apoyar varios laboratorios o retomarse en más de una unidad.
- Cada pieza tiene un identificador estable (`VID-MA{curso}-U{unidad}-{número}`), un objetivo y un alcance explícitos.
- El catálogo vigente prevé **27 piezas conceptuales** para los cuatro cursos y las relaciona exclusivamente con los **12 laboratorios**.
- `02_Recursos_digitales/Videos/` permanece reservada: contiene el README/catálogo de IDs, pero no MP4, audio, escenas, scripts ni dependencias. La integración se hará cuando se reciba el repositorio real de Manim. No se adopta Kokoro ni la tecnología del ZIP de ejemplo.

## Criterios para los simuladores

- Cada simulador tiene un objetivo matemático delimitado, controles rotulados, explicación de lectura y resultados interpretables.
- Los controles permiten modificar parámetros relevantes; los gráficos mantienen escalas y etiquetas comprensibles.
- El simulador no sustituye la argumentación del estudiante ni entrega automáticamente la respuesta de la evaluación.
- Los simuladores pueden ser referenciados por laboratorios y Colabs/Entregas. La referencia se incluye solo cuando agrega valor a la actividad.
- Los 24 simuladores actuales son HTML autocontenidos, sin CDNs ni bibliotecas externas.

## Relación con evaluación y contenidos

La arquitectura digital no agrega porcentajes ni convierte las guías de laboratorio en nuevas calificaciones. Se conservan las entregas, Jornadas y proyectos descritos en el rediseño curricular. Los videos y simuladores son apoyos de aprendizaje; los laboratorios pueden servir como guías formativas o incorporarse al componente aplicado únicamente según la modalidad ya prevista y comunicada por el docente.
