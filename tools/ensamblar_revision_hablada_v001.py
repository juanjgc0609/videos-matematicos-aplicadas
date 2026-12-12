"""Ensambla la revisión hablada V001 en 720p, ajustando cada escena a su voz."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RENDER_DIR = ROOT / "tmp/render_v001_phrase_timed/videos/v001_revision/720p30"
AUDIO_DIR = ROOT / "media/audio/V001_Andres_revision_ritmo"
TIMING = AUDIO_DIR / "timing.json"
STAGING = ROOT / "media/videos/v001_revision/staging_hablada"
OUT = ROOT / "media/videos/v001_revision/V001_revision_hablada_720p30.mp4"
FPS = 30
WIDTH, HEIGHT = 1280, 720
GAP = 0.18
TAIL = 0.05
SCENES = [
    "ViajeConstante", "MapaAplicaciones", "PartirElTiempo", "BrechaSeCierra",
    "IntegralDefinida", "DemandaElectrica", "TanqueCondicionInicial",
    "PoblacionNoMonotona", "CierreAplicacionesLaboratorio",
]


def run(args: list[str]) -> None:
    subprocess.run(args, cwd=ROOT, check=True)


def probe(path: Path) -> dict:
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        cwd=ROOT,
    )
    return json.loads(raw)


def stream_duration(path: Path, kind: str) -> float:
    data = probe(path)
    stream = next(s for s in data["streams"] if s["codec_type"] == kind)
    return float(stream["duration"])


def make_gap(path: Path) -> None:
    run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", f"color=c=#071321:s={WIDTH}x{HEIGHT}:r={FPS}:d={GAP}",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono",
        "-t", str(GAP), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
        "-shortest", "-movflags", "+faststart", str(path),
    ])


def main() -> None:
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    STAGING.mkdir(parents=True, exist_ok=True)
    segments: list[Path] = []
    report = []

    for i, name in enumerate(SCENES, start=1):
        source = RENDER_DIR / f"{name}.mp4"
        if not source.is_file():
            raise FileNotFoundError(source)
        streams = probe(source)["streams"]
        video = next((s for s in streams if s["codec_type"] == "video"), None)
        audio = next((s for s in streams if s["codec_type"] == "audio"), None)
        if video is None or audio is None:
            raise RuntimeError(f"La escena {i} debe incluir video y voz: {source}")

        video_s = float(video["duration"])
        audio_s = float(audio["duration"])
        target_s = audio_s + TAIL
        speed_factor = target_s / video_s
        normalized = STAGING / f"escena_{i:02}.mp4"
        run([
            "ffmpeg", "-y", "-v", "error", "-i", str(source),
            "-filter_complex",
            (f"[0:v]setpts=PTS*{speed_factor:.9f},fps={FPS},"
             f"tpad=stop_mode=clone:stop_duration={TAIL:.6f},"
             f"trim=duration={target_s:.6f},setpts=PTS-STARTPTS,"
             f"scale={WIDTH}:{HEIGHT},setsar=1,format=yuv420p[v];"
             f"[0:a]aresample=48000,apad=pad_dur={TAIL:.6f},"
             f"atrim=duration={target_s:.6f},asetpts=PTS-STARTPTS[a]"),
            "-map", "[v]", "-map", "[a]", "-t", f"{target_s:.6f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
            "-movflags", "+faststart", str(normalized),
        ])
        segments.append(normalized)
        voice_row = timing["escenas"][i - 1]
        report.append({
            "escena": i,
            "nombre": name,
            "narracion": voice_row["texto"],
            "video_render_original_s": round(video_s, 3),
            "voz_render_s": round(audio_s, 3),
            "video_final_objetivo_s": round(target_s, 3),
            "factor_tiempo_visual": round(speed_factor, 4),
            "preroll_narracion_s": voice_row["pre_roll_s"],
        })

        if i < len(SCENES):
            gap = STAGING / f"separador_{i:02}.mp4"
            make_gap(gap)
            segments.append(gap)

    concat_list = STAGING / "lista_concat.txt"
    concat_list.write_text(
        "\n".join(f"file '{path.as_posix()}'" for path in segments) + "\n", encoding="utf-8"
    )
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-map", "0:v:0", "-map", "0:a:0",
        "-vf", f"fps={FPS},scale={WIDTH}:{HEIGHT},setsar=1,format=yuv420p",
        "-fps_mode", "cfr", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
        "-movflags", "+faststart", str(OUT),
    ])

    final = probe(OUT)
    video = next(s for s in final["streams"] if s["codec_type"] == "video")
    audio = next(s for s in final["streams"] if s["codec_type"] == "audio")
    if any(s["codec_type"] == "subtitle" for s in final["streams"]):
        raise RuntimeError("La revisión no debe tener subtítulos.")
    actual_total = float(final["format"]["duration"])
    expected_total = sum(row["voz_render_s"] for row in report) + len(report) * TAIL + (len(report) - 1) * GAP
    if abs(actual_total - expected_total) > 0.15:
        raise RuntimeError(f"Duración total inesperada: {actual_total:.3f} frente a {expected_total:.3f} s")

    result = {
        "archivo": str(OUT.relative_to(ROOT)).replace("\\", "/"),
        "duracion_total_s": round(actual_total, 3),
        "resolucion": f"{video['width']}x{video['height']}",
        "fps": video["r_frame_rate"],
        "codec_video": video["codec_name"],
        "codec_audio": audio["codec_name"],
        "subtitulos": False,
        "pausa_entre_escenas_s": GAP,
        "cola_visual_por_escena_s": TAIL,
        "escenas": report,
    }
    (OUT.with_suffix(".json")).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
