# Verificación matemática y modelos — V007

## Modelos y resultados que aparecen en el guion

- **Escena 01:** Tα(x,y)=(x,y+αx²), α=0.25. Una recta horizontal y=c se transforma en y=c+αx².
  - Límite o hipótesis: Este mapa es un ejemplo didáctico no lineal. No afirmar que toda transformación no lineal curva todas las rectas ni que toda deformación física sea un mapa de este tipo.
- **Escena 02:** T(2u)≠2T(u) para u=(1,0); por tanto T no es lineal.
  - Límite o hipótesis: Un solo contraejemplo basta para refutar linealidad. No presentar esta comprobación particular como prueba universal de no linealidad sin fijar el vector.
- **Escena 03:** T(x)=Ax+b, b≠0: afín y no lineal como transformación vectorial; T(0)=b≠0.
  - Límite o hipótesis: La traslación preserva rectas y paralelismo; puede enviar una recta a otra recta. No afirmar que toda aplicación no lineal deforma curvando líneas.
- **Escena 04:** T(αu+βv)=αT(u)+βT(v). En particular T(0)=0.
  - Límite o hipótesis: La conservación de rectas se formula para transformaciones lineales; una recta puede colapsar en un punto si la transformación es singular.
- **Escena 05:** A=[[2,1],[1,3]], Ae₁=(2,1), Ae₂=(1,3), Ax=x₁Ae₁+x₂Ae₂.
  - Límite o hipótesis: Las columnas son las imágenes de la base canónica. Mantener explícito que el vector de entrada tiene dos componentes.
- **Escena 06:** Rθ=[[cosθ,−sinθ],[sinθ,cosθ]]; S=diag(2,0.5); H=[[1,k],[0,1]]; Rf=diag(−1,1); P=diag(1,0).
  - Límite o hipótesis: Una rotación preserva longitudes y áreas; escala cambia longitudes/áreas; cizalla no preserva ángulos en general; reflexión invierte orientación; proyección reduce rango.
- **Escena 07:** det(A)=2·3−1·1=5; factor de área=|det(A)|=5. Para P=diag(1,0), det(P)=0.
  - Límite o hipótesis: El determinante es factor de área con signo en R². No usar det pequeño como sustituto del número de condición.
- **Escena 08:** C=[[1,1],[0,1]], D=[[1,0],[1,1]]. CD=[[2,1],[1,1]], DC=[[1,1],[1,2]].
  - Límite o hipótesis: CDx significa C(Dx): primero D, después C. Mostrar los productos calculados en el orden indicado.
- **Escena 09:** w=2u−v=(7,6); Aw=(20,25). Para u=(3,4): ||u||₁=7, ||u||₂=5, ||u||∞=4.
  - Límite o hipótesis: Ejemplo algebraico sin unidades físicas. No confundir similitud coseno con correlación estadística, que se aborda en V008.
- **Escena 10:** Lista de predicciones: T(0), aditividad, homogeneidad, det(A), orientación.
  - Límite o hipótesis: El video prepara el simulador; no lo sustituye ni presenta sus controles como resultados ya observados.

## Estado de verificación

Los cálculos consignados se reproducen mediante `../verificacion_numerica/verificar_calculos_maii_v2.py` desde la raíz del paquete. Esta comprobación numérica independiente no equivale a ejecutar los once notebooks completos ni a compilar el sitio MyST.
