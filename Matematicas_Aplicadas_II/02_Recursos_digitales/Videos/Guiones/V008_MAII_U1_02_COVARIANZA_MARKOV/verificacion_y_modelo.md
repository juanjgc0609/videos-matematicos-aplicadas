# Verificación matemática y modelos — V008

## Modelos y resultados que aparecen en el guion

- **Escena 01:** X=[[62,2.1,120],[65,2.8,135],[58,1.9,110],[71,4.0,160],[68,3.2,150],[60,2.2,118]].
  - Límite o hipótesis: Datos sintéticos de ejercicio, no mediciones reales de una empresa. Unidades: °C, mm/s y kWh, según el ejemplo del material.
- **Escena 02:** X_c=X−1μᵀ; μ=(64, 2.7, 132.1667).
  - Límite o hipótesis: Centrado por columna; no estandarizar todavía. La media muestral no es una constante física universal.
- **Escena 03:** S=(X_cᵀX_c)/(n−1). S=[[24.4,3.84,96.6],[3.84,0.64,15.5],[96.6,15.5,388.1667]].
  - Límite o hipótesis: Covarianza muestral con ddof=1. Las unidades de cada entrada son el producto de las unidades de sus dos variables.
- **Escena 04:** R_ij=S_ij/(s_i s_j). r(T,vib)=0.9717; r(T,consumo)=0.9926.
  - Límite o hipótesis: Valores reproducibles con la matriz sintética del Cuaderno 2. No inferir causalidad ni generalizar a población.
- **Escena 05:** A=[[4,−1,0],[−1,4,−1],[0,−1,3]], b=(15,10,10)ᵀ, solución x=(5,5,5)ᵀ.
  - Límite o hipótesis: Ejemplo algebraico de sistema lineal del material. No atribuir unidades físicas que no están definidas.
- **Escena 06:** x^(k+1)=D⁻¹(b−(L+U)x^k) para Jacobi; r=b−Ax. Para el ejemplo, Jacobi desde 0: iteración 1=(3.75,2.5,3.3333); iteración 5≈(4.9734,4.9468,4.9646), ||r||₂≈0.1684.
  - Límite o hipótesis: No presentar residuo pequeño como garantía universal de error pequeño si A está mal condicionada. La dominancia diagonal estricta del ejemplo da una condición suficiente útil para convergencia de Jacobi.
- **Escena 07:** P=[[.82,.25,.15],[.10,.60,.20],[.08,.15,.65]], p_(k+1)=P p_k. Sumas de columnas =1.
  - Límite o hipótesis: Convención de vectores columna. Las probabilidades se leen columna a columna. El simulador asociado es de dos estados; el cuaderno usa un ejemplo de tres estados, no deben confundirse.
- **Escena 08:** p*=Pp*, p*≈(0.528846,0.245192,0.225962)ᵀ.
  - Límite o hipótesis: Conclusión de convergencia válida por la positividad de todas las entradas en esta matriz estocástica finita.
- **Escena 09:** Datos: X; balance: Ax=b; Markov: p_(k+1)=Pp_k.
  - Límite o hipótesis: No transferir causalidad desde correlación ni identificar el simulador binario con el ejemplo ternario.

## Estado de verificación

Los cálculos consignados se reproducen mediante `../verificacion_numerica/verificar_calculos_maii_v2.py` desde la raíz del paquete. Esta comprobación numérica independiente no equivale a ejecutar los once notebooks completos ni a compilar el sitio MyST.
