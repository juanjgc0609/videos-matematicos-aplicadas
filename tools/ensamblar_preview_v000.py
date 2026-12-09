"""Integra las ocho escenas de V000 en un corte de revisión con subtítulos."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VIDEO_ROOT = ROOT / "media" / "videos"
OUT_DIR = ROOT / "media" / "preview"
STAGING = OUT_DIR / "staging"
TIMING = ROOT / "media" / "audio" / "V000_Alex" / "timing.json"
GAP = 0.75
FPS = 15
WIDTH, HEIGHT = 854, 480

SCENES = [
    (1, "escena_01/480p30/HookRedBritanica.mp4"),
    (2, "escena_02/480p15/IdentidadCurso.mp4"),
    (3, "escena_03/480p15/SecanteAlaDecision.mp4"),
    (4, "escena_04/480p15/SeisAplicaciones.mp4"),
    (5, "escena_05/480p15/CasoRedBritanica.mp4"),
    (6, "escena_06/480p15/CasosYPromedioSemanal.mp4"),
    (7, "escena_07/480p15/CompromisoDeError.mp4"),
    (8, "escena_08/480p15/CierreYLaboratorio.mp4"),
]


def run(args: list[str]) -> None:
    subprocess.run(args, cwd=ROOT, check=True)


def probe(path: Path) -> dict:
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)], cwd=ROOT
    )
    return json.loads(raw)


def duration_of_audio(path: Path) -> float:
    data = probe(path)
    audio = next(stream for stream in data["streams"] if stream["codec_type"] == "audio")
    return float(audio["duration"])


def normalize_scene(source: Path, output: Path, duration: float) -> None:
    video_filter = (
        f"fps={FPS},scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease,"
        f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=black,"
        f"tpad=stop_mode=clone:stop_duration=4,trim=duration={duration:.6f},setpts=PTS-STARTPTS"
    )
    audio_filter = (
        f"aresample=48000,apad=pad_dur={duration:.6f},"
        f"atrim=duration={duration:.6f},asetpts=PTS-STARTPTS"
    )
    run([
        "ffmpeg", "-y", "-i", str(source),
        "-vf", video_filter, "-af", audio_filter,
        "-t", f"{duration:.6f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(output),
    ])


def make_gap(output: Path) -> None:
    run([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"color=c=#08111f:s={WIDTH}x{HEIGHT}:r={FPS}:d={GAP}",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
        "-t", str(GAP), "-c:v", "libx264", "-preset", "veryfast", "-crf", "25",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(output),
    ])


def srt_time(seconds: float) -> str:
    millis = round(seconds * 1000)
    hours, millis = divmod(millis, 3_600_000)
    minutes, millis = divmod(millis, 60_000)
    whole, millis = divmod(millis, 1000)
    return f"{hours:02}:{minutes:02}:{whole:02},{millis:03}"


def write_subtitles(timing: dict, offsets: dict[int, float], out_path: Path) -> None:
    rows: list[tuple[float, float, str]] = []
    for scene in timing["escenas"]:
        number = int(scene["escena"])
        first_part_time = float(scene["partes"][0]["inicio_s"])
        scene_origin = first_part_time - (2.0 if number == 2 else 0.0)
        for part in scene["partes"]:
            start = offsets[number] + float(part["inicio_s"]) - scene_origin
            end = offsets[number] + float(part["fin_s"]) - scene_origin
            rows.append((start, end, str(part["texto"])))
    blocks = []
    for index, (start, end, text) in enumerate(rows, 1):
        blocks.append(f"{index}\n{srt_time(start)} --> {srt_time(end)}\n{text}")
    out_path.write_text("\n\n".join(blocks) + "\n", encoding="utf-8-sig")


def main() -> None:
    if not TIMING.is_file():
        raise FileNotFoundError(f"Falta la sincronización de voz: {TIMING}")
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    STAGING.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    segments: list[Path] = []
    offsets: dict[int, float] = {}
    durations: dict[int, float] = {}
    cursor = 0.0
    for number, relative in SCENES:
        source = VIDEO_ROOT / relative
        if not source.is_file():
            raise FileNotFoundError(f"Falta el render de la escena {number}: {source}")
        duration = duration_of_audio(source)
        durations[number] = duration
        offsets[number] = cursor
        normalized = STAGING / f"escena_{number:02}.mp4"
        normalize_scene(source, normalized, duration)
        segments.append(normalized)
        cursor += duration

        gap = STAGING / f"separador_{number:02}.mp4"
        make_gap(gap)
        segments.append(gap)
        cursor += GAP

    concat_list = STAGING / "lista_concat.txt"
    concat_list.write_text(
        "\n".join(f"file '{path.as_posix()}'" for path in segments) + "\n",
        encoding="utf-8",
    )
    silent_mix = OUT_DIR / "V000_preview_sin_subtitulos.mp4"
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(silent_mix),
    ])

    srt = OUT_DIR / "V000_preview.srt"
    write_subtitles(timing, offsets, srt)
    final = OUT_DIR / "V000_primer_corte_revision.mp4"
    run([
        "ffmpeg", "-y", "-i", str(silent_mix), "-i", str(srt),
        "-map", "0:v:0", "-map", "0:a:0", "-map", "1:s:0",
        "-c:v", "copy", "-c:a", "copy", "-c:s", "mov_text",
        "-metadata:s:s:0", "language=spa", "-movflags", "+faststart", str(final),
    ])

    report = {
        "video": str(final.relative_to(ROOT)),
        "subtitulos": str(srt.relative_to(ROOT)),
        "resolucion": f"{WIDTH}x{HEIGHT}",
        "fps": FPS,
        "normalizacion_de_revision": "loudnorm -16 LUFS integrados, pico verdadero máximo -1.5 dBTP (una pasada)",
        "separacion_escenas_s": GAP,
        "duracion_aproximada_s": round(cursor, 3),
        "duraciones_por_escena_s": durations,
    }
    report_path = OUT_DIR / "reporte_preview.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
