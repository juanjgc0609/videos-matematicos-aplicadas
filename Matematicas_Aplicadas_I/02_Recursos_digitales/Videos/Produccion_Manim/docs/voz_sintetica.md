# Voz sintética

## Voz aprobada para V000

- Servicio: Fish Audio.
- Voz: Andrés.
- Modelo: Fish Audio Drama 3 Creative.
- Dirección: curiosa, ágil y clara, con énfasis interpretativos; sin susurro ni estilo de relajación.
- Se generaron 36 fragmentos de narración en español dentro del saldo gratuito disponible. No se compraron créditos.
- La voz se adaptó a los tiempos de los párrafos con `atempo` de FFmpeg y preservación de tono. Los factores aplicados están registrados en `media/audio/V000_Andres/timing.json`.
- La mezcla final se entrega sin subtítulos ni pista de subtítulos.

## Archivos locales de audio

`tools/preparar_voz_andres_v000.py` organiza los MP3 fuente de Fish Audio en 36 fragmentos, genera WAV por párrafo y escena, crea la narración maestra y escribe el mapa temporal. Los archivos generados se guardan en `media/audio/V000_Andres/` y no se incluyen en Git. Para conservarlos con el proyecto, se adjuntan en el paquete de audio de la publicación privada de V000.

## Pruebas anteriores con Kokoro

Kokoro ONNX se instaló para comparar voces localmente. Se probaron `ef_dora` y `em_alex`, pero el usuario eligió Andrés de Fish Audio para la versión aprobada de V000. Los comandos `tools/generar_pruebas_voz.py` y `tools/generar_narracion_v000.py` documentan esa fase anterior; no son el flujo de voz de la versión final.

Los modelos ONNX y los archivos de voz se guardan en `models/tts/kokoro/`, excluida de Git por su tamaño. Hashes verificados en la instalación inicial:

- `kokoro-v1.0.onnx`: `BEB0D1848DEE9A49DA392CC3DF26958D46CFA35D321EDF434F52949153F0DF3A`
- `voices-v1.0.bin`: `BCA610B8308E8D99F32E6FE4197E7EC01679264EFED0CAC9140FE9C29F1FBF7D`
