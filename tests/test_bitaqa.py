"""Tests for bitaqa."""

import pytest
from PIL import Image, ImageDraw

from bitaqa import SIZES, THEMES, make_card, shape_text, wrap_text
from bitaqa.cli import main as cli_main
from bitaqa.core import _load_font


def test_shape_text_produces_display_form():
    from bitaqa.core import _HAS_RAQM

    shaped = shape_text("سلام")
    assert isinstance(shaped, str)
    assert shaped  # non-empty
    if _HAS_RAQM:
        # HarfBuzz shapes at draw time; logical text passes through.
        assert shaped == "سلام"
    else:
        # Fallback pipeline maps letters to presentation forms (U+FExx).
        assert any("\ufe80" <= ch <= "\ufefc" for ch in shaped)


def test_shape_text_handles_mixed_digits():
    shaped = shape_text("خصم ٢٥٪ اليوم")
    assert shaped


def test_wrap_text_wraps_long_text():
    img = Image.new("RGB", (400, 400))
    draw = ImageDraw.Draw(img)
    font = _load_font(60)
    lines = wrap_text(draw, "هذا نص عربي طويل يحتاج إلى التفاف على أكثر من سطر واحد", font, 300)
    assert len(lines) > 1
    for line in lines:
        assert draw.textlength(line, font=font) <= 300 + 1


def test_wrap_text_respects_newlines():
    img = Image.new("RGB", (1080, 1080))
    draw = ImageDraw.Draw(img)
    font = _load_font(60)
    lines = wrap_text(draw, "سطر أول\nسطر ثانٍ", font, 900)
    assert len(lines) == 2


@pytest.mark.parametrize("size_name", sorted(SIZES))
def test_make_card_dimensions_for_each_size(size_name):
    img = make_card("أهلاً وسهلاً بكم", size=size_name)
    assert isinstance(img, Image.Image)
    assert img.size == SIZES[size_name]


@pytest.mark.parametrize("theme_name", sorted(THEMES))
def test_make_card_each_theme(theme_name):
    img = make_card("خير الكلام ما قلّ ودلّ", theme=theme_name)
    assert img.size == (1080, 1080)


def test_make_card_saves_file(tmp_path):
    out = tmp_path / "card.png"
    img = make_card("عرض خاص", output=out, subtitle="البحيرى ماركت")
    assert out.exists()
    assert out.stat().st_size > 10_000
    with Image.open(out) as saved:
        assert saved.size == img.size


def test_make_card_with_subtitle_and_long_text():
    long_text = "هذا إعلان طويل جداً عن عروض كبيرة في المحل على جميع المنتجات الغذائية والألبان والأجبان بمناسبة الافتتاح الكبير"
    img = make_card(long_text, subtitle="البحيرى ماركت")
    assert img.size == (1080, 1080)


def test_make_card_rejects_empty_text():
    with pytest.raises(ValueError):
        make_card("   ")


def test_make_card_rejects_unknown_theme():
    with pytest.raises(ValueError):
        make_card("نص", theme="nope")


def test_make_card_rejects_unknown_size():
    with pytest.raises(ValueError):
        make_card("نص", size="huge")


def test_cli_smoke(tmp_path):
    out = tmp_path / "cli.png"
    rc = cli_main(["أهلاً وسهلاً بكم", "-o", str(out), "--theme", "teal", "--subtitle", "البحيرى ماركت"])
    assert rc == 0
    assert out.exists()
    with Image.open(out) as saved:
        assert saved.size == (1080, 1080)


def test_cli_story_size(tmp_path):
    out = tmp_path / "story.png"
    rc = cli_main(["أهلاً وسهلاً بكم", "-o", str(out), "--size", "story", "--theme", "sunset"])
    assert rc == 0
    with Image.open(out) as saved:
        assert saved.size == (1080, 1920)
