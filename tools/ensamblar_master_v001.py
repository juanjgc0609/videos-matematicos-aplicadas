"""Concatena las nueve escenas de V001 en un máster 1080p30 con voz sincronizada."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIDEO_DIR = ROOT / "tmp" / "render_v001_final" / "videos" / "v001_revision" / "1080p30"
AUDIO_DIR = ROOT / "media" / "audio" / "V001_Andres_revision_ritmo"
OUT_DIR = ROOT / "media" / "masters"
STAGING = OUT_DIR / "V001_staging"
TIMING = AUDIO_DIR / "timing.json"
OUT = OUT_DIR / "V001_final_1080p30.mp4"
WIDTH, HEIGHT, FPS = 1920, 1080, 30
GAP = 0.18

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


def duration(path: Path, kind: str = "video") -> float:
    data = probe(path)
    stream = next(s for s in data["streams"] if s["codec_type"] == kind)
    return float(stream["duration"])


def make_gap(path: Path) -> None:
    run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", f"color=c=#08111f:s={WIDTH}x{HEIGHT}:r={FPS}:d={GAP}",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
        "-t", str(GAP), "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(path),
    ])


def main() -> None:
    timing = json.loads(TIMING.read_text(encoding="utf-8"))
    STAGING.mkdir(parents=True, exist_ok=True)
    segments: list[Path] = []
    scene_report = []
    for i, name in enumerate(SCENES, start=1):
        source = VIDEO_DIR / f"{name}.mp4"
        if not source.is_file():
            raise FileNotFoundError(f"Falta el render 1080p30 de escena {i}: {source}")
        streams = probe(source)["streams"]
        video = next((s for s in streams if s["codec_type"] == "video"), None)
        audio = next((s for s in streams if s["codec_type"] == "audio"), None)
        if video is None or audio is None:
            raise RuntimeError(f"La escena {i} debe tener imagen y narración: {source}")
        if int(video["width"]) != WIDTH or int(video["height"]) != HEIGHT:
            raise RuntimeError(f"Resolución inesperada en la escena {i}: {video['width']}x{video['height']}")
        if int(video["r_frame_rate"].split("/")[0]) != FPS:
            raise RuntimeError(f"FPS inesperados en la escena {i}: {video['r_frame_rate']}")
        segments.append(source)
        scene_report.append({
            "escena": i,
            "nombre": name,
            "duracion_video_s": round(float(video["duration"]), 3),
            "duracion_audio_s": round(float(audio["duration"]), 3),
            "voz_esperada_s": timing["escenas"][i - 1]["duracion_voz_y_pausas_s"],
        })
        if i < len(SCENES):
            gap = STAGING / f"separador_{i:02}.mp4"
            make_gap(gap)
            segments.append(gap)

    concat_list = STAGING / "lista_concat.txt"
    concat_list.write_text(
        "\n".join(f"file '{p.as_posix()}'" for p in segments) + "\n", encoding="utf-8"
    )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-map", "0:v:0", "-map", "0:a:0", "-vf", f"fps={FPS},scale={WIDTH}:{HEIGHT},setsar=1,format=yuv420p",
        "-fps_mode", "cfr", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", str(OUT),
    ])
    final = probe(OUT)
    report = {
        "video": str(OUT.relative_to(ROOT)).replace("\\", "/"),
        "titulo": "La integral: sumar lo que cambia",
        "voz": "Andrés",
        "codec_video": next(s["codec_name"] for s in final["streams"] if s["codec_type"] == "video"),
        "codec_audio": next(s["codec_name"] for s in final["streams"] if s["codec_type"] == "audio"),
        "resolucion": f"{WIDTH}x{HEIGHT}",
        "fps": FPS,
        "duracion_s": round(float(final["format"]["duration"]), 3),
        "subtitulos": False,
        "normalizacion_audio": "loudnorm -16 LUFS, true peak -1.5 dBTP",
        "pausa_entre_escenas_s": GAP,
        "escenas": scene_report,
    }
    report_path = OUT_DIR / "V001_reporte_master.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
