"""Genera muestras locales de dos voces Kokoro en español para elegir narrador."""

from pathlib import Path

import soundfile as sf
from kokoro_onnx import Kokoro


ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models" / "tts" / "kokoro"
OUTPUT_DIR = ROOT / "media" / "voz_prueba"
TEXT = (
    "En el evento de Gran Bretaña, la protección de rapidez de cambio de frecuencia, "
    "RoCoF, estimó la desconexión de trescientos cincuenta megavatios. "
    "Cuando la frecuencia bajó de cuarenta y ocho coma ocho hercios, "
    "el deslastre automático desconectó novecientos treinta y un megavatios de demanda. "
    "Para estimar una pendiente, el relé compara dos lecturas y divide su diferencia "
    "por el tiempo transcurrido."
)
VOICES = ("ef_dora", "em_alex")


def main() -> None:
    model = MODEL_DIR / "kokoro-v1.0.onnx"
    voices = MODEL_DIR / "voices-v1.0.bin"
    if not model.is_file() or not voices.is_file():
        raise FileNotFoundError("Faltan los modelos locales de voz en models/tts/kokoro/")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    tts = Kokoro(str(model), str(voices))
    try:
        for voice in VOICES:
            audio, sample_rate = tts.create(
                TEXT,
                voice=voice,
                speed=0.95,
                lang="es",
            )
            target = OUTPUT_DIR / f"muestra_{voice}.wav"
            sf.write(target, audio, sample_rate, subtype="PCM_16")
            print(f"Generada: {target}")
    finally:
        tts.voices.close()


if __name__ == "__main__":
    main()
