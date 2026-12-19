# Fuentes de verificación — V000

## Apagón de Gran Bretaña, 9 de agosto de 2019

### Fuente primaria principal: Ofgem

- Ofgem, *Report – 9 August power outage* (publicado el 3 de enero de 2020), sección 2.4, especialmente apartados 2.4.1–2.4.16, pp. 16–19 del PDF; RoCoF >0.125 Hz/s en 2.4.6, y los 892 MW en 2.4.12–2.5, p. 19: https://www.ofgem.gov.uk/sites/default/files/docs/9_august_2019_power_outage_report.pdf
- Apartados relevantes: la falla por rayo se despejó en unos 80 ms; ≈150 MW de generación distribuida se dispararon/dejaron de aportar potencia por vector shift, aunque Ofgem aclara que no quedaron desconectadas físicamente de la red; Hornsea 1 redujo 737 MW; una unidad de vapor de Little Barford perdió 244 MW; las pérdidas iniciales acumuladas superaron 1,130 MW; se estiman 350–430 MW adicionales de generación distribuida bajo protecciones RoCoF; la respuesta de frecuencia frenó la caída cerca de 49.1 Hz y se recuperó hasta aproximadamente 49.2 Hz; alrededor de un minuto después se perdió una turbina de gas de 210 MW; posteriormente la frecuencia cayó bajo 48.8 Hz y actuó LFDD.
- El informe final registra 892 MW de demanda neta desconectada en las redes locales por LFDD (2.4.12–2.5). El operador de transmisión observó una reducción neta de 350 MW; Ofgem interpreta que ello indica aproximadamente 550 MW de generación distribuida adicional perdida en ese momento (2.4.13). No tratar esas magnitudes como equivalentes.

### Fuente técnica primaria complementaria: National Grid ESO

- National Grid ESO, *Technical Report on the events of 9 August 2019* (6 de septiembre de 2019): https://www.ofgem.gov.uk/sites/default/files/docs/2019/09/eso_technical_report_-_final.pdf
- La cronología detallada (p. 13–14 del informe) sitúa el disparo de la turbina de gas GT1A de 210 MW a las 16:53:31; la activación de LFDD al cruzar 48.8 Hz a las 16:53:49.398; y el disparo de una segunda turbina de 187 MW después de LFDD.
- El informe técnico registra 931 MW de demanda desconectada usando los datos reportados por los DNO. Esta cifra no sustituye ni invalida silenciosamente los 892 MW netos que Ofgem presenta en su informe final: se deben identificar como reportes/bases de registro diferentes.

### Lectura correcta de las magnitudes

- **≈150 MW — vector shift:** generación distribuida que dejó de aportar potencia al dispararse inicialmente por protección ante el cambio de la forma de onda/ángulo de fase de tensión asociado a la falla. Ofgem aclara que, en estas circunstancias, los generadores se dispararon pero no quedaron físicamente desconectados de la red.
- **350–430 MW — RoCoF:** estimación de generación distribuida disparada por protección de tasa de cambio de frecuencia. Ofgem indica que la cifra se infirió de datos indirectos de carga en transformadores y no pudo validarse plenamente con los DNO. No narrarla como medición exacta.
- **892 MW — LFDD (Ofgem final):** demanda neta desconectada en redes locales por el esquema de deslastre al caer la frecuencia bajo 48.8 Hz.
- **931 MW — LFDD (ESO técnico):** demanda desconectada registrada a partir de reportes DNO en el informe técnico contemporáneo.
- **≈350 MW — impacto neto visto desde transmisión:** reducción de demanda neta observada desde el sistema de transmisión en el momento de LFDD; Ofgem indica que la diferencia implica generación distribuida adicional perdida. No confundirla con la demanda bruta/local desconectada.
- **210 MW — Little Barford GT1A:** pérdida posterior de generación, después de que la respuesta de frecuencia había frenado la caída inicial y antes del cruce de 48.8 Hz. Ofgem también registra una reducción neta adicional de unos 200 MW al llegar a 49 Hz, con causa no identificada con precisión; menciona como posible explicación disparos de generación distribuida.

### Implicación didáctica

La secuencia permite distinguir tres preguntas distintas:

1. **Vector shift:** cambio del ángulo/fase de la tensión; no es una derivada de frecuencia.
2. **RoCoF:** rapidez de cambio de la frecuencia, una tasa expresada en Hz/s.
3. **LFDD:** valor de frecuencia que cruza un umbral de 48.8 Hz.

El episodio debe mantener la cronología: primera perturbación y pérdidas iniciales → RoCoF y respuesta que frena la caída → pérdida posterior de 210 MW → nueva caída por debajo de 48.8 Hz → LFDD. No comprimirlo como si LFDD fuera el paso inmediato de la primera caída.

## Material retirado del guion vigente

Una versión anterior del piloto incluía un ejemplo exploratorio sobre COVID-19 y promedios semanales. Ese bloque fue retirado por no contribuir al hilo narrativo del evento eléctrico y no aparece en `guion.md` ni en el storyboard vigente. Las referencias históricas conservadas en archivos `*_original_fuente` no autorizan a reincorporarlo sin una nueva decisión editorial.

## Límites de la explicación matemática

- RoCoF es una tasa de cambio de frecuencia, normalmente expresada en Hz/s. Una diferencia finita Δf/Δt sirve como representación didáctica de la idea de derivada.
- No afirmar que todos los relés reales calculan RoCoF con solo dos muestras; el procesamiento real incluye instrumentación, filtros y lógica de protección.
- Vector shift responde a una perturbación de la forma de onda/ángulo de fase de tensión; no equivale a RoCoF.
- La señal de frecuencia con ruido utilizada para explicar el compromiso entre ventana y estimación es sintética; no representa una serie de datos operativos del incidente.
- No mencionar un mínimo de muestreo de 0.02 s sin identificar un modelo numérico específico y reproducible.

