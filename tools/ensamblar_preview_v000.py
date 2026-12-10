"""Integra las ocho escenas de V000 en un corte de revisión sin subtítulos."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VIDEO_ROOT = ROOT / "media" / "videos"
OUT_DIR = ROOT / "media" / "preview"
STAGING = OUT_DIR / "staging"
TIMING = ROOT / "media" / "audio" / "V000_Andres" / "timing.json"
GAP = 0.75
FPS = 15
WIDTH, HEIGHT = 854, 480

SCENES = [
    (1, "escena_01/480p15/HookRedBritanica.mp4"),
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


def stream_duration(path: Path, stream_type: str) -> float:
    data = probe(path)
    stream = next(stream for stream in data["streams"] if stream["codec_type"] == stream_type)
    return float(stream["duration"])


def normalize_scene(source: Path, output: Path, duration: float, source_video_duration: float) -> float:
    visual_tempo = duration / source_video_duration
    video_filter = (
        f"fps={FPS},scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease,"
        f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=black,"
        f"setpts=PTS*{visual_tempo:.8f},tpad=stop_mode=clone:stop_duration=4,"
        f"trim=duration={duration:.6f},setpts=PTS-STARTPTS"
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
    return visual_tempo


def make_gap(output: Path) -> None:
    run([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"color=c=#08111f:s={WIDTH}x{HEIGHT}:r={FPS}:d={GAP}",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
        "-t", str(GAP), "-c:v", "libx264", "-preset", "veryfast", "-crf", "25",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(output),
    ])


def main() -> None:
    if not TIMING.is_file():
        raise FileNotFoundError(f"Falta la sincronización de voz: {TIMING}")
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    STAGING.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    segments: list[Path] = []
    offsets: dict[int, float] = {}
    durations: dict[int, float] = {}
    source_video_durations: dict[int, float] = {}
    visual_tempos: dict[int, float] = {}
    cursor = 0.0
    scene_timings = {int(scene["escena"]): scene for scene in timing["escenas"]}
    for number, relative in SCENES:
        source = VIDEO_ROOT / relative
        if not source.is_file():
            raise FileNotFoundError(f"Falta el render de la escena {number}: {source}")
        scene_timing = scene_timings[number]
        duration = float(scene_timing["duracion_s"]) + float(scene_timing.get("pre_roll_s", 0.0))
        source_video_duration = stream_duration(source, "video")
        durations[number] = duration
        source_video_durations[number] = round(source_video_duration, 3)
        offsets[number] = cursor
        normalized = STAGING / f"escena_{number:02}.mp4"
        visual_tempos[number] = round(
            normalize_scene(source, normalized, duration, source_video_duration), 5
        )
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

    final = OUT_DIR / "V000_primer_corte_revision.mp4"
    run([
        "ffmpeg", "-y", "-i", str(silent_mix),
        "-map", "0:v:0", "-map", "0:a:0",
        "-c:v", "copy", "-c:a", "copy",
        "-movflags", "+faststart", str(final),
    ])

    report = {
        "video": str(final.relative_to(ROOT)),
        "subtitulos_incrustados": False,
        "pista_de_subtitulos": False,
        "resolucion": f"{WIDTH}x{HEIGHT}",
        "fps": FPS,
        "normalizacion_de_revision": "loudnorm -16 LUFS integrados, pico verdadero máximo -1.5 dBTP (una pasada)",
        "voz": timing["voz"],
        "duracion_narracion_s": timing["duracion_total_s"],
        "separacion_escenas_s": GAP,
        "duracion_aproximada_s": round(cursor, 3),
        "duraciones_por_escena_s": durations,
        "duraciones_video_original_s": source_video_durations,
        "factor_tiempo_visual_por_escena": visual_tempos,
    }
    report_path = OUT_DIR / "reporte_preview.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
