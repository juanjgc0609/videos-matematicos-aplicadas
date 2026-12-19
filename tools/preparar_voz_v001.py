"""Prepara y cronometra la narración por fragmentos de V001."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOWNLOADS = Path.home() / "Downloads"
VIDEO = ROOT / "videos" / "Matematicas_Aplicadas_I" / "V001_sumas_riemann"
OUT = ROOT / "media" / "audio" / "V001_Andres_revision_ritmo"
SOURCE_DIR = OUT / "fuente_mp3"
RATE = 24_000
FRAGMENT_GAP = 0.25
SCENE_GAP = 0.18
TAIL = 0.05
PRE_ROLL = {2: 2.0}
TEMPO = 0.97


def audio_duration(path: Path) -> float:
    raw = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)], cwd=ROOT, text=True
    )
    return float(raw.strip())


def run(args: list[str]) -> None:
    subprocess.run(args, cwd=ROOT, check=True)


def main() -> None:
    manifest = json.loads((VIDEO / "voz_textos_fish.json").read_text(encoding="utf-8"))
    script = json.loads((VIDEO / "voz_textos_revision.json").read_text(encoding="utf-8"))
    source_map = json.loads((VIDEO / "voz_mp3_map_revision_ritmo.json").read_text(encoding="utf-8"))
    full_text = {int(row["escena"]): row["texto"] for row in script}

    fragments = [
        (int(scene["escena"]), part, text, float(scene["pausas_despues_s"][part - 1]))
        for scene in manifest["escenas"]
        for part, text in enumerate(scene["fragmentos"], start=1)
    ]
    expected = {f"{scene:02}_{part:02}" for scene, part, _, _ in fragments}
    if expected != set(source_map):
        missing = sorted(expected - set(source_map))
        extra = sorted(set(source_map) - expected)
        raise ValueError(f"El mapa de voz no coincide con los fragmentos del guion. Faltan={missing}; sobran={extra}")

    OUT.mkdir(parents=True, exist_ok=True)
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    scene_sources: dict[int, list[tuple[str, Path]]] = {}
    for scene, part, _, pause_after in fragments:
        key = f"{scene:02}_{part:02}"
        bundled = SOURCE_DIR / f"escena_{scene:02}_parte_{part:02}.mp3"
        source = bundled if bundled.is_file() else DOWNLOADS / source_map[key]
        if not source.is_file():
            raise FileNotFoundError(f"No existe el MP3 de {key}: {source}")
        copied = SOURCE_DIR / f"escena_{scene:02}_parte_{part:02}.mp3"
        if source.resolve() != copied.resolve():
            copied.write_bytes(source.read_bytes())
        scene_sources.setdefault(scene, []).append((key, copied, pause_after))

    records = []
    cursor = 0.0
    all_fragment_durations = {}
    for scene in sorted(scene_sources):
        sources = scene_sources[scene]
        target = OUT / f"escena_{scene:02}.wav"
        filters = []
        labels = []
        args = ["ffmpeg", "-y", "-v", "error"]
        for _, source, pause_after in sources:
            args.extend(["-i", str(source)])
        for index, (key, source, pause_after) in enumerate(sources):
            label = f"a{index}"
            pause = FRAGMENT_GAP + pause_after
            source_duration = audio_duration(source)
            slowed_duration = source_duration / TEMPO
            all_fragment_durations[key] = round(slowed_duration, 3)
            filters.append(
                f"[{index}:a]rubberband=tempo={TEMPO}:pitch=1,aresample={RATE},apad=pad_dur={pause},"
                f"atrim=duration={slowed_duration + pause:.6f}[{label}]"
            )
            labels.append(f"[{label}]")
        filters.append(f"{''.join(labels)}concat=n={len(sources)}:v=0:a=1[out]")
        args.extend([
            "-filter_complex", ";".join(filters), "-map", "[out]", "-ar", str(RATE),
            "-ac", "1", "-c:a", "pcm_s16le", str(target),
        ])
        run(args)
        duration = audio_duration(target)
        speech_duration = sum(all_fragment_durations[key] for key, _, _ in sources)
        pre_roll = PRE_ROLL.get(scene, 0.0)
        records.append({
            "escena": scene,
            "archivo": target.name,
            "duracion_voz_y_pausas_s": round(duration, 3),
            "duracion_hablada_s": round(speech_duration, 3),
            "pre_roll_s": pre_roll,
            "cola_visual_s": TAIL,
            "inicio_s": round(cursor + pre_roll, 3),
            "fin_s": round(cursor + pre_roll + duration, 3),
            "fuentes_mp3": [str(path.relative_to(ROOT)).replace("\\", "/") for _, path, _ in sources],
            "fragmentos": [key for key, _, _ in sources],
            "texto": full_text[scene],
        })
        cursor += pre_roll + duration + TAIL + SCENE_GAP

    timing = {
        "video": "V001",
        "voz": "Andrés",
        "servicio": "Fish Audio",
        "modelo": "Fish Audio Drama 3 Creative (igual que V000)",
        "velocidad_generacion": "1x Fish Audio Drama 3 Creative",
        "tempo_postproceso": TEMPO,
        "sample_rate": RATE,
        "pausa_entre_fragmentos_s": FRAGMENT_GAP,
        "pausa_final_escena_s": 0.18,
        "pausa_entre_escenas_s": SCENE_GAP,
        "cola_visual_por_escena_s": TAIL,
        "duracion_voz_y_pausas_s": round(sum(row["duracion_voz_y_pausas_s"] for row in records), 3),
        "duracion_hablada_s": round(sum(row["duracion_hablada_s"] for row in records), 3),
        "ritmo_palabras_por_minuto": round(
            sum(len(row["texto"].split()) for row in script)
            * 60 / sum(row["duracion_hablada_s"] for row in records), 1
        ),
        "duracion_con_pausas_s": round(cursor - SCENE_GAP, 3),
        "fragmentos": all_fragment_durations,
        "escenas": records,
    }
    (OUT / "timing.json").write_text(json.dumps(timing, indent=2, ensure_ascii=False), encoding="utf-8")
    (VIDEO / "voz_textos.json").write_text(json.dumps(script, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({
        "fragmentos_importados": len(fragments),
        "escenas": len(records),
        "duracion_hablada_s": timing["duracion_hablada_s"],
        "duracion_con_pausas_s": timing["duracion_con_pausas_s"],
        "ritmo_palabras_por_minuto": timing["ritmo_palabras_por_minuto"],
        "duracion_objetivo_animacion_s": round(cursor - SCENE_GAP, 3),
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
