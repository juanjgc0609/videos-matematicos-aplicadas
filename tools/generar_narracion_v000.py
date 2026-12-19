"""Sintetiza la narración de V000 por párrafos y prepara subtítulos sincronizados."""

from __future__ import annotations

import json
import re
import textwrap
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro


ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models" / "tts" / "kokoro"
SCRIPT_PATH = ROOT / "videos" / "Matematicas_Aplicadas_I" / "V000_piloto" / "guion.md"
OUTPUT_DIR = ROOT / "media" / "audio" / "V000_Alex"
VOICE = "em_alex"
LANG = "es"
SPEED = 0.95
PARAGRAPH_GAP = 0.30
SCENE_GAP = 0.75
SCENE_PRE_ROLLS = {2: 2.0}  # cortinilla original antes de la presentación del curso


def extract_narration(script: str) -> list[tuple[int, str, list[str]]]:
    sections = re.split(r"(?m)^##\s+(\d+)\.\s+(.+)$", script)
    result: list[tuple[int, str, list[str]]] = []
    for i in range(1, len(sections), 3):
        number = int(sections[i])
        title = sections[i + 1].strip()
        body = sections[i + 2]
        match = re.search(
            r"\*\*Narración\*\*\s*\n([\s\S]*?)(?=\n\*\*Visual(?: y sonido)?\*\*)",
            body,
        )
        if not match:
            raise ValueError(f"No se encontró el bloque de narración de la sección {number}: {title}")
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", match.group(1)) if p.strip()]
        result.append((number, title, paragraphs))
    if len(result) != 8:
        raise ValueError(f"Se esperaban 8 escenas narradas; se encontraron {len(result)}")
    return result


def srt_time(seconds: float) -> str:
    millis = round(seconds * 1000)
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    whole_seconds, millis = divmod(millis, 1000)
    return f"{hours:02}:{minutes:02}:{whole_seconds:02},{millis:03}"


def main() -> None:
    model_path = MODEL_DIR / "kokoro-v1.0.onnx"
    voice_path = MODEL_DIR / "voices-v1.0.bin"
    if not model_path.is_file() or not voice_path.is_file():
        raise FileNotFoundError("Faltan modelos locales en models/tts/kokoro/")

    scenes = extract_narration(SCRIPT_PATH.read_text(encoding="utf-8"))
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    tts = Kokoro(str(model_path), str(voice_path))
    subtitle_entries: list[tuple[float, float, str]] = []
    timings: list[dict[str, object]] = []
    master_parts: list[np.ndarray] = []
    sample_rate: int | None = None
    cursor = 0.0

    try:
        for scene_number, title, paragraphs in scenes:
            pre_roll = SCENE_PRE_ROLLS.get(scene_number, 0.0)
            if pre_roll:
                silence = np.zeros(round(pre_roll * (sample_rate or 24_000)), dtype=np.float32)
                master_parts.append(silence)
                cursor += pre_roll
            scene_parts: list[np.ndarray] = []
            paragraph_timings: list[dict[str, object]] = []
            for paragraph_number, paragraph in enumerate(paragraphs, start=1):
                audio, sr = tts.create(paragraph, voice=VOICE, speed=SPEED, lang=LANG)
                audio = np.asarray(audio, dtype=np.float32)
                if sample_rate is not None and sr != sample_rate:
                    raise ValueError("La tasa de muestreo cambió entre fragmentos")
                sample_rate = sr

                filename = f"escena_{scene_number:02}_parte_{paragraph_number:02}.wav"
                sf.write(OUTPUT_DIR / filename, audio, sr, subtype="PCM_16")
                duration = len(audio) / sr
                start = cursor
                end = start + duration
                subtitle = "\n".join(textwrap.wrap(paragraph, width=42))
                subtitle_entries.append((start, end, subtitle))
                paragraph_timings.append({
                    "archivo": filename,
                    "inicio_s": round(start, 3),
                    "fin_s": round(end, 3),
                    "duracion_s": round(duration, 3),
                    "texto": paragraph,
                })
                scene_parts.append(audio)
                cursor = end
                gap = np.zeros(round(PARAGRAPH_GAP * sr), dtype=np.float32)
                scene_parts.append(gap)
                master_parts.append(audio)
                master_parts.append(gap)
                cursor += PARAGRAPH_GAP

            combined_scene = np.concatenate(scene_parts) if scene_parts else np.array([], dtype=np.float32)
            scene_filename = f"escena_{scene_number:02}.wav"
            sf.write(OUTPUT_DIR / scene_filename, combined_scene, sample_rate, subtype="PCM_16")
            timings.append({
                "escena": scene_number,
                "titulo": title,
                "archivo": scene_filename,
                "duracion_s": round(len(combined_scene) / sample_rate, 3),
                "partes": paragraph_timings,
            })

            scene_silence = np.zeros(round(SCENE_GAP * sample_rate), dtype=np.float32)
            master_parts.append(scene_silence)
            cursor += SCENE_GAP
            print(f"Escena {scene_number:02}: {len(paragraphs)} fragmentos, {len(combined_scene)/sample_rate:.1f} s")
    finally:
        tts.voices.close()

    master = np.concatenate(master_parts)
    sf.write(OUTPUT_DIR / "narracion_completa.wav", master, sample_rate, subtype="PCM_16")
    (OUTPUT_DIR / "timing.json").write_text(
        json.dumps({
            "voz": VOICE,
            "idioma": LANG,
            "velocidad": SPEED,
            "sample_rate": sample_rate,
            "duracion_total_s": round(len(master) / sample_rate, 3),
            "escenas": timings,
        }, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    srt = []
    for index, (start, end, text) in enumerate(subtitle_entries, start=1):
        srt.append(f"{index}\n{srt_time(start)} --> {srt_time(end)}\n{text}")
    (OUTPUT_DIR / "subtitulos.srt").write_text("\n\n".join(srt) + "\n", encoding="utf-8")
    print(f"Duración de narración: {len(master)/sample_rate/60:.2f} min")
    print(f"Audio maestro: {OUTPUT_DIR / 'narracion_completa.wav'}")


if __name__ == "__main__":
    main()
