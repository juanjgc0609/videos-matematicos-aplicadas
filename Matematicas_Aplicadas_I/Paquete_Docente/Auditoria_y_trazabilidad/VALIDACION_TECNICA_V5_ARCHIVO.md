# Validación técnica final — Matemáticas Aplicadas I

**Fecha de cierre de esta pasada:** 16 de diciembre de 2026  
**Repositorio:** `Matematicas-Aplicadas-I_auditoria_editorial_segunda_pasada_2026-12-16.zip` (ZIP canónico proporcionado por el usuario)  
**Alcance:** exclusivamente Matemáticas Aplicadas I.

## Dictamen técnico

La copia de trabajo final pasa las comprobaciones estructurales y de ejecución local indicadas abajo. No se declara compilación MyST de producción ni certificación visual en Google Colab: las herramientas correspondientes no están instaladas/disponibles en el entorno de esta ejecución.

## Inventario académico de entregas

La versión 5 contiene **siete entregas calificables**, numeradas continuamente de Entrega 1 a Entrega 7 y reunidas en `Entregas/`. Comparten por partes iguales el 30 % total del curso. Las tres Jornadas conservan el 60 % total y el componente aplicado es 10 % como proyecto/laboratorios según modalidad. La diferencia entre la organización v5 y la tabla del PDF de syllabus está registrada en la rectificación v5; debe formalizarse en el documento/gradebook institucional antes de publicación definitiva.

## Inventario ejecutado

| Indicador | Resultado |
|---|---:|
| Notebooks activos incluidos en el conjunto de auditoría | **33** |
| Notebooks con código | **29/29 PASS** |
| Notebooks documentales sin código | **4** (Cuaderno 1 y las tres Jornadas) |
| Celdas totales | **640** |
| Celdas de código | **200** |
| Notebooks nbformat válidos | **33/33** |
| IDs de celda ausentes | **0** |
| IDs de celda duplicados | **0** |
| Errores de sintaxis Python | **0** |
| Rutas declaradas en `myst.yml` de la versión auditada original | **45**, sin rutas inexistentes |
| Enlaces a recursos relativos revisados en notebooks activos | **0 rotos** |
| Iframes/applet GeoGebra remotos en notebooks activos | **0** |
| Logos remotos heredados en notebooks activos | **0** |
| Archivos de `_archivo/` byte por byte preservados | **26/26** |
| Archivos de claves docentes dentro del repositorio estudiantil | **0** |

La relación individual por archivo, número de celdas y nota editorial está en `MANIFIESTO_AUDITORIA_APLICADAS_I.csv`.

## Ejecución local

Se ejecutaron los 29 notebooks con celdas de código en kernels limpios mediante `nbclient`, sobre Python **3.13.5**. Las tres Jornadas y el Cuaderno 1 son documentos sin celdas de código y fueron revisados como documentos, no como ejecuciones fallidas.

Hubo incidencias transitorias de limpieza del kernel en la corrida agrupada de los cuadernos 11 y 19. Ambos se repitieron individualmente y pasaron. Después de las correcciones, la prueba aislada final de C18 también pasó. Los demás resultados se consolidaron a partir de las corridas limpias registradas por notebook y lote.

La ejecución usó los fallbacks estáticos cuando el notebook detecta que `ipywidgets` no está instalado. Es una prueba útil de reproducibilidad del contenido, pero **no prueba** la aparición y respuesta de los controles interactivos en el navegador de Google Colab.

## Dependencias y entorno

En el entorno de prueba estaban disponibles NumPy, pandas, Matplotlib, SciPy, SymPy, IPython, nbformat y nbclient. `ipywidgets` no estaba instalado, aunque está declarado en `requirements.txt` como `ipywidgets>=8.1`.

No estaban instalados `mystmd`, `jupyter-book`, `sphinx` ni `myst_parser`. Por ello:

- se comprobó sintácticamente `myst.yml` y se verificaron las **46 rutas** del índice contra el sistema de archivos;
- se comprobaron los logos y recursos relativos locales;
- **no** se ejecutó una compilación real del libro MyST/Jupyter Book;
- **no** se probó publicación Binder/GitHub Pages.

## Recursos externos y portabilidad

En los 33 notebooks activos:

- los applets GeoGebra en iframe revisados fueron sustituidos por visualizaciones Matplotlib locales equivalentes, para que el material no dependa de esos iframes;
- el logo remoto fue reemplazado por `../ICESI_logo.png`, y se verificó que la ruta exista desde cada carpeta activa;
- el tema y el logo del sitio MyST apuntan a recursos existentes en `_static/`.

Esto reduce dependencias externas, pero no implica que todos los enlaces de lectura externos sean permanentes ni que el acceso de red esté garantizado.

## Comprobaciones de integridad

- ZIP canónico: `testzip()` sin errores CRC.
- Carpeta `_archivo/`: los 26 archivos coinciden byte por byte con el ZIP canónico.
- Claves docentes: se mantienen fuera del árbol del repositorio de estudiantes y se distribuyen en un ZIP separado.
- Los notebooks activos son válidos con `nbformat`; no hay IDs faltantes o duplicados.

## Pendientes no cubiertos por la prueba local

1. Abrir el curso en **Google Colab real** y revisar widgets, MathJax, figuras, descargas y comportamiento visual en navegador.
2. Instalar las dependencias declaradas y ejecutar una **compilación MyST/Jupyter Book** real, revisando warnings y enlaces generados.
3. Probar Binder/GitHub Pages y el flujo de publicación configurado por la institución.
4. Obtener aprobación docente/institucional de las actividades equivalentes, la carga temporal y las claves de evaluación.

**Interpretación:** el estado 29/29 PASS corresponde a ejecución local del conjunto de auditoría previo; la reestructuración v5 de las entregas cambia rutas/nombres y rúbricas, no celdas de código. No equivale a certificación visual de Google Colab ni a compilación del sitio MyST.
