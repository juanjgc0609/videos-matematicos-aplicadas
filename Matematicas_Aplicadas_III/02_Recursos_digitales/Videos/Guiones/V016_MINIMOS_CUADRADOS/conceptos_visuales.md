# Conceptos visuales — V016

1. **Dos representaciones, mismo ajuste:** plano x-y con puntos y residuos verticales; después espacio de observaciones R³ con vector b y espacio columna C(A). No mezclar ejes.
2. **El plano de predicciones:** generar `C(A)` como `alpha*c1 + beta*c2`. Para el ejemplo canónico, c1=(1,1,1), c2=(1,0,-1).
3. **La proyección como primer contacto:** esfera centrada en b disminuye hasta tocar por primera vez el plano en p. El segmento p→b es el residuo y es normal al plano.
4. **El mismo mínimo en parámetros:** curvas de nivel de `phi(theta)=1/2 ||A theta-b||²` en el plano (intercepto, pendiente), distinto de R³.
5. **QR como ruta numérica:** flujo `A → QR → R x=Qᵀb`, en paralelo a ecuaciones normales.
6. **Validación:** mismo conjunto sintético y particiones fijas; train, validation y test nunca se intercambian durante la escena.
