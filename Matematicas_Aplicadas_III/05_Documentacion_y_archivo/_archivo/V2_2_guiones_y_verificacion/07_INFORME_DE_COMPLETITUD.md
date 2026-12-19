# Informe de completitud — Matemáticas Aplicadas III, guiones V2.2

## Distribución conservada
La biblia desarrolla siete guiones: **U1:2, U2:2, U3:3**. Se conserva el ID `VID-MAIII-U2-02` que estaba explicitado en RA4 aunque faltaba en el catálogo antiguo; no se añadió un video fuera de la estructura acordada. Ver `00_DECISION_CATALOGO_Y_DISTRIBUCION.md`.

## Guiones y documentación
- 7 guiones completos V014–V020, 8 escenas cada uno.
- 7 storyboards de 8 filas cada uno, con 12 columnas de dirección.
- 7 fichas, conceptos visuales, fuentes/alcance y modelos/verificación.
- Catálogo, matriz de trazabilidad, dirección editorial, referencias, discrepancias y registro de correcciones.
- Scripts reproducibles para los ejemplos principales y para las adiciones V016/V018.

## Corrección de Cuaderno 4 y V016
La discrepancia texto/código del Cuaderno 4 quedó corregida en la copia activa del repositorio estudiantil. El texto y las celdas de cálculo utilizan ahora `b=[2,-1,2]`, con `A=[[1,1],[1,0],[1,-1]]`. Se ejecutó íntegramente el notebook corregido (12 celdas) con `nbclient`, sin errores. Los resultados son `x̂=[1,0]`, `p=[1,1,1]`, `r=b−p=[1,-2,1]`, `Aᵀr≈0` (solo redondeo de máquina), `||r||=√6` y `RSS=6`. V016 usa el mismo ejemplo canónico. La vista 2D del ajuste, la proyección en R³ y las curvas de nivel en el espacio de parámetros se explican por separado.

El experimento de validación del Cuaderno 5 es un bloque diferente: 80 observaciones sintéticas de `sin(1.4x)+ruido`, semilla 77, partición `random_state=12`, polinomios de grado 1, 3 y 8. El guion y la verificación lo identifican expresamente como sintético y no lo mezclan con el ejemplo geométrico del Cuaderno 4.

## Verificación
- [x] 7 IDs, 7 guiones y distribución 2+2+3.
- [x] 56 escenas con 56 filas de storyboard.
- [x] 12 columnas de storyboard con ancla, acción, zona segura, retención y comprobación de fidelidad.
- [x] 39 aserciones principales y adiciones matemáticas ejecutadas sin error.
- [x] Propiedad de proyección mínima del Cuaderno 4/V016 y reproducción de la curva L V018 verificadas.
- [x] Notebook corregido Cuaderno 4 ejecutado completo: 12/12 celdas, sin error.
- [x] Manifiesto SHA-256 regenerado y comprobado en el paquete final.

## Límites explícitos
No se ejecutaron íntegramente los otros notebooks del curso ni se compiló el sitio MyST. Los laboratorios activos contienen secciones `TODO`; no se atribuyen resultados o datasets que no existan. La publicación institucional final de los cambios de catálogo/RA requiere coordinación y no forma parte de la entrega de guiones.

## Producción audiovisual
Esta entrega contiene guiones y documentación escrita únicamente. No se grabaron voces, no se produjeron animaciones, animatics, escenas Manim/Blender ni renders. Tampoco se reconstruyeron los ZIP completos de estudiante/docente: los cursos originales permanecen separados; se entrega la línea de guiones y el notebook corregido de forma independiente.
