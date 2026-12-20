#!/usr/bin/env python3
"""Archive both skills using their repository-relative install paths."""
from __future__ import annotations
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import argparse

ROOT = Path(__file__).resolve().parents[4]
SKILLS = (
    (ROOT / ".agents/skills/matematicas-aplicadas", ".agents/skills/matematicas-aplicadas"),
    (ROOT / ".agents/skills/video-matematicas-aplicadas", ".agents/skills/video-matematicas-aplicadas"),
)

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "Documentacion_transversal/paquetes_skills/matematicas-aplicadas.skill")
    args = parser.parse_args()
    target = args.output if args.output.is_absolute() else ROOT / args.output
    target.parent.mkdir(parents=True, exist_ok=True)
    files = []
    for folder, prefix in SKILLS:
        if not folder.is_dir():
            raise SystemExit(f"Falta la fuente requerida: {folder}")
        files.extend((p, f"{prefix}/{p.relative_to(folder).as_posix()}") for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")
    with ZipFile(target, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path, name in sorted(files, key=lambda row: row[1]):
            info = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    print(f"Paquete creado: {target.relative_to(ROOT) if target.is_relative_to(ROOT) else target} ({len(files)} archivos)")

if __name__ == "__main__":
    main()
