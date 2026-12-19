"""Genera una cortinilla sonora original de dos segundos para V000."""

from pathlib import Path

import numpy as np
import soundfile as sf


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "media" / "audio" / "V000_Alex" / "cortinilla_original.wav"
SAMPLE_RATE = 48_000
DURATION = 2.0


def main() -> None:
    t = np.arange(round(SAMPLE_RATE * DURATION), dtype=np.float64) / SAMPLE_RATE
    # Dos pulsos cortos de baja frecuencia y un tono que converge a una nota estable.
    frequency = 330.0 + 110.0 * np.exp(-4.5 * np.maximum(t - 0.38, 0.0))
    phase = 2 * np.pi * np.cumsum(frequency) / SAMPLE_RATE
    fade_in = np.clip((t - 0.20) / 0.35, 0.0, 1.0)
    fade_out = np.clip((DURATION - t) / 0.25, 0.0, 1.0)
    tone = 0.20 * np.sin(phase) * fade_in * fade_out

    pulse = np.zeros_like(t)
    for onset, pitch, decay in ((0.06, 82.0, 20.0), (0.34, 123.0, 24.0)):
        local = np.maximum(t - onset, 0.0)
        gate = (t >= onset).astype(np.float64)
        pulse += 0.22 * np.sin(2 * np.pi * pitch * local) * np.exp(-decay * local) * gate

    signal = tone + pulse
    peak = np.max(np.abs(signal))
    if peak > 0:
        signal = signal * (0.38 / peak)
    stereo = np.column_stack((signal, np.roll(signal, 12)))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    sf.write(OUTPUT, stereo, SAMPLE_RATE, subtype="PCM_16")
    print(f"Generada cortinilla original: {OUTPUT}")


if __name__ == "__main__":
    main()
