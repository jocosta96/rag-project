#!/usr/bin/env python3
"""Render a class guide's Frames section to slides and an mp4."""

from __future__ import annotations

import argparse
import asyncio
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DEFAULT_VOICE = "en-US-AndrewNeural"
DEFAULT_RATE = "-8%"
WIDTH, HEIGHT = 1920, 1080
BG = "#f6f3ec"
INK = "#1c1917"
MUTED = "#57534e"
LINE = "#e7e5e4"
CARD = "#fffcf7"
TEAL = "#0f766e"
TEAL_SOFT = "#ccfbf1"
AMBER = "#9a3412"
AMBER_SOFT = "#ffedd5"
ROSE = "#9f1239"
ROSE_SOFT = "#ffe4e6"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
FRAMES = re.compile(r"^## Frames\s*\n(.*?)(?=^## |\Z)", re.MULTILINE | re.DOTALL)
VISUAL = re.compile(r"```visual\n(.*?)```", re.DOTALL)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT, size)


def wrap(text: str, face: ImageFont.FreeTypeFont, width: int) -> list[str]:
    lines: list[str] = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = f"{current} {word}"
            if face.getlength(trial) <= width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def parse_guide(path: Path) -> tuple[dict[str, str], list[dict[str, object]]]:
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
    frames_match = FRAMES.search(body)
    if frames_match is None:
        raise SystemExit(f"{path} has no ## Frames section")
    frames: list[dict[str, object]] = []
    parts = re.split(r"^### ", frames_match.group(1), flags=re.MULTILINE)
    for chunk in parts[1:]:
        chunk = chunk.strip()
        if not chunk:
            continue
        title, _, rest = chunk.partition("\n")
        visual_match = VISUAL.search(rest)
        spec = {"kind": "callout", "text": title.strip()}
        narration = rest.strip()
        if visual_match:
            spec = parse_visual(visual_match.group(1))
            narration = (rest[: visual_match.start()] + rest[visual_match.end() :]).strip()
        frames.append({"title": title.strip(), "spec": spec, "narration": narration})
    if not frames:
        raise SystemExit(f"{path} has an empty ## Frames section")
    return meta, frames


def parse_visual(text: str) -> dict[str, object]:
    spec: dict[str, object] = {"kind": "callout"}
    for line in text.splitlines():
        line = line.strip()
        if not line or ":" not in line:
            continue
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip()
        if key in {"steps", "items"}:
            spec[key] = [part.strip() for part in value.split("|") if part.strip()]
        else:
            spec[key] = value
    return spec


def draw_header(draw: ImageDraw.ImageDraw, class_title: str, frame_title: str) -> None:
    draw.rectangle((0, 0, WIDTH, 118), fill=CARD)
    draw.rectangle((0, 118, WIDTH, 126), fill=TEAL)
    draw.text((72, 28), class_title, font=font(24), fill=MUTED)
    draw.text((72, 62), frame_title, font=font(36, bold=True), fill=INK)


def new_slide(class_title: str, frame_title: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)
    draw_header(draw, class_title, frame_title)
    return image, draw


def text_block(
    draw: ImageDraw.ImageDraw,
    text: str,
    face: ImageFont.FreeTypeFont,
    box: tuple[int, int, int, int],
    fill: str,
    align: str = "left",
    gap: int = 8,
) -> None:
    left, top, right, bottom = box
    lines = wrap(text, face, right - left)
    y = top
    for line in lines:
        if y > bottom:
            break
        width = face.getlength(line)
        x = left
        if align == "center":
            x = left + ((right - left) - width) / 2
        draw.text((x, y), line, font=face, fill=fill)
        y += face.size + gap


def card(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], fill: str, outline: str) -> None:
    draw.rounded_rectangle(box, radius=28, fill=fill, outline=outline, width=3)


def draw_title(image: Image.Image, spec: dict[str, object], class_title: str) -> None:
    draw = ImageDraw.Draw(image)
    image.paste(BG, (0, 0, WIDTH, HEIGHT))
    draw.rounded_rectangle((360, 250, 1560, 830), radius=36, fill=CARD, outline=LINE, width=3)
    draw.rectangle((360, 250, 1560, 266), fill=TEAL)
    kicker = str(spec.get("kicker", class_title))
    title = str(spec.get("title", ""))
    subtitle = str(spec.get("subtitle", ""))
    text_block(draw, kicker, font(28, bold=True), (420, 330, 1500, 390), TEAL, "center")
    text_block(draw, title, font(72, bold=True), (420, 420, 1500, 620), INK, "center", 12)
    text_block(draw, subtitle, font(32), (460, 650, 1460, 780), MUTED, "center")


def draw_flow(draw: ImageDraw.ImageDraw, spec: dict[str, object]) -> None:
    steps = list(spec.get("steps") or [])
    if not steps:
        return
    gap = 36
    top, height = 340, 280
    left = 72
    usable = WIDTH - 144 - gap * (len(steps) - 1)
    width = usable // len(steps)
    face = font(32, bold=True)
    for index, step in enumerate(steps):
        x = left + index * (width + gap)
        card(draw, (x, top, x + width, top + height), CARD, TEAL)
        draw.ellipse((x + 28, top + 28, x + 84, top + 84), fill=TEAL)
        draw.text((x + 46, top + 40), str(index + 1), font=font(24, bold=True), fill="#f8fafc")
        text_block(draw, step, face, (x + 24, top + 120, x + width - 24, top + height - 24), INK, "center")
        if index < len(steps) - 1:
            mid = top + height / 2
            ax = x + width + 8
            draw.polygon([(ax + 18, mid), (ax, mid - 12), (ax, mid + 12)], fill=TEAL)


def draw_split(draw: ImageDraw.ImageDraw, spec: dict[str, object], warn_right: bool = False) -> None:
    boxes = ((72, 240, 900, 900), (1020, 240, 1848, 900))
    fills = (TEAL_SOFT, ROSE_SOFT if warn_right else AMBER_SOFT)
    outlines = (TEAL, ROSE if warn_right else AMBER)
    titles = (str(spec.get("left_title", "")), str(spec.get("right_title", "")))
    bodies = (str(spec.get("left_body", "")), str(spec.get("right_body", "")))
    for box, fill, outline, title, body in zip(boxes, fills, outlines, titles, bodies):
        card(draw, box, fill, outline)
        text_block(draw, title, font(36, bold=True), (box[0] + 40, box[1] + 40, box[2] - 40, box[1] + 160), INK)
        text_block(draw, body, font(30), (box[0] + 40, box[1] + 180, box[2] - 40, box[3] - 40), INK, gap=10)


def draw_callout(draw: ImageDraw.ImageDraw, spec: dict[str, object]) -> None:
    card(draw, (220, 280, 1700, 860), CARD, TEAL)
    label = str(spec.get("label", ""))
    text_block(draw, label, font(28, bold=True), (280, 340, 1640, 400), TEAL, "center")
    text_block(draw, str(spec.get("text", "")), font(54, bold=True), (300, 460, 1620, 780), INK, "center", 14)


def draw_cards(draw: ImageDraw.ImageDraw, spec: dict[str, object]) -> None:
    items = list(spec.get("items") or [])
    if not items:
        return
    columns = 3 if len(items) >= 3 else len(items)
    rows = (len(items) + columns - 1) // columns
    gap = 28
    top = 220
    usable_w = WIDTH - 144 - gap * (columns - 1)
    usable_h = 760 - gap * (rows - 1)
    width = usable_w // columns
    height = min(300, usable_h // rows)
    for index, item in enumerate(items):
        if "=" in item:
            title, body = [part.strip() for part in item.split("=", 1)]
        else:
            title, body = item, ""
        col, row = index % columns, index // columns
        x = 72 + col * (width + gap)
        y = top + row * (height + gap)
        card(draw, (x, y, x + width, y + height), CARD, LINE)
        draw.rectangle((x, y, x + 12, y + height), fill=TEAL)
        text_block(draw, title, font(28, bold=True), (x + 36, y + 28, x + width - 24, y + 110), INK)
        text_block(draw, body, font(24), (x + 36, y + 120, x + width - 24, y + height - 20), MUTED, gap=6)


def draw_space(draw: ImageDraw.ImageDraw, spec: dict[str, object]) -> None:
    card(draw, (160, 200, 1760, 960), CARD, LINE)
    points = (
        (640, 470, str(spec.get("near_a", "your question")), TEAL, (360, 520, 860, 680)),
        (860, 360, str(spec.get("near_b", "a paraphrase")), TEAL, (900, 300, 1400, 460)),
        (1360, 640, str(spec.get("far", "shared keywords")), AMBER, (1120, 690, 1680, 820)),
    )
    for x, y, label, color, label_box in points:
        draw.ellipse((x - 18, y - 18, x + 18, y + 18), fill=color)
        text_block(draw, label, font(26, bold=True), label_box, INK, "center")
    caption = str(spec.get("caption", ""))
    text_block(draw, caption, font(26), (220, 860, 1700, 940), MUTED, "center")


def draw_budget(draw: ImageDraw.ImageDraw, spec: dict[str, object]) -> None:
    card(draw, (140, 220, 1780, 920), "#ffffff", LINE)
    text_block(draw, str(spec.get("label", "Context window")), font(28, bold=True), (180, 250, 1740, 310), TEAL)
    card(draw, (200, 340, 1180, 820), TEAL_SOFT, TEAL)
    text_block(draw, "fits in one call", font(24, bold=True), (240, 370, 1140, 420), TEAL)
    fits = [part.strip() for part in str(spec.get("fits", "")).split("|") if part.strip()]
    x = 250
    for item in fits:
        card(draw, (x, 500, x + 250, 680), CARD, TEAL)
        text_block(draw, item, font(24, bold=True), (x + 16, 560, x + 234, 650), INK, "center")
        x += 290
    card(draw, (1260, 460, 1700, 760), ROSE_SOFT, ROSE)
    text_block(draw, str(spec.get("overflow", "the whole corpus")), font(28, bold=True), (1290, 540, 1670, 680), ROSE, "center")
    text_block(draw, "does not fit", font(22, bold=True), (1290, 680, 1670, 730), ROSE, "center")


def draw_list(draw: ImageDraw.ImageDraw, spec: dict[str, object]) -> None:
    items = list(spec.get("items") or [])
    y = 240
    for index, item in enumerate(items, start=1):
        card(draw, (180, y, 1740, y + 180), CARD, LINE)
        draw.ellipse((220, y + 50, 300, y + 130), fill=TEAL)
        draw.text((246, y + 68), str(index), font=font(28, bold=True), fill="#f8fafc")
        text_block(draw, item, font(32, bold=True), (340, y + 55, 1680, y + 140), INK)
        y += 210


def render_slide(frame: dict[str, object], class_title: str) -> Image.Image:
    spec = dict(frame["spec"])  # type: ignore[arg-type]
    kind = str(spec.get("kind", "callout"))
    title = str(frame["title"])
    if kind == "title":
        image = Image.new("RGB", (WIDTH, HEIGHT), BG)
        draw_title(image, spec, class_title)
        return image
    image, draw = new_slide(class_title, title)
    if kind == "flow":
        draw_flow(draw, spec)
    elif kind == "split":
        draw_split(draw, spec, warn_right=str(spec.get("tone", "")) == "warn")
    elif kind == "cards":
        draw_cards(draw, spec)
    elif kind == "space":
        draw_space(draw, spec)
    elif kind == "budget":
        draw_budget(draw, spec)
    elif kind == "list":
        draw_list(draw, spec)
    else:
        draw_callout(draw, spec)
    note = str(spec.get("note", ""))
    if note and kind not in {"callout", "space"}:
        text_block(draw, note, font(24), (72, 980, 1848, 1048), MUTED, "center")
    return image


def slug(text: str) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return cleaned[:40] or "frame"


def run(cmd: list[str]) -> None:
    result = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if result.returncode != 0:
        detail = (result.stderr or "").strip()[-2000:]
        raise SystemExit(detail or f"command failed: {' '.join(cmd)}")


def media_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        text=True,
    )
    return float(out.strip())


async def synthesize_all(frames: list[dict[str, object]], voice: str, rate: str, folder: Path) -> None:
    try:
        import edge_tts
    except ImportError as exc:
        raise SystemExit(
            "edge-tts is not installed for this interpreter. "
            "Create .venv-tts and pip install -r "
            ".cursor/skills/class-recorder/scripts/requirements.txt"
        ) from exc

    for index, frame in enumerate(frames, start=1):
        dest = folder / f"{index:02d}.mp3"
        text = str(frame["narration"]).strip()
        if not text:
            run(["ffmpeg", "-y", "-f", "lavfi", "-t", "2", "-i", "anullsrc=r=24000:cl=mono", "-q:a", "7", str(dest)])
            continue
        last_error: Exception | None = None
        for attempt in range(4):
            try:
                await edge_tts.Communicate(text, voice, rate=rate).save(str(dest))
                last_error = None
                break
            except Exception as exc:
                last_error = exc
                await asyncio.sleep(1.5 * (attempt + 1))
        if last_error is not None:
            raise SystemExit(f"voice failed on frame {index}: {last_error}") from last_error
        print(f"voice {index:02d}")


def segment(slide: Path, audio: Path, dest: Path) -> None:
    padded = dest.with_suffix(".wav")
    run(
        [
            "ffmpeg", "-y", "-i", str(audio),
            "-af", "adelay=350:all=1,apad=pad_dur=0.45",
            "-c:a", "pcm_s16le", str(padded),
        ]
    )
    duration = media_duration(padded)
    run(
        [
            "ffmpeg", "-y", "-loop", "1", "-framerate", "5", "-t", f"{duration:.3f}",
            "-i", str(slide), "-i", str(padded),
            "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", "5",
            "-c:a", "aac", "-b:a", "160k", "-shortest", str(dest),
        ]
    )
    padded.unlink(missing_ok=True)


def concat(segments: list[Path], dest: Path) -> None:
    listing = dest.with_suffix(".txt")
    listing.write_text("".join(f"file '{path}'\n" for path in segments), encoding="utf-8")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", "-movflags", "+faststart", str(dest)])
    listing.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("guide", type=Path)
    parser.add_argument("--out", help="mp4 path. Default: the guide name with .mp4")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--slides-only", action="store_true")
    args = parser.parse_args()
    if not args.guide.is_file():
        raise SystemExit(f"Guide not found: {args.guide}")
    if shutil.which("ffmpeg") is None:
        raise SystemExit("ffmpeg is not installed")
    meta, frames = parse_guide(args.guide)
    class_title = meta.get("title", args.guide.stem)
    voice = meta.get("voice", DEFAULT_VOICE)
    rate = meta.get("rate", DEFAULT_RATE)
    video = Path(args.out) if args.out else args.guide.with_suffix(".mp4")
    slides = args.guide.with_name(args.guide.stem + "-slides")
    print(f"frames={len(frames)} voice={voice} rate={rate} video={video}")
    for index, frame in enumerate(frames, start=1):
        spec = frame["spec"]
        words = len(str(frame["narration"]).split())
        print(f"  {index:02d} {spec.get('kind')} {frame['title']} ({words} words)")
    if args.dry_run:
        return
    slides.mkdir(parents=True, exist_ok=True)
    for stale in slides.glob("*.png"):
        stale.unlink()
    paths: list[Path] = []
    for index, frame in enumerate(frames, start=1):
        path = slides / f"{index:02d}-{slug(str(frame['title']))}.png"
        render_slide(frame, class_title).save(path)
        paths.append(path)
        print(f"slide {path}")
    if args.slides_only:
        return
    with tempfile.TemporaryDirectory(prefix="class-video-") as temp_name:
        temp = Path(temp_name)
        asyncio.run(synthesize_all(frames, voice, rate, temp))
        segments: list[Path] = []
        for index, slide in enumerate(paths, start=1):
            dest = temp / f"{index:02d}.mp4"
            segment(slide, temp / f"{index:02d}.mp3", dest)
            segments.append(dest)
        video.parent.mkdir(parents=True, exist_ok=True)
        concat(segments, video)
    audio = args.guide.with_suffix(".mp3")
    run(["ffmpeg", "-y", "-i", str(video), "-vn", "-c:a", "libmp3lame", "-q:a", "4", str(audio)])
    print(f"wrote {video} ({video.stat().st_size} bytes)")
    print(f"wrote {audio} ({audio.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
