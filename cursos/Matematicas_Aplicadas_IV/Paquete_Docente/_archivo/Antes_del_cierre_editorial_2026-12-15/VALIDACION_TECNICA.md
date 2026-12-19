# Informe de validación técnica — Matemáticas Aplicadas IV

## Inventario validado

- Cuadernos de contenido: **16**.
- Entregas Colab: **10**.
- Jornadas escritas: **3**.
- Proyecto integrador: **1**.
- Notebooks estructuralmente válidos con `nbformat`: **30**.
- Secciones bibliográficas presentes: **30/30**.
- Rutas MyST verificadas: **32; faltantes: 0**.
- `ipywidgets` se declara en `requirements.txt`; los cuadernos con controles incluyen alternativa estática.
- Copias originales disponibles para Notebooks, Entregas, Jornadas y Proyecto en `_archivo/Antes_de_reescritura_editorial_2/`.

## Ejecución de cuadernos

Validación con `jupyter nbconvert --execute` en procesos/kernels independientes:

- Cuadernos de contenido: **16/16 aprobados**.
- Entregas: **10/10 aprobadas**.
- Proyecto integrador: **1/1 aprobado**.
- Jornadas: **3/3 revisadas estructuralmente**. Son exámenes individuales escritos de dos horas, sin computador ni celdas ejecutables, con 50 puntos distribuidos en tareas de 15, 15 y 20.

## Correcciones relevantes de las Jornadas

- Primera Jornada: el ejemplo de Euler para $z=-1$ ahora se interpreta correctamente como estable en el sentido lineal, aunque inexacto; la tabla de rigidez distingue pasos internos aceptados y error máximo medido en una malla común de salida.
- Segunda Jornada: se conserva la lectura espectral y la estabilidad de Euler explícito, con los factores $R=0$ para $h=0.05$ y $R=-2$ para $h=0.15$.
- Tercera Jornada: se conserva el modelo logístico unidimensional como referencia y se incorpora un sistema bidimensional de competencia para evaluar equilibrios, Jacobiana y estabilidad local.
- Se preparó un paquete independiente de claves docentes; no se incorpora al repositorio estudiantil.

## Límites de la validación

La ejecución de notebooks se comprobó localmente con kernels independientes y las rutas MyST se verificaron contra el sistema de archivos. No se certificó una compilación completa del sitio con el pipeline remoto de GitHub Pages/Binder ni una publicación institucional; eso requiere el entorno y las credenciales del repositorio de destino. Los controles interactivos se entregan con `ipywidgets` declarado, pero la visualización en vivo debe comprobarse también en el Binder/Colab institucional.
