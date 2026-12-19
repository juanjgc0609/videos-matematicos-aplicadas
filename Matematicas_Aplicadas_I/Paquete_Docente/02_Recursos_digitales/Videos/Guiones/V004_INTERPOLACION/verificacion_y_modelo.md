# Modelo y verificación matemática — V004

## Datos y modelos

Tabla académica del Cuaderno 08: `x=[0,1,2,3,4,5,6]`, `y=[0.2,1.5,3.8,6.3,8.9,11.7,14.8]`. No se conocen las unidades de salida ni una función real generadora; presentarla como ejercicio académico, no como medición de un instrumento.

- Lagrange grado 6: `P(2.5)=5.040332`, `P(4.5)=10.268457`.
- `CubicSpline` por defecto `not-a-knot`: `S(2.5)=5.042522`, `S(4.5)=10.268638`.
- Spline natural como contraste: `S_nat(2.5)=5.048654`, `S_nat(4.5)=10.264231`. Las condiciones de borde modifican la reconstrucción entre nodos; el notebook principal no usa la condición natural.

## Runge y nodos

Para `f(x)=1/(1+25x²)` en `[-1,1]`, los errores máximos son muestreados sobre una malla uniforme de 200001 puntos:

| Nodos | Equiespaciados | Chebyshev-Lobatto (`chebpts2`) |
|---:|---:|---:|
| 11 | 1.91566 | 0.13220 |
| 21 | 59.82231 | 0.01774 |

Son máximos muestreados, no cotas analíticas ni máximos continuos exactos. El Cuaderno 08 utiliza `numpy.polynomial.chebyshev.chebpts2`; no sustituir estas cifras por resultados de otra convención de nodos. El término nodal `ω(x)=∏(x−x_i)` ayuda a explicar por qué los equiespaciados pueden amplificar oscilaciones cerca de los extremos.

## Interpolación y extrapolación

La diferencia entre dos interpolantes no es el error verdadero si no se conoce la función generadora. Fuera del intervalo, los modelos se separan: en `x=7.5`, Lagrange `≈20.5696`, not-a-knot `≈20.2273`, natural `≈19.3221`; estos valores son extrapolaciones, no observaciones.

## Límites

No llamar spline natural al utilizado por el cuaderno. No atribuir unidades de salida. No presentar diferencias entre curvas como error verdadero. Los valores de Runge son muestreados y dependen de la convención y distribución de nodos documentadas.
