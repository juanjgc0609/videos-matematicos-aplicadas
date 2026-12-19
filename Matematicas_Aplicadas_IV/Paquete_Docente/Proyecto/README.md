# Proyecto aplicado — Matemáticas Aplicadas IV

**Ponderación:** 10 % de la nota final. La rúbrica completa está en el notebook del proyecto; los hitos intermedios sirven para recibir retroalimentación y no crean notas independientes, salvo que el docente lo comunique formalmente.

El proyecto se desarrolla alrededor de un sistema dinámico de dos variables de estado. Puede utilizarse una aplicación poblacional, de competencia, de dos compartimentos, eléctrica o mecánica, siempre que las variables, parámetros y unidades estén justificados.

## Evidencia obligatoria

1. Pregunta aplicada, contexto y decisión que se busca fundamentar.
2. Formulación del sistema de EDO, estados, parámetros, unidades, hipótesis y condiciones iniciales.
3. Equilibrios y Jacobiana en un equilibrio relevante; interpretación de la estabilidad local.
4. Simulación de trayectorias y selección razonada del integrador según precisión, estabilidad y costo.
5. Calibración de al menos un parámetro, cuando los datos lo permitan. Si no es identificable, justificarlo mediante sensibilidad/información disponible y proponer qué medición adicional ayudaría.
6. Validación con observaciones reservadas o datos sintéticos claramente identificados; análisis de residuos, sensibilidad e incertidumbre.
7. Conclusiones sobre el fenómeno, una decisión informada y límites del modelo.
8. Declaración del uso de IAG nivel 5: utilidad, verificación independiente, limitaciones y decisiones tomadas por el equipo.

## Hitos de trabajo

| Semana | Producto |
|---:|---|
| 4 | Problema, modelo, variables, unidades, hipótesis y datos; retroalimentación formativa. |
| 8 | Simulación de referencia, interpretación de trayectorias y justificación inicial del integrador. |
| 14 | Equilibrios, Jacobiana, estabilidad local y estrategia de calibración/identificabilidad. |
| 15 | Notebook e informe final con validación, incertidumbre y conclusiones. |

La entrega formal se realiza en semana 15. La Jornada 3 de semana 16 es un parcial separado; no se cuenta como tiempo de sustentación del proyecto.

## Criterio de selección de métodos

No se exige implementar todos los métodos vistos. El equipo selecciona los que necesita para contestar la pregunta aplicada. Las comparaciones (por ejemplo, Heun/RK4 o explícito/implícito) se utilizan para justificar una decisión concreta de precisión, estabilidad o costo. El rigor matemático importa: el código debe estar acompañado por la explicación de la EDO, del equilibrio, de la estabilidad y de lo que los resultados significan en el contexto.
