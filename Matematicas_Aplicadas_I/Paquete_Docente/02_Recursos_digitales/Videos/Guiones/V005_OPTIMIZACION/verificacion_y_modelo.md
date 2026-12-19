# Modelo y verificación matemática — V005

Modelo ilustrativo del Laboratorio 2: `J(q)=a q²+b/q`, `a=0.4`, `b=50`, `q∈[1,10]`, para el proceso de bombeo de un volumen fijo. Las unidades no están especificadas; no inventarlas ni convertir el óptimo en recomendación industrial.

- Predicción inicial: `J(1)=50.4`, `J(5.5)=21.190909`, `J(10)=45`.
- `J'(q)=0.8q−50/q²`; `q*=(50/0.8)^(1/3)=3.96850263`; `J(q*)=18.89881575`.
- En el óptimo, los componentes `0.4q*²≈6.2996` y `50/q*≈12.5992` están en razón `1:2`; no son costos iguales. Lo que se equilibra son las pendientes marginales opuestas.
- `J''(q)=0.8+100/q³>0` para `q>0`, por lo que J es estrictamente convexa.
- El caso base tiene óptimo interior y no activa los extremos. Para enseñar una restricción activa se usa un diagnóstico explícito, fuera del caso base: `b=900` da `q*_libre≈10.4004`; bajo `q≤10`, el mínimo restringido ocurre en `q=10`, con `J(10)=130`.
- El Laboratorio 2 usa `scipy.optimize.minimize_scalar(method='bounded')`; el método bounded de SciPy combina pasos de sección áurea e interpolación parabólica. No confundirlo con la implementación manual de sección áurea del Cuaderno 18. El Cuaderno 18 también presenta descenso por gradiente en una cuadrática, como ejemplo separado.

## Sensibilidad y límites

`∂q*/∂b=q*/(3b)>0`, `∂q*/∂a=−q*/(3a)<0`. No incluir bandas probabilísticas sin distribuciones/rangos de parámetros. La función es un modelo académico que requiere calibración y validación antes de cualquier uso de ingeniería real.
