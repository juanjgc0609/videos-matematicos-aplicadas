"""Ensambla el máster de V000 en 1080p30 sin subtítulos."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VIDEO_ROOT = ROOT / "media" / "videos"
OUT_DIR = ROOT / "media" / "masters"
STAGING = OUT_DIR / "staging"
TIMING = ROOT / "media" / "audio" / "V000_Andres" / "timing.json"
GAP = 0.75
FPS = 30
WIDTH, HEIGHT = 1920, 1080

SCENES = [
    (1, "escena_01/1080p30/HookRedBritanica.mp4"),
    (2, "escena_02/1080p30/IdentidadCurso.mp4"),
    (3, "escena_03/1080p30/SecanteAlaDecision.mp4"),
    (4, "escena_04/1080p30/SeisAplicaciones.mp4"),
    (5, "escena_05/1080p30/CasoRedBritanica.mp4"),
    (6, "escena_06/1080p30/CasosYPromedioSemanal.mp4"),
    (7, "escena_07/1080p30/CompromisoDeError.mp4"),
    (8, "escena_08/1080p30/CierreYLaboratorio.mp4"),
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


def normalize_scene(source: Path, output: Path, duration: float, source_duration: float) -> float:
    visual_tempo = duration / source_duration
    video_filter = (
        f"fps={FPS},scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease,"
        f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1,"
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
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(output),
    ])
    return visual_tempo


def make_gap(output: Path) -> None:
    run([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"color=c=#08111f:s={WIDTH}x{HEIGHT}:r={FPS}:d={GAP}",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
        "-t", str(GAP), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(output),
    ])


def main() -> None:
    if not TIMING.is_file():
        raise FileNotFoundError(f"Falta la sincronización de voz: {TIMING}")
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    STAGING.mkdir(parents=True, exist_ok=True)

    segments: list[Path] = []
    durations: dict[int, float] = {}
    source_durations: dict[int, float] = {}
    visual_tempos: dict[int, float] = {}
    scene_timings = {int(scene["escena"]): scene for scene in timing["escenas"]}
    cursor = 0.0
    for number, relative in SCENES:
        source = VIDEO_ROOT / relative
        if not source.is_file():
            raise FileNotFoundError(f"Falta el render de alta resolución de la escena {number}: {source}")
        scene_timing = scene_timings[number]
        duration = float(scene_timing["duracion_s"]) + float(scene_timing.get("pre_roll_s", 0.0))
        source_duration = stream_duration(source, "video")
        durations[number] = round(duration, 3)
        source_durations[number] = round(source_duration, 3)
        normalized = STAGING / f"escena_{number:02}.mp4"
        visual_tempos[number] = round(normalize_scene(source, normalized, duration, source_duration), 5)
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
    output = OUT_DIR / "V000_final_1080p30.mp4"
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-map", "0:v:0", "-map", "0:a:0",
        "-vf", f"fps={FPS},format=yuv420p", "-fps_mode", "cfr",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(output),
    ])

    report = {
        "video": str(output.relative_to(ROOT)),
        "voz": timing["voz"],
        "resolucion": f"{WIDTH}x{HEIGHT}",
        "fps": FPS,
        "duracion_narracion_s": timing["duracion_total_s"],
        "duracion_aproximada_s": round(cursor, 3),
        "subtitulos_incrustados": False,
        "pista_de_subtitulos": False,
        "normalizacion_de_audio": "loudnorm I=-16 LUFS, TP=-1.5 dBTP, LRA=11",
        "duraciones_por_escena_s": durations,
        "duraciones_renders_fuente_s": source_durations,
        "factor_tiempo_visual_por_escena": visual_tempos,
    }
    report_path = OUT_DIR / "reporte_master.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
