# Resolución de hallazgos de auditoría — Matemáticas Aplicadas III (V014–V020)

## Corrección de la discrepancia de Cuaderno 4 y sincronización con V016

El Cuaderno 4 declaraba en su desarrollo el vector observado `b=[2,-1,2]`, pero dos celdas de cálculo empleaban `b=[2,-1,0]`. Se adoptó el vector declarado en el desarrollo como valor canónico y se corrigieron todas las celdas de cálculo, explicaciones y visualizaciones activas del notebook. No se cambió el ejemplo por uno nuevo ni se alteró la matriz de diseño.

Con

`A=[[1,1],[1,0],[1,-1]]`, `b=[2,-1,2]`,

la solución de mínimos cuadrados es `x_hat=[1,0]`; la proyección es `p=A x_hat=[1,1,1]`; y el residuo se define consistentemente como `r=b-p=[1,-2,1]`. Se verifica `A.T @ r≈[0,0]` (la primera componente calculada es `−4.44e−16` por redondeo), `||r||²=RSS=6`, `rank(A)=2` y `dim C(A)=2`. El espacio columna es un plano que pasa por el origen en el espacio de observaciones `R³`; el residuo es normal a ese plano. La salida del notebook muestra también que QR y `numpy.linalg.lstsq` dan la misma proyección, con diferencia de soluciones del orden de `2.22e−16`.

La visualización separa tres espacios que no deben confundirse: (1) el plano de datos `(x,y)` y sus residuos verticales; (2) el espacio de observaciones `R³`, con `b`, el plano `C(A)`, `p` y `r`; y (3) el espacio de parámetros, con las curvas de nivel de la función objetivo. El encuadre 3D se ajustó para que el plano y los vectores sean distinguibles.

V016 utiliza exactamente el mismo ejemplo canónico del Cuaderno 4. El experimento de ajuste y validación del Cuaderno 5 sigue separado y conserva sus datos sintéticos, semilla y partición originales; no se mezclan como si fueran una única fuente de datos.

## Ejecución efectuada

El notebook activo de Cuaderno 4 se ejecutó de principio a fin con `nbclient`: 12 celdas procesadas, 4 celdas de código ejecutadas, sin excepción. Resultados impresos: `x_hat=[1,0]`, `p=[1,1,1]`, `r=[1,-2,1]`, `A.T@r=[−4.44e−16,0]`, `||r||₂=sqrt(6)`, `RSS=6`. El notebook espejo de la copia de trabajo del repositorio estudiantil se sincronizó y su hash coincide.

## Otros hallazgos de la auditoría

- V014: se distinguen el ejemplo conceptual de sensores, PLU y Hilbert 12; no se mezclan residuo, error hacia delante y condicionamiento.
- V015: se hacen explícitos los cuatro subespacios y se distinguen Gram–Schmidt clásico, MGS con reortogonalización y Householder.
- V017: se incorporan cociente de Rayleigh e iteración inversa con desplazamiento; se limita la diagonalización por QR a los supuestos correspondientes y se menciona Schur real para matrices generales.
- V018: la curva L se genera mediante un script reproducible y nueve valores de regularización; se marca como ejemplo editorial separado, no como salida del cuaderno.
- V019: se asocia a Entrega 6; PCA/Entrega 7 queda en V020. Los experimentos A y B, el uso de SciPy y el nivel de identificabilidad se describen sin sobreinterpretación.
- V020: se separan los conjuntos de datos 180×2 y 240×4 y se explicita el carácter aproximado del umbral chi-cuadrado para Mahalanobis.
- Catálogo y RA: se documenta la discrepancia original del ID V017 y la sincronización de las copias de trabajo, sin afirmar publicación institucional.

## Límites que se mantienen

- Los laboratorios existentes conservan plantillas y secciones TODO; no se inventan actividades ni resultados.
- No se ejecutaron íntegramente los once notebooks restantes ni se compiló MyST.
- La publicación institucional definitiva requiere aprobación de coordinación y no forma parte de esta edición.
- No se grabaron voces ni se produjeron animaciones, animatics o renders. Esta entrega corresponde a guiones y documentos escritos.
