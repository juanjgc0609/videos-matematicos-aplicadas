> **Actualización de la versión activa:** esta nota consolida la estructura de entregas que se presenta en el sitio del curso. Las siete Entregas activas conforman el 30 % del curso con igual peso relativo; las tres Jornadas suman 60 % y el proyecto 10 %. Cualquier referencia más abajo a que las Entregas son formativas o no calificables describe una configuración anterior y queda sustituida por esta actualización. El syllabus vigente y el gradebook deben confirmar formalmente la distribución. Las celdas de las siete entregas se ejecutaron en la versión activa; el resumen técnico está en `VALIDACION_TECNICA.md`.

# Informe de consolidación de Entregas — Matemáticas Aplicadas II

## Decisión editorial

Se redujo la secuencia activa de once a siete entregas mediante cuatro fusiones temáticas. No se eliminaron notebooks fuente: las once versiones activas de la versión editorial 3 están preservadas byte por byte en `_archivo/Entregas_version_3_pre_consolidacion/`; también se conserva el archivo editorial original anterior.

## Mapa de consolidación

| Entrega activa | Fuentes fusionadas | Contenidos |
|---:|---|---|
| 1 | 1 + 2 | Vectores y normas, datos, covarianza/correlación, estandarización, matrices, composición, determinantes, invertibilidad y sensibilidad. |
| 2 | 4 | Métodos iterativos de sistemas lineales, residuo, criterios de convergencia y cadenas de Markov. |
| 3 | 3 | Funciones escalares y vectoriales, dominios, superficies, curvas de nivel, continuidad y trayectorias. |
| 4 | 5 + 6 | Derivadas parciales, gradiente, derivadas direccionales, plano tangente, diferenciabilidad, Jacobiano, regla de la cadena, Hessiano y Taylor. |
| 5 | 7 + 8 | Clasificación de puntos críticos, restricciones, descenso del gradiente, Newton multivariable, sensibilidad al punto inicial, BFGS y Armijo. |
| 6 | 9 + 10 | Fubini, regiones generales, integración doble y su error numérico, coordenadas polares/cilíndricas/esféricas y determinantes Jacobianos. |
| 7 | 11 | Integrales triples, Monte Carlo, error estándar y cuasi-Monte Carlo. |

## Qué se conservó

- Los datos y celdas de exploración originales.
- Las 33 consignas originales (tres problemas por fuente).
- Las 44 celdas de código de partida, repartidas en los siete notebooks nuevos.
- Las referencias bibliográficas y lecturas orientadas de los once notebooks fuente.
- Los once notebooks fuente archivados.

En los notebooks fusionados, las actividades originales se mantienen como bloques A y B, con numeración continua de problemas. Se entrega un solo cuaderno por actividad consolidada.

## Validación ejecutable

Los siete notebooks consolidados pasan validación nbformat v4 y se ejecutaron en kernels limpios de Python. Resultado: 7/7 PASS, 44 celdas de código ejecutadas, cero excepciones. El YAML MyST se validó sintácticamente; las 21 rutas declaradas existen y el índice público no contiene rutas de Jornadas.

## Evaluación oficial

**Esquema operativo de la versión final:** las siete Entregas integradoras conforman conjuntamente el 30 % de la nota y tienen igual peso relativo; las tres Jornadas representan el 60 % (20 % cada una) y el proyecto el 10 %. No se asigna un 10 % a cada Entrega. La documentación de trazabilidad heredada conserva referencias a un esquema anterior; el PDF del syllabus no está incluido en el ZIP recibido y la coordinación debe confirmar que la versión institucional vigente y el gradebook se actualicen para reflejar esta organización.

## Material restringido

Los instrumentos de las tres Jornadas y sus versiones históricas fueron excluidos del paquete de estudiantes y reunidos en un ZIP docente restringido. No se encontraron claves de solución de Matemáticas Aplicadas II en el paquete fuente; por tanto, no se afirma que el ZIP docente las contenga.

## Pendiente de certificación

El sitio de Aplicadas II compila localmente con MyST. No se certifica aquí el renderizado visual de cada notebook en Google Colab.


**Ajuste de numeración de la secuencia activa:** después de ordenar los cuadernos por el flujo de la nueva Unidad 1 (vectores/matrices → sistemas/covarianza/Markov → funciones multivariables), las actividades consolidadas de sistemas y funciones también se numeraron como Entregas 2 y 3, respectivamente. El contenido de ambas actividades se mantuvo; las fuentes editoriales originales siguen identificadas por su número anterior en el archivo histórico.
