# bitaqa (بطاقة)

Turn Arabic text — a quote, an announcement, a shop offer — into a
**beautifully designed PNG card**, ready to share on Facebook, WhatsApp,
Instagram or anywhere else. Arabic letters are shaped and laid out
right-to-left correctly, every time.

![Before vs after: disconnected, reversed Arabic letters without shaping, and a correctly shaped bitaqa card](https://raw.githubusercontent.com/baselprof2020/bitaqa/main/samples/before-after.png)

| Shop offer (`midnight`) | Quote (`teal`) | Story (`sunset`) |
|---|---|---|
| ![Sample offer card](https://raw.githubusercontent.com/baselprof2020/bitaqa/main/samples/sample-offer.png) | ![Sample quote card](https://raw.githubusercontent.com/baselprof2020/bitaqa/main/samples/sample-quote.png) | ![Sample story card](https://raw.githubusercontent.com/baselprof2020/bitaqa/main/samples/sample-story.png) |

[اقرأني بالعربية](README.ar.md)

## Installation

```
pip install bitaqa
```

## Quick start

```python
from bitaqa import make_card

make_card(
    "خصم ٢٥٪ على كل منتجات الألبان",
    output="offer.png",
    theme="midnight",
    size="post",
    subtitle="البحيرى ماركت",
)
```

`make_card()` returns a PIL `Image` and saves it when `output` is given.

If bitaqa saves you time, consider giving it a ⭐ on GitHub.

## Command line

```
bitaqa "خصم ٢٥٪ على كل منتجات الألبان" -o offer.png --theme midnight --subtitle "البحيرى ماركت"
bitaqa "خير الكلام ما قلّ ودلّ" -o quote.png --theme teal --subtitle "حكمة عربية"
bitaqa "أهلاً وسهلاً بكم" -o story.png --theme sunset --size story
```

## Sizes

| Name    | Dimensions | Good for                     |
|---------|------------|------------------------------|
| `post`  | 1080×1080  | Feed posts (Facebook, X, …)  |
| `story` | 1080×1920  | Stories / status             |
| `wide`  | 1200×627   | Link previews, covers        |

## Themes

| Name       | Look                                   |
|------------|----------------------------------------|
| `midnight` | Deep navy gradient, gold text          |
| `teal`     | Deep teal gradient, cream text         |
| `sunset`   | Purple-to-orange gradient, white text  |
| `sand`     | Light beige, dark brown text           |

## Features

- Correct Arabic shaping (`arabic-reshaper`) and RTL layout (`python-bidi`)
- Bundled [Cairo](https://github.com/Gue3bara/Cairo) font (SIL OFL 1.1) —
  no font setup needed
- Automatic word wrapping and font-size shrink so long text always fits
- Optional subtitle line (shop name, author, …) with an accent divider
- Vertical gradient backgrounds with a soft decorative touch
- Library API + CLI, typed, Python ≥ 3.9

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Mahmoud El-Beheiry.
The bundled Cairo font is licensed under the SIL Open Font License 1.1
(see `src/bitaqa/assets/Cairo-OFL.txt`).
