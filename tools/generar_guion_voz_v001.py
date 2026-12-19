"""Sincroniza el diálogo aprobado de V001 con los manifiestos de voz Fish."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIDEO = ROOT / "videos" / "Matematicas_Aplicadas_I" / "V001_sumas_riemann"

PAUSE_MARKER = "[PAUSA REAL]"
PAUSE_3S = "[PAUSA REAL DE TRES SEGUNDOS]"
PAUSE_AFTER_SCENE = {1: 1.6, 3: 1.25, 8: 1.4, 9: 0.6}
MAX_CHARS = 390

EMPHASIS = {
    1: ["ochenta kilómetros", "la velocidad cambia"],
    2: ["la energía se acumula", "cuánto se ha reunido", "más cerca de cuarenta o de ochenta"],
    3: ["diez kilómetros", "No son dos viajes"],
    4: ["diez kilómetros", "se parte"],
    5: ["integral definida", "partir, aproximar y acumular"],
    6: ["potencia", "energía", "trescientos cincuenta y cinco", "trapecio", "Simpson", "curva suave", "pico estrecho", "más particiones", "valor exacto"],
    7: ["sigue siendo positivo", "sesenta y cuatro metros cúbicos", "condición inicial"],
    8: ["ciento nueve", "Las dos aproximaciones quedaron por debajo"],
    9: ["La cantidad final", "punto medio", "predice"],
}
CURIOUS = {
    1: ["Un auto mantiene", "¿qué pasa", "¿Cómo sumamos"],
    2: ["Pasa también", "Volvamos al auto", "¿Dónde caerá"],
    3: ["Probemos una idea", "¿Cómo acercamos"],
    4: ["Con cuatro tramos", "Si la tasa"],
    5: ["¿Qué pasa", "A ese límite"],
    6: ["Ahora, una red eléctrica", "Ahora, dos alternativas", "Simpson usa", "Para una curva suave", "Pero si aparece un pico estrecho"],
    7: ["Mira el tanque"],
    8: ["Y si la tasa", "¿qué pasa", "¿Cómo pudo pasar"],
    9: ["Ahora llévate", "predice"],
}


def add_tags(sentence: str, scene: int) -> str:
    value = sentence.strip()
    for phrase in EMPHASIS[scene]:
        if phrase in value:
            value = value.replace(phrase, f"[emphasis] {phrase}", 1)
            break
    for phrase in CURIOUS[scene]:
        if phrase in value:
            value = value.replace(phrase, f"[curious] {phrase}", 1)
            break
    return value


def split_blocks(scene: int, text: str) -> tuple[list[str], list[float]]:
    chunks: list[str] = []
    pauses: list[float] = []
    sections = re.split(r"(\[PAUSA REAL(?: DE TRES SEGUNDOS)?\])", text)
    pending: list[str] = []

    def flush(pause: float = 0.0) -> None:
        nonlocal pending
        if pending:
            chunks.append(" ".join(pending).strip())
            pauses.append(pause)
            pending = []

    for section in sections:
        if section.startswith("[PAUSA REAL"):
            pause = 3.0 if "TRES" in section else 1.7
            flush(pause)
            continue
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", section.strip()) if s.strip()]
        for sentence in sentences:
            if scene == 9 and sentence.startswith("Si duplicas"):
                flush(0.35)
            tagged = add_tags(sentence, scene)
            if pending and len(" ".join([*pending, tagged])) > MAX_CHARS:
                flush()
            pending.append(tagged)
    flush(PAUSE_AFTER_SCENE.get(scene, 0.0))
    return chunks, pauses


def main() -> None:
    draft = json.loads((VIDEO / "dialogo_revision_ritmo.json").read_text(encoding="utf-8"))
    clean = []
    fish_scenes = []
    total_words = 0
    for item in draft:
        scene = int(item["escena"])
        spoken = item["texto"].replace(PAUSE_3S, "[PAUSA REAL]").strip()
        words = re.findall(r"\b[\wáéíóúñÁÉÍÓÚÑ]+\b", spoken.replace("[PAUSA REAL]", ""))
        total_words += len(words)
        clean.append({"escena": scene, "titulo": item["titulo"], "texto": spoken})
        fragments, pauses = split_blocks(scene, spoken)
        tagged = " ".join(fragments)
        fish_scenes.append({
            "escena": scene,
            "titulo": item["titulo"],
            "texto": spoken,
            "texto_fish": tagged,
            "fragmentos": fragments,
            "pausas_despues_s": pauses,
        })

    fish = {
        "video": "V001",
        "voz": "Andrés",
        "modelo": "Fish Audio Drama 3 Creative (igual que V000)",
        "velocidad_generacion": "1x; sin ralentización posterior para conservar la interpretación y el timbre",
        "tono": "curioso, interpretativo, académico, claro y enérgico; voz tranquila y articulada, nunca susurrada ni somnolienta",
        "direccion_actuacion": "Aplicar las etiquetas [curious] y [emphasis] exactamente como marcas de intención; mantener pausas y énfasis naturales, no leer las etiquetas. Las pausas largas se insertan después de generar el audio.",
        "limite_por_fragmento": MAX_CHARS,
        "escenas": fish_scenes,
    }
    (VIDEO / "voz_textos_revision.json").write_text(json.dumps(clean, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (VIDEO / "voz_textos_fish.json").write_text(json.dumps(fish, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "palabras": total_words,
        "escenas": len(clean),
        "fragmentos": sum(len(s["fragmentos"]) for s in fish_scenes),
        "longitud_maxima_fragmento": max(len(f) for s in fish_scenes for f in s["fragmentos"]),
        "pausas": sum(sum(s["pausas_despues_s"]) for s in fish_scenes),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
