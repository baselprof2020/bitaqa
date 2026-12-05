# Changelog

All notable changes to this project are documented here.

## [0.1.0] - 2026-12-05

- Initial release.
- `make_card()` API: Arabic text → designed PNG card (returns a PIL Image,
  optionally saved to a path).
- Correct Arabic letter shaping and RTL layout via `arabic-reshaper` and
  `python-bidi`; bundled Cairo font (SIL OFL 1.1), no font setup needed.
- Three sizes: `post` (1080×1080), `story` (1080×1920), `wide` (1200×627).
- Four themes: `midnight`, `teal`, `sunset`, `sand` — vertical gradients
  with soft decorative circles and an accent divider above the subtitle.
- Automatic word wrapping and font-size shrink-to-fit; optional subtitle.
- `bitaqa` command-line tool with `--theme`, `--size`, `--subtitle`,
  `--font-size` options.
