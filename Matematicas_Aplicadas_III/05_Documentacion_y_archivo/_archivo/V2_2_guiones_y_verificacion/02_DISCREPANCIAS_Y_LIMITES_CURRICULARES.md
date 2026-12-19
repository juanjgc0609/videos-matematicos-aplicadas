# Discrepancias y límites curriculares

## 1. ID RA4 ausente del catálogo
La matriz RA asigna `VID-MAIII-U2-02` a valores propios, diagonalización y SVD, pero el catálogo de videos solo contiene `VID-MAIII-U2-01` en U2. Se usa el ID ya declarado por RA4 para construir V017. No se crea un ID arbitrario. La copia activa complementaria ya incorpora el identificador al catálogo y añade V017 como preparación transversal opcional en Laboratorio 3; la publicación web definitiva aún requiere aprobación de coordinación.

## 2. U3-01 con alcance mezclado
El catálogo original titula U3-01 «Herramientas espectrales, problemas inversos y regularización». Los primeros conceptos pertenecen a U2 por secuencia de cuadernos (6–8); los problemas inversos comienzan en Cuaderno 9, U3. V017 concentra espectro y SVD en U2; V018 reserva U3-01 para problemas inversos y regularización.

## 3. Cuaderno 4: vector b texto/código — CORREGIDO EN COPIA ACTIVA
El texto matemático y el ejemplo de desarrollo declaraban `b=[2,-1,2]`, mientras dos celdas de cálculo utilizaban `b=[2,-1,0]`. La discrepancia ya está corregida en la copia activa del repositorio estudiantil: las celdas 4 y 7 usan `b=[2,-1,2]`, se mantiene la convención `r=b−p`, se actualizaron las preguntas de reflexión y se sustituyó la visualización anterior por dos vistas coherentes: puntos/residuos verticales en el plano de datos `(x,y)` y proyección ortogonal sobre `C(A)` en el espacio de observaciones `R³`.

El resultado canónico es `x̂=[1,0]`, `p=[1,1,1]`, `r=[1,-2,1]`, `Aᵀr≈0`, `||r||=√6` y `RSS=6`. El notebook corregido se ejecutó completo (12 celdas) en el entorno disponible. V016 utiliza exactamente el mismo ejemplo. La copia docente no se reconstruyó ni se volvió a empaquetar, porque esta fase es la línea de guiones; la corrección queda entregada como notebook independiente.

## 4. Cuaderno 10: vínculo del simulador (corregido en la copia activa)
El Cuaderno 10 de mínimos cuadrados no lineales remitía erróneamente al simulador PCA. La referencia se retiró en la copia activa del cuaderno, tanto estudiantil como docente donde corresponde. V019 declara que no hay un simulador específico de ajuste no lineal; PCA queda asociado exclusivamente a V020/Cuaderno 11/Entrega 7.

## 5. Laboratorios como plantillas
L1–L3 tienen objetivo, recursos, RA y espacios `TODO`; no fijan conjunto de datos ni problema numérico aplicado. Los guiones preparan el bloque conceptual sin fingir que el laboratorio contiene un caso cerrado.

## 6. Material complementario de cálculo vectorial
El cuaderno de campos e integrales de línea/superficie se conserva como ampliación. No se asigna un video nuevo, pues no pertenece al tronco curricular v4 de Aplicadas III y el contenido de integración múltiple se movió a Aplicadas II.

## 7. Evaluación y cronograma
No se alteran semanas, Jornadas, entregas, porcentajes ni proyecto. Las siete Entregas conforman conjuntamente el 30 %; las tres Jornadas mantienen 20 % cada una y el proyecto 10 %.


## 8. Sincronización documental aplicada en esta versión
- V019 se corrige a Entrega 6 en ficha, mapa y matriz maestra. Entrega 7 queda reservada a PCA/V020.
- `VID-MAIII-U2-02` se incorpora al catálogo de videos, usando el ID ya presente en RA4; no se crea un identificador arbitrario.
- `VID-MAIII-U3-03` se añade a la fila RA5, que ya incluía el contenido y simulador de PCA.
- RA4 se vincula al Laboratorio 3 como apoyo transversal porque la guía ya ofrece el simulador de espectro/SVD; esta relación no añade evaluación ni mueve el bloque fuera de U2.
- Laboratorio 3 ahora distingue V017 como preparación transversal opcional y V018–V020 como bloques propios de U3.
- La referencia del Cuaderno 10 al simulador PCA se elimina en la copia activa. No se modifica el archivo histórico en `_archivo/`.
