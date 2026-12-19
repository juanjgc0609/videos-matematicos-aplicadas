# Resolución de hallazgos de la auditoría — Matemáticas Aplicadas III (V014–V020)

Esta nota acompaña la revisión final de guiones. Cada observación de la auditoría fue contrastada con los documentos y notebooks activos del curso; se conserva la diferencia entre corrección del guion, corrección de trazabilidad y limitación no resuelta en el material curricular.

| Episodio/área | Hallazgo | Resolución en esta versión | Estado |
|---|---|---|---|
| V014 | Saltos entre esquema de sensores, ejemplo PLU 3×3 y Hilbert 12 podían parecer un único modelo | Se rotularon dos cambios de experimento; se separan el esquema conceptual, el ejemplo del Cuaderno 1 y Hilbert 12. Se mantienen residuo, error hacia delante y condición como diagnósticos distintos. | Corregido |
| V015 | Cuatro subespacios aparecían demasiado juntos; QR necesitaba distinguir Q y R y las variantes de construcción | Se introducen cuatro preguntas, dominios/codominios separados, bases y dimensiones; Q se explica como ortonormal y R como triangular superior. Se diferencian Gram–Schmidt clásico, MGS con reortogonalización y Householder. | Corregido |
| V016 | La proyección de mínimos cuadrados estaba presente, pero faltaba una demostración espacial completa | Se añadieron dos representaciones del mismo ajuste: nube en x-y y vector en R³. Se construyen A (3×2), C(A), b, p, r y el vector normal. Una esfera centrada en b se contrae hasta tocar el plano en p, mostrando que p minimiza la distancia y que ||r||² coincide con la suma de residuos cuadrados. Luego se demuestra Aᵀr=0, se visualizan curvas de nivel del costo en el espacio de parámetros y se deriva ∇φ=0 antes de las ecuaciones normales. Se explica por qué una 2×2 invertible llena R². | Corregido y ampliado |
| V017 | El Cuaderno 8 incluye cociente de Rayleigh e iteración inversa con desplazamiento; QR no debe prometer diagonalización general | Se incorporaron ambos métodos; se aclara que Rayleigh se usa en el ejemplo simétrico, que el desplazamiento no debe hacer singular el sistema y que QR diagonal se ilustra en simétricas; para matrices reales generales se menciona Schur real con bloques 2×2. | Corregido |
| V018 | La curva L no estaba generada por los datos incluidos | Se creó un ejemplo editorial separado, un CSV reproducible de nueve valores λ y un script que genera la curva. Se declara que no es salida original del Cuaderno 9 y que el codo es orientativo, no regla universal. | Corregido |
| V019 | Entrega incorrecta y simulador PCA asociado a ajuste no lineal; experimentos A/B podían mezclarse; faltaba precisión de compatibilidad SciPy | Se corrigió la asociación a Entrega 6; PCA/Entrega 7 queda en V020. Se declaró que no existe simulador específico GN/LM en la ficha, el encabezado, las fuentes y el storyboard. Experimento A (5 puntos) y B (35 puntos) quedan identificados en voz, storyboard, fichas y verificación. La condición local del Jacobiano (≈20.9) se interpreta como sensibilidad desigual moderada, no como no-identificabilidad severa. Se precisa que `lm` solo admite `loss='linear'`; Huber requiere `trf`/`dogbox`. | Corregido |
| V020 | Dos datasets independientes podían confundirse; la aproximación χ² de Mahalanobis necesitaba condición | Se declara el corte entre A (180×2) y B (240×4), con estadísticas y particiones separadas. Se explicita que el umbral χ² es aproximado bajo normalidad multivariada y estimación fiable de covarianza. | Corregido |
| Catálogo/RA | `VID-MAIII-U2-02` existía en RA4 pero faltaba en catálogo; RA5 omitía `VID-MAIII-U3-03` | Se sincronizaron el catálogo, la matriz RA y la preparación del Laboratorio 3 en las copias activas estudiantil y docente. V017 sigue en U2; se cita en L3 solo como preparación transversal, sin evaluación adicional. | Sincronizado en copias complementarias; publicación web sujeta a coordinación |
| V019/Entrega 7 | V019 apuntaba a Entrega 7, que es PCA | V019 se asigna a Entrega 6; V020 conserva Entrega 7. Se limpió también el encabezado del guion y el ancla inicial del storyboard. | Corregido |
| Cuaderno 10 | Enlace al simulador de PCA dentro del notebook de GN/LM | Retirado en la copia activa estudiantil; no se inventó simulador de ajuste no lineal. Los materiales históricos `_archivo/` no se modificaron. | Corregido en copia activa disponible |

## Límites que permanecen
- Los laboratorios activos siguen siendo plantillas con secciones `TODO`; no se les atribuyen datasets o resultados que todavía no existen.
- No se ejecutaron íntegramente los once notebooks ni se compiló el sitio MyST.
- No se grabaron voces, no se implementaron animaciones, no se hicieron animatics ni renders. Los storyboards siguen siendo instrucciones escritas.
- La matriz RA y el catálogo de videos se sincronizan en las copias complementarias; la publicación institucional final debe ser aprobada por coordinación.


## Control editorial final V2.2
- Cuaderno 4 queda corregido con el vector textual `b=[2,-1,2]` como único valor activo en las celdas de cálculo. La ejecución completa de 12 celdas se realizó sin errores.
- V016 utiliza ese mismo ejemplo y demuestra que la proyección ortogonal en el plano `C(A)⊂R³` minimiza la distancia: `x̂=[1,0]`, `p=[1,1,1]`, `r=[1,-2,1]`, `Aᵀr≈0`, `RSS=6`.
- La vista de datos `(x,y)`, el espacio de observaciones `R³` y el espacio de parámetros se mantienen en sistemas de ejes distintos.
- El experimento de validación del Cuaderno 5 se conserva aparte, con sus 80 observaciones sintéticas, semilla y partición reales.
- Se corrigió el nombre de archivo del Cuaderno 5 en V016 y se eliminaron referencias de verificación al ejemplo antiguo.
- La versión V2.2 sigue siendo una entrega de guiones; no incluye producción audiovisual ni paquetes completos de los cursos.
