# Voz sintética local

## Motor elegido para la audición

- Motor: `kokoro-onnx` 0.6.1 con el modelo Kokoro 82M, ejecutado localmente con ONNX Runtime.
- Voces de prueba: `ef_dora` y `em_alex`, ambas catalogadas como voces en español por el proyecto del modelo.
- El guion de prueba no sale del equipo: la generación ocurre localmente.
- Licencias declaradas: wrapper MIT y modelo Apache 2.0. Conservar el aviso del modelo en el paquete de producción.
- La documentación del modelo advierte que el soporte de idiomas distintos del inglés y la cantidad de datos de voz pueden variar. Escuchar y revisar pronunciación antes de aprobar.
- Hash SHA-256 de `kokoro-v1.0.onnx`: `BEB0D1848DEE9A49DA392CC3DF26958D46CFA35D321EDF434F52949153F0DF3A`.
- Hash SHA-256 de `voices-v1.0.bin`: `BCA610B8308E8D99F32E6FE4197E7EC01679264EFED0CAC9140FE9C29F1FBF7D`.

## Generar y comparar muestras

```powershell
uv run --extra voz python tools/generar_pruebas_voz.py
```

El script escribe WAV PCM en `media/voz_prueba/`, que está excluida de Git. El usuario eligió `em_alex` después de comparar las muestras.

## Narración de V000

```powershell
.\.venv\Scripts\python.exe tools/generar_narracion_v000.py
```

El script toma los bloques de narración de `videos/V000_piloto/guion.md`, genera audio por párrafos y por escena, crea una pista maestra WAV, escribe `timing.json` con las duraciones reales y prepara subtítulos SRT sincronizados. La carpeta de salida está en `media/audio/V000_Alex/` y se excluye de Git.

Muestras actuales: `media/voz_prueba/muestra_ef_dora.wav` (21.98 s) y `media/voz_prueba/muestra_em_alex.wav` (22.17 s), mono PCM de 24 kHz. El texto de audición incluye las cifras del apagón y vocabulario eléctrico.

## Modelos locales

Los archivos ONNX y de voces se descargan desde la versión de modelos enlazada por el proyecto `kokoro-onnx` y se guardan en `models/tts/kokoro/`. `models/` está excluido de Git para no incluir cientos de MB de pesos en el repositorio. Registrar sus hashes con `Get-FileHash` al preparar una copia de archivo reproducible.
