---
name: sinhala-unicode-to-isi
description: Convert Unicode Sinhala text to the legacy ISI font encoding so it renders correctly with ISI-series Sinhala fonts such as IsiAlakamanda. Use when drawing Sinhala captions/subtitles/titles with an ISI font, when a user asks for "ISI font", "Isi Alakamanda" or "Unicode to ISI", or when Sinhala text shows as wrong letters in an ISI font. For FM / Wijesekara fonts use sinhala-unicode-to-wijesekara instead.
---

# Sinhala Unicode → ISI converter

ISI fonts do not use Unicode. They put Sinhala glyphs on ASCII / Latin-1 code points
(`Y` = ක, `l` = ත, `»` = ෙ ...). This is a different layout from FM fonts.
You must convert the text before you draw it with an ISI font.

## Use

```bash
S=~/.claude/skills/sinhala-unicode-to-isi/scripts/uni2isi.py
python3 $S --text "සිංහල"              # -> ~‹¹ƒz
python3 $S in.txt > out.txt            # file or stdin -> stdout
python3 $S --srt in.srt > out_isi.srt  # keep index + timing lines, convert text
python3 $S --runs --text "villa එකේ AI" # JSON runs, see below
```

Python: `sys.path.insert(0, ".../scripts"); from uni2isi import convert, runs`.

## Important rules

- **Latin text cannot use the ISI font.** ISI fonts remap ASCII letters and `[ ] { } | ~ \``.
  For mixed text use `runs()` / `--runs`: it gives `[{"text", "fm": bool}]`
  (`fm` = "legacy font run"). Draw `fm: true` runs with the ISI font and
  `fm: false` runs with a normal font.
- Digits and common punctuation (`. , ( ) : ; ! ? ' " %`) keep the same codes in ISI fonts.
- Repaya needs ZWJ in the input: `ර්‍ම` → `v˜` (repaya glyph `˜` U+02DC after the consonant).
  `ර්ම` without ZWJ stays as visible ර් (`M`).
- Rakaransaya `්‍ර` → `±`, yansaya `්‍ය` → `³`.
- Pre-base signs are reordered: `කෙ`→`»Y`, `කේ`→`»YŠ`, `කෛ`→`»»Y`, `කො`→`»Y£`, `කෝ`→`»Y£Š`.
- Many consonant + sign pairs have their own glyph (කි `Ã`, දා `à`, දු `ã`, රු `y¥` ...);
  these are in `ligatures` in the mapping.

## Files

- `scripts/uni2isi.py` — converter (no deps; same engine as the FM skill, other mapping).
- `scripts/isi_mapping.json` — mapping table.
- `scripts/test_uni2isi.py` — sample pairs; run `python3 test_uni2isi.py`.
- `scripts/render_compare.swift` — draws Unicode above ISI output to PNG for a visual check.
  The ISI font can be a .ttf path (fonts are not included in this repo).

## Not certain / not covered

- Repaya glyph `˜` was picked by visual match; `œ` and `›` look like close variants.
- No ISI glyph found for: ඎ ඏ ඐ ඦ, and touching ද්‍ධ ද්‍ව ශ්‍රී — they fall back to
  separate letters (ද්ධ, ද්ව, ශ්‍රී built from parts). ඎ/ඦ pass through as Unicode.
- Checked only with IsiAlakamanda. Other ISI fonts share the layout, but check one render.
- Some ISI glyphs (ඤ ඥ ද ඳ) have long tails that touch the next letter; this is the font design.
