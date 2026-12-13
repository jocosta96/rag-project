#!/usr/bin/env python3
"""Speak a class guide's Spoken section to an mp3 beside the guide."""

from __future__ import annotations

import argparse
import asyncio
import re
import sys
from pathlib import Path

DEFAULT_VOICE = "en-US-AndrewNeural"
DEFAULT_RATE = "-8%"
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
SPOKEN = re.compile(r"^## Spoken\s*\n(.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)


def parse_guide(path: Path) -> tuple[dict[str, str], str]:
    raw = path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    body = raw
    match = FRONTMATTER.match(raw)
    if match:
        body = raw[match.end() :]
        for line in match.group(1).splitlines():
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip().strip("\"'")
    spoken_match = SPOKEN.search(body)
    if spoken_match is None:
        raise SystemExit(f"{path} has no ## Spoken section")
    spoken = spoken_match.group(1).strip()
    if not spoken:
        raise SystemExit(f"{path} has an empty ## Spoken section")
    return meta, spoken


def output_path(guide: Path, override: str | None) -> Path:
    if override:
        return Path(override)
    return guide.with_suffix(".mp3")


async def synthesize(text: str, voice: str, rate: str, dest: Path) -> None:
    try:
        import edge_tts
    except ImportError as exc:
        raise SystemExit(
            "edge-tts is not installed for this interpreter. "
            "Create .venv-tts and pip install -r "
            ".cursor/skills/class-recorder/scripts/requirements.txt"
        ) from exc
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_suffix(".mp3.part")
    await edge_tts.Communicate(text, voice, rate=rate).save(str(temporary))
    temporary.replace(dest)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("guide", type=Path, help="Class markdown file")
    parser.add_argument("--out", help="mp3 path. Default: the guide name with .mp3")
    parser.add_argument("--dry-run", action="store_true", help="Print the plan only")
    args = parser.parse_args()
    guide = args.guide
    if not guide.is_file():
        raise SystemExit(f"Guide not found: {guide}")
    meta, spoken = parse_guide(guide)
    voice = meta.get("voice", DEFAULT_VOICE)
    rate = meta.get("rate", DEFAULT_RATE)
    dest = output_path(guide, args.out)
    print(f"voice={voice} rate={rate} words={len(spoken.split())} out={dest}")
    if args.dry_run:
        return
    asyncio.run(synthesize(spoken, voice, rate, dest))
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
