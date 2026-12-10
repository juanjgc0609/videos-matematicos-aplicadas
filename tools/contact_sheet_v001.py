"""Crea una hoja de revisión visual a partir de renders Manim."""

from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
RENDER = ROOT / "tmp" / "render_v001_preview" / "videos" / "riemann" / "480p15"
OUT = ROOT / "tmp" / "v001_contacto.jpg"
SCENES = [
    "HookMedidor", "IdentidadCurso", "TasaAIntegral", "CondicionInicial",
    "Aplicaciones", "EjemploColab12", "Precision", "CierreLaboratorio",
]
TIMES = [0.25, 0.62, 0.9]
W, H = 480, 270
FONT = ImageFont.truetype("arial.ttf", 19)

tiles: list[Image.Image] = []
for name in SCENES:
    video = RENDER / f"{name}.mp4"
    duration = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(video),
    ], text=True).strip())
    for fraction in TIMES:
        sec = max(0.0, duration * fraction)
        raw = subprocess.check_output([
            "ffmpeg", "-v", "error", "-ss", f"{sec:.3f}", "-i", str(video),
            "-frames:v", "1", "-vf", f"scale={W}:{H}", "-f", "image2pipe", "-vcodec", "mjpeg", "-",
        ])
        from io import BytesIO
        frame = Image.open(BytesIO(raw)).convert("RGB")
        tile = Image.new("RGB", (W, H + 34), "#101820")
        tile.paste(frame, (0, 34))
        draw = ImageDraw.Draw(tile)
        draw.text((10, 7), f"{name} · {sec:.1f}s", font=FONT, fill="#e6edf3")
        tiles.append(tile)

cols = 4
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 34)), "#07111d")
for idx, tile in enumerate(tiles):
    sheet.paste(tile, ((idx % cols) * W, (idx // cols) * (H + 34)))
sheet.save(OUT, quality=88)
print(OUT)
