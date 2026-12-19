# Verificación y modelo — V017

## Ejemplos y pruebas
- `S=[[2,1],[1,2]]` tiene valores propios 3 y 1, con vectores propios ortogonales.
- `N=[[0,1],[0,0]]` tiene multiplicidad algebraica 2 para λ=0 y rango 1, por lo que no posee dos vectores propios independientes.
- Cuaderno 8: `T=[[4,1,0],[1,3,1],[0,1,2]]` tiene espectro aproximado `[1.267949,3,4.732051]`; discos Gershgorin: centros 4,3,2 y radios 1,2,1.
- SVD existe para cualquier matriz real rectangular; diagonalización ortogonal se reserva a matrices reales simétricas.

**Alcance:** los ejemplos y aserciones se reproducen en `verificacion_numerica/verificar_calculos.py`. Esto no equivale a ejecutar cada notebook completo ni a validar experimentalmente datos reales.


## Métodos espectrales complementarios
- El cociente de Rayleigh se usa en el ejemplo simétrico para estimar el valor propio asociado a una dirección aproximada.
- La iteración inversa con desplazamiento resuelve `(A−μI)y=x`; no forma la inversa explícita y requiere que el desplazamiento no haga singular el sistema exacto.
- QR se ilustra con la matriz simétrica del cuaderno; para matrices reales generales se habla de forma de Schur real, potencialmente con bloques 2×2.
