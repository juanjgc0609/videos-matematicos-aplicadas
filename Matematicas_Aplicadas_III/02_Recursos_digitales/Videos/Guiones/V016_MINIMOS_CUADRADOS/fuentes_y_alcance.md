# Fuentes y alcance — V016

## Fuentes principales
- Matemáticas Aplicadas III, `Notebooks/Cuaderno_04_minimos_cuadrados_y_proyecciones.ipynb`, en particular definición del sistema, ejercicio geométrico, ecuaciones normales, QR y comparación condicionada.
- `Notebooks/Cuaderno_05_ajuste_de_datos_y_validacion.ipynb`, datos sintéticos y partición entrenamiento/validación/prueba.
- `Laboratorios/Laboratorio_02_minimos_cuadrados_y_ajuste.ipynb` y `Entregas/Entrega_03`–`Entrega_04` conforme al catálogo actual.
- `02_Recursos_digitales/Simuladores/simulador_proyecciones_ajuste.html`.

## Ejemplo geométrico canónico
Se adopta literalmente el vector definido en el texto matemático del Cuaderno 4: `b=[2,-1,2]`. La matriz es `A=[[1,1],[1,0],[1,-1]]`. Se corrige el código activo del cuaderno, que antes utilizaba `[2,-1,0]` en dos celdas a pesar de que el texto declaraba `[2,-1,2]`. El mismo ejemplo se usa en el guion para no abrir dos ejemplos incompatibles.

## Ejemplo de validación
Se conserva el experimento sintético del Cuaderno 5: 80 entradas equiespaciadas en `[-2,2]`, respuesta `sin(1.4x)+0.12·ruido`, semilla 77, división con `random_state=12`, y grados 1, 3 y 8. No se presenta el resultado de una realización como regla universal.

## Límites
El ejemplo de tres observaciones ilustra la geometría; no representa una medición experimental. Los resultados de validación dependen de la realización sintética y de la partición declaradas. El video prepara el laboratorio, no lo reemplaza.
