"""bitaqa (بطاقة) — turn Arabic text into beautiful shareable image cards."""

from .core import SIZES, THEMES, make_card, shape_text, wrap_text

__version__ = "0.1.0"

__all__ = ["SIZES", "THEMES", "make_card", "shape_text", "wrap_text", "__version__"]
