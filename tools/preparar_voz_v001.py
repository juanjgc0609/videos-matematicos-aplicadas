"""Importa los MP3 elegidos de Andrés y prepara la voz de V001 para Manim."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path.home() / "Downloads"
VIDEO = ROOT / "videos" / "V001_sumas_riemann"
OUT = ROOT / "media" / "audio" / "V001_Andres"
SOURCE_DIR = OUT / "fuente_mp3"
RATE = 24_000
SCENE_GAP = 0.28
PRE_ROLL = 1.9


def tokens(text: str) -> list[str]:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.findall(r"[a-z0-9]+", text.lower())


def voice_paragraphs() -> list[tuple[int, str]]:
    source = (VIDEO / "guion.md").read_text(encoding="utf-8")
    chunks = re.findall(r"\*\*Narración\*\*\s+(.+?)(?=\n\n\*\*Visual\*\*)", source, re.S)
    return [(i, re.sub(r"\s+", " ", chunk).strip()) for i, chunk in enumerate(chunks, start=1)]


def audio_duration(path: Path) -> float:
    raw = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ], cwd=ROOT, text=True)
    return float(raw.strip())


def find_mp3(text: str, candidates: list[Path], used: set[Path]) -> Path:
    wanted = tokens(text)
    scored: list[tuple[int, float, Path]] = []
    for path in candidates:
        if path in used:
            continue
        stem = path.stem
        # Fish names files as Andrés-date-time-first-words-of-the-text.
        parts = stem.split("-", 6)
        filename_text = parts[6] if len(parts) >= 7 else stem
        filename_text = re.sub(r"\([^)]*\)", "-", filename_text)
        available = tokens(filename_text)
        common = 0
        for a, b in zip(wanted, available):
            if a != b:
                break
            common += 1
        if common >= 4:
            scored.append((common, path.stat().st_mtime, path))
    if not scored:
        raise FileNotFoundError(f"No encontré un MP3 de Andrés para: {text[:80]}")
    scored.sort(key=lambda row: (row[0], row[1]), reverse=True)
    return scored[0][2]


def main() -> None:
    paragraphs = voice_paragraphs()
    candidates = list(DOWNLOADS.glob("Andrés*.mp3")) + list(DOWNLOADS.glob("Andres*.mp3"))
    if len(paragraphs) != 8:
        raise ValueError(f"Se esperaban ocho fragmentos, encontré {len(paragraphs)}")
    OUT.mkdir(parents=True, exist_ok=True)
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    used: set[Path] = set()
    records = []
    cursor = 0.0
    for scene, text in paragraphs:
        source = find_mp3(text, candidates, used)
        used.add(source)
        copied = SOURCE_DIR / f"escena_{scene:02}.mp3"
        target = OUT / f"escena_{scene:02}.wav"
        shutil.copy2(source, copied)
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", str(copied),
            "-af", f"aresample={RATE},apad=pad_dur=0.20,atrim=duration={audio_duration(copied)+0.20:.6f}",
            "-ar", str(RATE), "-ac", "1", "-c:a", "pcm_s16le", str(target),
        ], cwd=ROOT, check=True)
        duration = audio_duration(target)
        pre_roll = PRE_ROLL if scene == 2 else 0.0
        records.append({
            "escena": scene,
            "archivo": target.name,
            "fuente_mp3": str(copied.relative_to(ROOT)).replace("\\", "/"),
            "voz": "Andrés",
            "modelo": "Fish Audio S1, free tier",
            "duracion_voz_s": round(duration, 3),
            "pre_roll_s": pre_roll,
            "inicio_s": round(cursor + pre_roll, 3),
            "fin_s": round(cursor + pre_roll + duration, 3),
            "texto": text,
        })
        cursor += pre_roll + duration + SCENE_GAP

    timing = {
        "video": "V001",
        "voz": "Andrés",
        "servicio": "Fish Audio",
        "modelo": "Fish Audio S1 (plan gratuito)",
        "estilo": "curioso, ágil, claro y enérgico; énfasis y pausas automáticas",
        "sample_rate": RATE,
        "pausa_entre_escenas_s": SCENE_GAP,
        "duracion_aproximada_s": round(cursor - SCENE_GAP, 3),
        "escenas": records,
    }
    (OUT / "timing.json").write_text(json.dumps(timing, indent=2, ensure_ascii=False), encoding="utf-8")
    (VIDEO / "voz_textos.json").write_text(json.dumps([
        {"escena": scene, "texto": text} for scene, text in paragraphs
    ], indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({
        "escenas_importadas": len(records),
        "duracion_voz_s": round(sum(r["duracion_voz_s"] for r in records), 3),
        "duracion_estimada_s": timing["duracion_aproximada_s"],
        "creditos_no_usados_fuente": [p.name for p in candidates if p not in used],
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
