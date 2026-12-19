# Ficha de episodio — V016

- **Título:** Cuando una aproximación se convierte en una proyección
- **Curso/unidad:** Matemáticas Aplicadas III · Unidad 2
- **ID curricular:** `VID-MAIII-U2-01`
- **Bloque conceptual:** mínimos cuadrados geométricos y algebraicos, proyección ortogonal, residuo, ecuaciones normales, QR, ajuste y validación.
- **Material principal:** Cuadernos 4–5; Laboratorio 2; Entregas 3–4.
- **Simulador:** `simulador_proyecciones_ajuste.html`.
- **Pregunta central:** ¿Qué significa escoger la mejor aproximación cuando un sistema sobredeterminado no tiene solución exacta?
- **Estructura:** 8 escenas.
- **Estado:** guion actualizado; no se ha grabado voz ni producido animación.

## Ejemplo canónico compartido con Cuaderno 4

`A=[[1,1],[1,0],[1,-1]]`, `b=[2,-1,2]`. Las columnas de A son independientes y generan un plano en R³. `x_hat=[1,0]`, `p=A@x_hat=[1,1,1]`, `r=b-p=[1,-2,1]`, `A.T@r=[0,0]`, `||r||²=6`. En la vista de datos, los puntos son `(1,2)`, `(0,-1)`, `(-1,2)` y la recta ajustada `y=1`.

## Criterio visual central

Distinguir tres espacios sin mezclarlos: (1) plano de datos `(x,y)` y residuos verticales; (2) espacio de observaciones R³ donde `b` se proyecta sobre `C(A)`; (3) espacio de parámetros donde se representan las curvas de nivel de la función objetivo.
