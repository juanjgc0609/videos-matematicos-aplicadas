"""Organiza los MP3 de Fish Audio y ajusta cada frase a los tiempos de V000."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import unicodedata
from pathlib import Path

import numpy as np
import soundfile as sf


ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path.home() / "Downloads"
SOURCE_TIMING = ROOT / "media" / "audio" / "V000_Alex" / "timing.json"
SOURCE_STINGER = ROOT / "media" / "audio" / "V000_Alex" / "cortinilla_original.wav"
OUT = ROOT / "media" / "audio" / "V000_Andres"
SOURCES = OUT / "fuente_mp3"
SAMPLE_RATE = 24_000
PARAGRAPH_GAP = 0.30
SCENE_GAP = 0.75
PRE_ROLLS = {2: 2.0}


def tokens(value: str) -> list[str]:
    value = re.sub(r"<[^>]+>", " ", value)
    value = unicodedata.normalize("NFKD", value)
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.findall(r"[a-z0-9]+", value.lower())


def filename_tokens(path: Path) -> list[str]:
    name = path.stem
    if "]-" in name:
        name = name.split("]-", 1)[1]
    return tokens(name)


def duration(path: Path) -> float:
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ], cwd=ROOT, text=True)
    return float(raw.strip())


def find_source(text: str, candidates: list[Path], used: set[Path]) -> Path:
    wanted = tokens(text)
    for count in (4, 3, 2):
        prefix = wanted[:count]
        matches = [
            path for path in candidates
            if path not in used and filename_tokens(path)[:count] == prefix
        ]
        if matches:
            return min(matches, key=lambda path: path.stat().st_mtime)
    raise FileNotFoundError(f"No encontré el MP3 para: {text[:100]}")


def convert(source: Path, target: Path, target_duration: float) -> tuple[float, float]:
    source_duration = duration(source)
    tempo = source_duration / target_duration
    if not 0.85 <= tempo <= 1.25:
        raise ValueError(f"Cambio de velocidad fuera de margen ({tempo:.3f}x): {source.name}")
    target.parent.mkdir(parents=True, exist_ok=True)
    audio_filter = (
        f"atempo={tempo:.8f},aresample={SAMPLE_RATE},"
        f"apad=pad_dur={target_duration:.6f},atrim=duration={target_duration:.6f}"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(source),
        "-af", audio_filter, "-ar", str(SAMPLE_RATE), "-ac", "1",
        "-c:a", "pcm_s16le", str(target),
    ], cwd=ROOT, check=True)
    return source_duration, tempo


def main() -> None:
    reference = json.loads(SOURCE_TIMING.read_text(encoding="utf-8"))
    candidates = sorted(DOWNLOADS.glob("Andrés*.mp3"), key=lambda path: path.stat().st_mtime)
    if not candidates:
        raise FileNotFoundError(f"No hay MP3 de Andrés en {DOWNLOADS}")

    OUT.mkdir(parents=True, exist_ok=True)
    SOURCES.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SOURCE_STINGER, OUT / "cortinilla_original.wav")
    used: set[Path] = set()
    master_parts: list[np.ndarray] = []
    scenes: list[dict[str, object]] = []
    cursor = 0.0
    paragraph_index = 0

    for old_scene in reference["escenas"]:
        scene_number = int(old_scene["escena"])
        pre_roll = PRE_ROLLS.get(scene_number, 0.0)
        if pre_roll:
            master_parts.append(np.zeros(round(pre_roll * SAMPLE_RATE), dtype=np.float32))
            cursor += pre_roll

        scene_parts: list[np.ndarray] = []
        paragraph_timings: list[dict[str, object]] = []
        for part_number, old_part in enumerate(old_scene["partes"], start=1):
            source = find_source(str(old_part["texto"]), candidates, used)
            used.add(source)
            source_copy = SOURCES / f"escena_{scene_number:02}_parte_{part_number:02}.mp3"
            shutil.copy2(source, source_copy)

            filename = f"escena_{scene_number:02}_parte_{part_number:02}.wav"
            output = OUT / filename
            target_duration = float(old_part["duracion_s"])
            source_duration, tempo = convert(source, output, target_duration)
            samples, sample_rate = sf.read(output, dtype="float32")
            if sample_rate != SAMPLE_RATE:
                raise ValueError(f"Tasa de muestreo incorrecta: {output}")

            start = cursor
            end = start + target_duration
            part_record = {
                **old_part,
                "archivo": filename,
                "mp3_fuente": str(source_copy.relative_to(ROOT)).replace("\\", "/"),
                "duracion_fuente_s": round(source_duration, 3),
                "factor_atempo": round(tempo, 5),
                "inicio_s": round(start, 3),
                "fin_s": round(end, 3),
                "duracion_s": round(target_duration, 3),
            }
            paragraph_timings.append(part_record)
            scene_parts.append(samples)
            master_parts.append(samples)
            cursor = end

            gap = np.zeros(round(PARAGRAPH_GAP * SAMPLE_RATE), dtype=np.float32)
            scene_parts.append(gap)
            master_parts.append(gap)
            cursor += PARAGRAPH_GAP
            paragraph_index += 1

        combined = np.concatenate(scene_parts) if scene_parts else np.zeros(0, dtype=np.float32)
        scene_filename = f"escena_{scene_number:02}.wav"
        sf.write(OUT / scene_filename, combined, SAMPLE_RATE, subtype="PCM_16")
        scenes.append({
            "escena": scene_number,
            "titulo": old_scene["titulo"],
            "archivo": scene_filename,
            "duracion_s": round(len(combined) / SAMPLE_RATE, 3),
            "pre_roll_s": pre_roll,
            "partes": paragraph_timings,
        })

        scene_gap = np.zeros(round(SCENE_GAP * SAMPLE_RATE), dtype=np.float32)
        master_parts.append(scene_gap)
        cursor += SCENE_GAP

    master = np.concatenate(master_parts)
    sf.write(OUT / "narracion_completa.wav", master, SAMPLE_RATE, subtype="PCM_16")
    timing = {
        "voz": "Andrés",
        "servicio": "Fish Audio",
        "modelo": "Fish Audio Drama 3 Creative",
        "estilo": "Curiosa, ágil, clara",
        "idioma": "es",
        "metodo_sincronizacion": "atempo por fragmento para conservar los puntos de animación existentes",
        "sample_rate": SAMPLE_RATE,
        "duracion_total_s": round(len(master) / SAMPLE_RATE, 3),
        "ajustes": {"pausa_entre_partes_s": PARAGRAPH_GAP, "pausa_entre_escenas_s": SCENE_GAP},
        "escenas": scenes,
    }
    (OUT / "timing.json").write_text(
        json.dumps(timing, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    unused = [path.name for path in candidates if path not in used]
    print(json.dumps({
        "fragmentos_importados": paragraph_index,
        "fragmentos_sin_uso": unused,
        "duracion_total_s": timing["duracion_total_s"],
        "factor_atempo_min": round(min(part["factor_atempo"] for scene in scenes for part in scene["partes"]), 5),
        "factor_atempo_max": round(max(part["factor_atempo"] for scene in scenes for part in scene["partes"]), 5),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
