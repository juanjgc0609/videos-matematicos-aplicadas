# Estado de trabajo: Matemáticas Aplicadas I–IV

**Actualizado:** 2026-12-20
**Base:** rama `master`; auditoría editorial y funcional en curso.

## Fase actual: Aplicadas III y IV

Se realizó una revisión extensa de navegación, secuencia por unidad, títulos de archivo y H1, calendarios, bibliografía, notebooks activos, entregas, créditos, simuladores y referencias matemáticas.

- Las entregas 5–7 de III y IV tienen nombres, títulos y orden de prerrequisitos sincronizados con los índices y menús MyST. Las páginas de unidad intercalan cuadernos y entregas en el orden de aprendizaje.
- Los calendarios III/IV usan el componente visual con columnas Clase 1 y Clase 2 y trabajo académico, coherente con Aplicadas II.
- Las bibliografías mapean los títulos activos; se retiró la nota editorial de rediseño de III y se corrigió la correspondencia de IV. En III, el Cuaderno 12 de cálculo vectorial forma parte activa de U3 y la Entrega 7 ahora lo evalúa junto con PCA.
- Se eliminaron logos y encabezados repetidos del cuerpo de notebooks y notas de integración editorial de las entregas. El crédito visible queda para el editor académico Aníbal Sosa.
- Se repararon separadores de fila en fórmulas matriciales de seis cuadernos. La Entrega 7 de III se ejecutó y guardó con comparación numérica y una figura de campo, curva orientada y flujo.
- El simulador del Cuaderno 6 de III explora la imagen geométrica del círculo bajo una matriz simétrica. El del Cuaderno 13 de IV compara el péndulo no lineal con su linealización y permite variar el amortiguamiento y las condiciones iniciales.

## Validación

- `audit_structure.py`: 102 notebooks activos; 0 errores y 0 avisos.
- 56 scripts JavaScript inline de III/IV pasan `node --check`.
- Builds MyST sin errores: III (31 páginas) e IV (35 páginas).
- Los notebooks activos de contenido en III (65 celdas de código) y IV (48) conservan salidas; no hay errores de ejecución. Celdas vacías de respuesta en instrumentos de evaluación permanecen para el estudiante.
- Enlaces internos a simuladores resuelven y cada simulador enlazado en los índices pertenece a un único cuaderno.

## Pendiente de revisión

## Publicación

La revisión se publicó en GitHub Pages. Aplicadas III: https://juanjgc0609.github.io/videos-matematicos-aplicadas/Matematicas_Aplicadas_III/  
Aplicadas IV: https://juanjgc0609.github.io/videos-matematicos-aplicadas/Matematicas_Aplicadas_IV/  

El workflow de GitHub Pages completó correctamente el build y despliegue del commit de la auditoría. Después de la revisión del usuario, realizar la pasada global de I–IV y retomar la producción audiovisual cuando corresponda.
