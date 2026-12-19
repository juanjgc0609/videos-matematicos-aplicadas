# Modelo y verificación matemática — V003

## Benchmark y existencia/unicidad

`f(x)=x³−x−1` en `[1,2]`: `f(1)=−1`, `f(2)=5`; continuidad garantiza al menos una raíz. Además `f'(x)=3x²−1>0` en el intervalo, por lo que la raíz allí es única. La raíz numérica es `≈1.324717957244746`. El cúbico tiene solución algebraica cerrada por Cardano; se usa como benchmark de métodos, no como ejemplo de ecuación imposible de resolver simbólicamente.

## Métodos y límites

- **Bisección:** requiere un intervalo con cambio de signo y continuidad; cada paso conserva el subintervalo con cambio de signo y divide su ancho entre dos.
- **Punto fijo:** `g(x)=(x+1)^(1/3)` conserva `[1,2]` y `max|g'|≤1/(3·2^(2/3))≈0.20999<1`; desde `x0=1.5`, el control de paso y residuo del cuaderno se satisface en 14 iteraciones. La reescritura algebraicamente equivalente `g(x)=x³−1` es expansiva cerca de la raíz (`|g'(r)|≈5.2646`) y desde `x0=1.5` diverge rápidamente.
- **Newton:** desde `x0=1.5` necesita 5 iteraciones; desde `x0=0.5`, 21. En `x0=1/√3`, `f'(x0)=0` y la implementación del cuaderno detiene la rutina mediante su guarda numérica `|f'|<10⁻¹⁴`. El resultado depende del inicio y del criterio de parada.
- **Secante y Brent:** secante usa dos aproximaciones sin derivada explícita; Brent para raíces combina bisección, secante e interpolación cuadrática inversa con salvaguardas.

## Conteos ilustrativos

Con `scipy.optimize.root_scalar`, `xtol=10⁻¹⁰`, bracket `(1,2)`, secante desde `(1,2)` y Newton desde `1.5`: bisección 34 iteraciones/36 evaluaciones de `f`; Brent 8/9; secante 8/9; Newton 5 iteraciones/10 evaluaciones combinadas de función y derivada. Punto fijo, ejecutado con la rutina del cuaderno, requiere 14 iteraciones de `g`. Son conteos de una ejecución concreta, no ranking universal ni comparación directa de coste interno entre `f` y `g`.

## Laboratorio 1

La calibración del Laboratorio 1 es lineal y puede invertirse por despeje; V003 no afirma que el laboratorio necesite un solucionador no lineal. Para el ejemplo reproducido con semilla 2026, `β̂0≈0.17352997 V`, `β̂1≈0.03225982 V/°C`, `T̂≈34.918673 °C` para `V=1.30 V`. Con solo `u_V=0.02 V`, la propagación da `u_T≈0.61997 °C`; reportar coherentemente `34.9±0.6 °C`, aclarando que no es incertidumbre total del ajuste.

## Límite

La verificación numérica reproduce una configuración declarada de SciPy 1.17.0 y los parámetros del cuaderno. No demuestra que un método sea mejor para todo problema ni convierte el benchmark en una aplicación física.
