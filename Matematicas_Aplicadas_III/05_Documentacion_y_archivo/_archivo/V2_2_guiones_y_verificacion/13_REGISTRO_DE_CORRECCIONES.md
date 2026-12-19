# Registro de correcciones V2 — Aplicadas III

- V014: etiquetados como experimentos separados el esquema conceptual, el ejemplo 3×3 del Cuaderno 1 y la matriz de Hilbert 12; no se sugiere continuidad ficticia.
- V015: cuatro subespacios se introducen mediante preguntas, con dominio/codominio separados; QR explicita Q ortonormal y R triangular, con matiz de estabilidad.
- V016: la geometría de mínimos cuadrados se desarrolla en R³. La matriz 3×2 genera un plano en el espacio de observaciones; b se proyecta en p, r=b−p es perpendicular, se da normal, coordenadas, norma y Aᵀr=0. Se separa el gráfico x-y de la representación vectorial en R³.
- V017: se incorporan cociente de Rayleigh e iteración inversa con desplazamiento; se distingue QR diagonal en caso simétrico de Schur real general.
- V018: se añade curva L de nueve puntos generada por script desde A=diag(1,0.01), L=I, b=[1,0.015]. Se declara cálculo editorial, no output original del Cuaderno 9.
- V019: Entrega 7→Entrega 6; se retira PCA como simulador; se identifican Experimento A (5 puntos) y B (35 puntos) en voz, fichas y storyboard; transición explícita desde V016.
- V020: se anuncia cambio al segundo dataset 240×4 y se incluye cautela χ²/Mahalanobis en voz.
- Catálogo/RA/L3: se sincronizan U2-02, U3-03, vínculo transversal RA4–L3 y preparación transversal de V017.
- Cuaderno 10 activo: enlace a PCA corregido; se indica que no hay simulador específico GN/LM. Archivos históricos `_archivo/` no se alteran.
- Duraciones: encabezados y fichas actualizados con recuento narrativo y misma convención 145 ppm + 7 % pausas; no se confunden con runtime final.

- V016: se añade la distinción explícita entre el gráfico x-y y el espacio de observaciones R³, y se explica por qué una matriz 3×2 de rango 2 produce un plano propio; se contrasta con 2×2 invertible/singular.
- V017: se precisa el ámbito simétrico del cociente de Rayleigh y la condición del desplazamiento para la iteración inversa.
- V019: se aclara que `least_squares(method='lm')` solo admite pérdida lineal; Huber requiere una ruta compatible como `trf`/`dogbox`.
- Fichas/conceptos visuales de V019/V020 sincronizados con sus dos experimentos independientes.
- Se recalcularon todos los conteos de palabras y estimaciones de locución después de los últimos cambios.

- V019, consistencia final: se corrigió también el encabezado del guion para eliminar la asociación residual a PCA/Entrega 7; se alineó el primer ancla de storyboard con las cinco observaciones reales; se eliminó una repetición en la idea visual rectora. La ficha y `fuentes_y_alcance.md` ya identifican Entrega 6 y la ausencia de simulador específico GN/LM.
- V017, consistencia final: la ficha refleja el uso transversal opcional del Laboratorio 3, sin mover el episodio de U2 ni añadir evaluación.
- Se recalcularon los conteos de locución directamente desde los bloques narrados de los siete guiones y se sincronizaron encabezados, fichas e informe de duraciones.

- V016: se añadió la demostración del mínimo geométrico mediante una esfera centrada en b que se contrae hasta tocar C(A) en p; `||r||²` se identifica con la RSS. En otro sistema de ejes se muestran curvas de nivel de `φ(θ)` y su gradiente nulo en θ̂.
- V019: el encabezado, el ancla del storyboard y la idea visual se sincronizaron con Experimento A (cinco observaciones) y Entrega 6; el simulador PCA queda únicamente en V020. La condición local del Jacobiano se describe sin exagerar la falta de identificabilidad.


## Corrección de fuente y sincronización V2.2
- Cuaderno 4: se adoptó el vector declarado en el desarrollo `b=[2,-1,2]` y se corrigieron sus celdas de código, la convención del residuo y la visualización. El notebook corregido se ejecutó completo (12 celdas).
- V016: se reemplazó el ejemplo anterior por el ejemplo canónico compartido con Cuaderno 4; se verifican `x̂=[1,0]`, `p=[1,1,1]`, `r=[1,-2,1]`, `Aᵀr≈0` y `RSS=6`.
- Se separó el ejemplo geométrico del Cuaderno 4 de la validación predictiva del Cuaderno 5. Se corrigió el nombre exacto del notebook del Cuaderno 5 en las fuentes de V016.
- Verificadores: `verificar_calculos.py`, `verificar_adiciones_v2.py`, `verificar_v016_cuaderno4_v22.py` y `verificar_paquete_v2.py` actualizados para los datos canónicos.
