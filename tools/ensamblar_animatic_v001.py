"""Ensambla un animatic visual silencioso de V001 para revisión."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VIDEO_DIR = ROOT / "media" / "videos" / "v001_revision" / "720p30"
VIDEO_DIR_REVISED = ROOT / "media" / "videos" / "v001_revision" / "videos" / "v001_revision" / "1080p30"
TEXTS = ROOT / "videos" / "Matematicas_Aplicadas_I" / "V001_sumas_riemann" / "voz_textos_revision.json"
OUT = ROOT / "media" / "videos" / "v001_revision" / "V001_animatic_visual_sin_voz_revision8_720p30.mp4"
STAGING = ROOT / "media" / "videos" / "v001_revision" / "staging_revision8"
SCENES = [
    "ViajeConstante",
    "MapaAplicaciones",
    "PartirElTiempo",
    "BrechaSeCierra",
    "IntegralDefinida",
    "DemandaElectrica",
    "TanqueCondicionInicial",
    "PoblacionNoMonotona",
    "CierreAplicacionesLaboratorio",
]
FPS = 30
WPM = 122
PRE_ROLL = {2: 1.9}
END_HOLD = {2: 2.0}
TAIL = 0.25


def run(args: list[str]) -> None:
    subprocess.run(args, cwd=ROOT, check=True)


def duration(path: Path) -> float:
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        cwd=ROOT,
    )
    return float(json.loads(raw)["format"]["duration"])


def main() -> None:
    rows = json.loads(TEXTS.read_text(encoding="utf-8"))
    if len(rows) != len(SCENES):
        raise ValueError("Debe haber un fragmento de narración por escena.")

    STAGING.mkdir(parents=True, exist_ok=True)
    segments: list[Path] = []
    report = []
    for index, (row, name) in enumerate(zip(rows, SCENES), start=1):
        source = VIDEO_DIR / f"{name}.mp4"
        # Scenes revised in this pass were re-rendered at 1080p; the assembly
        # normalizes all shots to the 720p review format below.
        revised_source = VIDEO_DIR_REVISED / f"{name}.mp4"
        if revised_source.is_file():
            source = revised_source
        if not source.is_file():
            raise FileNotFoundError(source)
        words = len(re.findall(r"[\wáéíóúñ]+", row["texto"], re.IGNORECASE))
        target = words * 60 / WPM + PRE_ROLL.get(index, 0.0) + END_HOLD.get(index, 0.0) + TAIL
        actual = duration(source)
        motion_target = target - END_HOLD.get(index, 0.0)
        # PTS is multiplied by target/source duration: values > 1 slow the shot;
        # values < 1 speed it up. The prior inverse truncated shots at `trim`.
        time_scale = motion_target / actual
        normalized = STAGING / f"escena_{index:02}.mp4"
        run([
            "ffmpeg", "-y", "-v", "error", "-i", str(source), "-an", "-sn", "-dn",
            "-vf", (f"setpts=PTS*{time_scale:.8f},fps={FPS},scale=1280:720,setsar=1,"
                    f"tpad=stop_mode=clone:stop_duration={END_HOLD.get(index, 0.0):.6f},"
                    f"trim=duration={target:.6f},"
                    "setpts=PTS-STARTPTS,format=yuv420p"),
            "-t", f"{target:.6f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
            "-r", str(FPS), "-movflags", "+faststart", str(normalized),
        ])
        segments.append(normalized)
        report.append({"escena": index, "nombre": name, "palabras": words,
                       "duracion_objetivo_s": round(target, 3), "duracion_render_s": round(actual, 3),
                       "escala_temporal": round(time_scale, 4),
                       "pausa_final_s": END_HOLD.get(index, 0.0)})

    concat_list = STAGING / "lista_concat.txt"
    concat_list.write_text("\n".join(f"file '{path.as_posix()}'" for path in segments) + "\n", encoding="utf-8")
    run([
        "ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-map", "0:v:0", "-an", "-sn", "-dn", "-vf", f"fps={FPS},scale=1280:720,setsar=1,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-r", str(FPS),
        "-movflags", "+faststart", str(OUT),
    ])

    probe = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(OUT)], cwd=ROOT
    ))
    video = next(s for s in probe["streams"] if s["codec_type"] == "video")
    if any(s["codec_type"] in {"audio", "subtitle"} for s in probe["streams"]):
        raise RuntimeError("El animatic de revisión debe ser silencioso y no tener subtítulos.")
    result = {
        "archivo": str(OUT.relative_to(ROOT)).replace("\\", "/"),
        "duracion_s": round(float(probe["format"]["duration"]), 3),
        "resolucion": f"{video['width']}x{video['height']}",
        "fps": video["r_frame_rate"],
        "audio": False,
        "subtitulos": False,
        "escenas": report,
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
