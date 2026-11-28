---
name: sinhala-unicode-to-wijesekara
description: Convert Unicode Sinhala text to the legacy FM / Wijesekara ASCII encoding so it renders correctly with legacy Sinhala fonts such as FM Abhaya (FMAbhayax), FM Malithi, FM Ganganee, FM Bindumathi. Use when drawing Sinhala captions/subtitles/titles with an FM font, when a user asks for "FM font", "Wijesekara", "legacy Sinhala font" or "Unicode to FM", or when Sinhala text shows as wrong letters in an FM font.
---

# Sinhala Unicode → FM (Wijesekara) converter

FM fonts do not use Unicode. They put Sinhala glyphs on ASCII / Latin-1 code points
(`l` = ක, `;` = ත, `f` = ෙ ...). You must convert the text before you draw it with an FM font.

## Use

```bash
S=~/.claude/skills/sinhala-unicode-to-wijesekara/scripts/uni2fm.py
python3 $S --text "සිංහල"              # -> isxy,
python3 $S in.txt > out.txt            # file or stdin -> stdout
python3 $S --srt in.srt > out_fm.srt   # keep index + timing lines, convert text
python3 $S --runs --text "villa එකේ AI" # JSON runs, see below
```

Python: `sys.path.insert(0, ".../scripts"); from uni2fm import convert, runs`.

## Important rules

- **Latin text cannot use the FM font.** FM fonts remap ASCII, so "AI" draws as Sinhala junk.
  For mixed text use `runs()` / `--runs`: it gives `[{"text", "fm": bool}]`. Draw `fm: true`
  runs with the FM font (e.g. CoreText `FMAbhayax`) and `fm: false` runs with a normal font.
- Punctuation and digits in Sinhala runs are remapped to the FM codes (`.`→`'`, `,`→`"`,
  `?`→`@`, `(`→`^` ...). Digits stay the same.
- Repaya needs ZWJ in the input: `ර්‍ම` (ර ් U+200D ම) → repaya glyph `–` after `m`.
  `ර්ම` without ZWJ stays as visible ර් (`¾`) — same as Unicode fonts show it.
- Rakaransaya `්‍ර` → `%`, yansaya `්‍ය` → `H` (both need ZWJ, the normal Unicode form).
- Pre-base signs are reordered: `කෙ`→`fl`, `කේ`→`fla`, `කෛ`→`ffl`, `කො`→`fld`, `කෝ`→`flda`.
- Touching conjuncts (need ZWJ): `ක්‍ෂ`→`CI`, `ද්‍ධ`→`Š`, `ද්‍ව`→`„`, `ත්‍ව`→`…`, `ත්‍ථ`→`†`,
  `න්‍ද`→`‡`, `න්‍ධ`→`JO`, `ක්‍ව`→`Cj`, `ශ්‍රී`→`›`.

## Files

- `scripts/uni2fm.py` — converter (no deps).
- `scripts/fm_mapping.json` — mapping table (vowels, consonants, signs, ligatures, conjuncts, punctuation).
- `scripts/test_uni2fm.py` — sample pairs; run `python3 test_uni2fm.py`.
- `scripts/render_compare.swift` — draws Unicode (SinhalaSangamMN-Bold) above FM output (FMAbhayax)
  to PNG for a visual check. Use it after you change the mapping.

## Not certain / not covered

- Rare letters not render-checked in real words: ඏ ඐ ෟ ෳ ෲ, ඦ, ද්‍ධි `‹`, ද්‍වි `‰`, න්‍දා `ˆ`.
- Sinhala digits (෦–෯) and Latin letters are passed through unchanged.
- Mapping is for FM Abhaya; other FM-series fonts share the layout, but check one render.
