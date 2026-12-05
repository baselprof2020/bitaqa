"""Core rendering engine for bitaqa — Arabic text cards.

Turns Arabic text into a polished PNG card with correct letter shaping and
right-to-left layout — natively via libraqm/HarfBuzz when Pillow provides
it, otherwise via arabic-reshaper + python-bidi — drawn with Pillow using
the bundled Cairo font.
"""

from __future__ import annotations

import io
from dataclasses import dataclass
from importlib import resources

import arabic_reshaper
from bidi.algorithm import get_display
from PIL import Image, ImageDraw, ImageFilter, ImageFont, features

#: True when Pillow was built with libraqm: HarfBuzz then shapes Arabic and
#: applies the bidi algorithm natively, which modern fonts (that ship no
#: legacy presentation-form glyphs) require. Without raqm we fall back to
#: arabic-reshaper + python-bidi.
_HAS_RAQM = features.check("raqm")
_TEXT_KWARGS = {"direction": "rtl", "language": "ar"} if _HAS_RAQM else {}

__all__ = ["SIZES", "THEMES", "Theme", "make_card", "shape_text", "wrap_text"]

#: Named canvas sizes as (width, height) in pixels.
SIZES = {
    "post": (1080, 1080),
    "story": (1080, 1920),
    "wide": (1200, 627),
}


@dataclass(frozen=True)
class Theme:
    """A card colour theme (all colours are RGB tuples)."""

    top: tuple
    bottom: tuple
    text: tuple
    subtitle: tuple
    accent: tuple


#: Built-in themes: vertical gradient background + text/accent colours.
THEMES = {
    "midnight": Theme(
        top=(10, 15, 38),
        bottom=(27, 42, 82),
        text=(245, 214, 123),
        subtitle=(232, 227, 213),
        accent=(212, 175, 55),
    ),
    "teal": Theme(
        top=(4, 47, 46),
        bottom=(10, 104, 98),
        text=(247, 243, 232),
        subtitle=(217, 232, 226),
        accent=(123, 211, 192),
    ),
    "sunset": Theme(
        top=(59, 17, 85),
        bottom=(232, 93, 61),
        text=(255, 255, 255),
        subtitle=(255, 236, 220),
        accent=(255, 209, 102),
    ),
    "sand": Theme(
        top=(247, 234, 210),
        bottom=(236, 217, 184),
        text=(74, 50, 32),
        subtitle=(107, 79, 53),
        accent=(176, 125, 60),
    ),
}

_MIN_FONT_SIZE = 20
_FONT_WEIGHTS = {"main": 700, "subtitle": 600}


def shape_text(text: str) -> str:
    """Reshape Arabic letters and apply the bidi algorithm for display.

    With libraqm available Pillow/HarfBuzz does this natively at draw time,
    so the logical text is returned unchanged; otherwise the classic
    arabic-reshaper + python-bidi pipeline is applied.
    """
    if _HAS_RAQM:
        return text
    return get_display(arabic_reshaper.reshape(text))


def _font_bytes() -> bytes:
    return resources.files("bitaqa").joinpath("assets", "Cairo.ttf").read_bytes()


def _load_font(size: int, weight: int = 700) -> ImageFont.FreeTypeFont:
    """Load the bundled Cairo variable font at ``size`` and ``weight``."""
    font = ImageFont.truetype(io.BytesIO(_font_bytes()), size)
    try:
        axes = font.get_variation_axes()
        values = [axis["default"] for axis in axes]
        for i, axis in enumerate(axes):
            if axis["name"] in (b"Weight", "Weight"):
                values[i] = weight
        font.set_variation_by_axes(values)
    except Exception:
        pass  # static-weight fallback: the default instance is fine
    return font


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_width: int) -> list:
    """Word-wrap logical-order ``text`` so every shaped line fits ``max_width``.

    Explicit newlines in ``text`` are honoured. Returns shaped (display-order)
    lines ready to draw.
    """
    lines: list = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            continue
        current = words[0]
        for word in words[1:]:
            candidate = f"{current} {word}"
            if draw.textlength(shape_text(candidate), font=font) <= max_width:
                current = candidate
            else:
                lines.append(shape_text(current))
                current = word
        lines.append(shape_text(current))
    return lines


def _draw_text(draw, xy, line, font, fill):
    """Draw one prepared line, letting raqm shape/bidi it when available."""
    draw.text(xy, line, font=font, fill=fill, anchor="ma", **_TEXT_KWARGS)


def _gradient(size, top, bottom) -> Image.Image:
    """A vertical linear gradient image."""
    width, height = size
    img = Image.new("RGB", size)
    draw = ImageDraw.Draw(img)
    for y in range(height):
        ratio = y / max(height - 1, 1)
        color = tuple(round(top[i] + (bottom[i] - top[i]) * ratio) for i in range(3))
        draw.line([(0, y), (width, y)], fill=color)
    return img


def _decorate(img: Image.Image, theme: Theme) -> Image.Image:
    """Add soft translucent circles in the corners (subtle, blurred)."""
    width, height = img.size
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    accent = theme.accent + (26,)
    r = int(width * 0.32)
    draw.ellipse([-r // 2, -r // 2, r, r], fill=accent)
    draw.ellipse([width - r, height - r, width + r // 2, height + r // 2], fill=accent)
    r2 = int(width * 0.16)
    draw.ellipse([width - r2, -r2 // 2, width + r2 // 2, r2], fill=theme.accent + (18,))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=width * 0.03))
    return Image.alpha_composite(img.convert("RGBA"), overlay)


def _fit_text(draw, text, max_width, max_height, start_size):
    """Shrink the font from ``start_size`` until the wrapped text fits."""
    size = start_size
    while True:
        font = _load_font(size, _FONT_WEIGHTS["main"])
        lines = wrap_text(draw, text, font, max_width)
        advance = int(size * 1.6)
        if len(lines) * advance <= max_height or size <= _MIN_FONT_SIZE:
            return font, lines, size, advance
        size = max(_MIN_FONT_SIZE, size - 4)


def make_card(
    text: str,
    output=None,
    *,
    theme: str = "midnight",
    size: str = "post",
    subtitle: str = None,
    font_size: int = None,
):
    """Render ``text`` as a designed card and return a PIL ``Image``.

    Args:
        text: Main Arabic text (may contain newlines and mixed digits).
        output: Optional path to also save the PNG to.
        theme: One of ``midnight``, ``teal``, ``sunset``, ``sand``.
        size: One of ``post`` (1080×1080), ``story`` (1080×1920),
            ``wide`` (1200×627).
        subtitle: Optional smaller line under the main text (e.g. a shop
            name or an author).
        font_size: Optional starting font size; it still shrinks to fit.

    Raises:
        ValueError: If the text is empty or theme/size names are unknown.
    """
    if not text or not text.strip():
        raise ValueError("text must not be empty")
    if theme not in THEMES:
        raise ValueError(f"unknown theme {theme!r}; choose from {sorted(THEMES)}")
    if size not in SIZES:
        raise ValueError(f"unknown size {size!r}; choose from {sorted(SIZES)}")

    colors = THEMES[theme]
    canvas = SIZES[size]
    width, height = canvas

    img = _decorate(_gradient(canvas, colors.top, colors.bottom), colors)
    draw = ImageDraw.Draw(img)

    max_text_width = int(width * 0.84)
    max_text_height = int(height * (0.52 if subtitle else 0.62))
    start_size = font_size or int(width * 0.105)
    font, lines, main_size, advance = _fit_text(
        draw, text, max_text_width, max_text_height, start_size
    )

    main_block_h = len(lines) * advance
    gap = int(main_size * 0.45)
    line_h = max(4, int(main_size * 0.07))
    sub_size = max(24, int(main_size * 0.42))
    sub_font = _load_font(sub_size, _FONT_WEIGHTS["subtitle"]) if subtitle else None
    sub_block_h = (gap + line_h + gap + int(sub_size * 1.6)) if subtitle else 0

    total_h = main_block_h + sub_block_h
    y = (height - total_h) // 2
    cx = width // 2

    for line in lines:
        _draw_text(draw, (cx, y), line, font, colors.text)
        y += advance

    if subtitle:
        y += gap
        line_w = int(width * 0.18)
        draw.rounded_rectangle(
            [cx - line_w // 2, y, cx + line_w // 2, y + line_h],
            radius=line_h // 2,
            fill=colors.accent,
        )
        y += line_h + gap
        _draw_text(draw, (cx, y), shape_text(subtitle), sub_font, colors.subtitle)

    result = img.convert("RGB")
    if output is not None:
        result.save(str(output), format="PNG")
    return result
