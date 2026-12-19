# Verificación y modelo — V014

## Modelo y prueba
- Sistema exacto 3×3: `A=[[0,2,1],[1,1,0],[2,0,1]]`, `x=[1,2,-1]`, `b=[3,3,1]`. Verificar `A@x=b` y factorización `A=P@L@U`.
- Hilbert 12: `H[i,j]=1/(i+j+1)`, `x_true=ones(12)`, `b=H@x_true`; en doble precisión se obtiene κ₂≈1.64259×10¹⁶, residuo relativo≈1.14613×10⁻¹⁶ y error hacia delante≈0.12894.
- κ₂ expresa sensibilidad del problema en norma 2; no es el error exacto de toda ejecución.

**Alcance:** los ejemplos y aserciones se reproducen en `verificacion_numerica/verificar_calculos.py`. Esto no equivale a ejecutar cada notebook completo ni a validar experimentalmente datos reales.
