# Sinhala Language Skills

Claude Code skills for Sinhala (සිංහල) text: font encodings, conversion, captions.

## Skills

| Skill | What it does |
|---|---|
| [sinhala-unicode-to-wijesekara](skills/sinhala-unicode-to-wijesekara/) | Unicode Sinhala → FM / Wijesekara ASCII (FM Abhaya, FM Malithi, FM Ganganee, FM Bindumathi) |
| [sinhala-unicode-to-isi](skills/sinhala-unicode-to-isi/) | Unicode Sinhala → ISI legacy font codes (IsiAlakamanda and other ISI fonts) |

More to come (other legacy font families, reverse conversion, Singlish, ...).

## Install

Copy one skill, or all, into your Claude Code skills folder:

```bash
git clone https://github.com/TharukaVishwajith/sinhala-language-skills.git
cp -R sinhala-language-skills/skills/* ~/.claude/skills/
```

## Add a new skill

1. Make `skills/<skill-name>/SKILL.md` (frontmatter `name` + `description`).
2. Put scripts and data in `skills/<skill-name>/scripts/`. Prefer Python with no external deps.
3. Add a test file and a row to the table above.

## Credits

Both mappings were checked and fixed by rendering the legacy font next to a Unicode Sinhala
font. Starting points:

- [akuruAI/pandukabhaya](https://github.com/akuruAI/pandukabhaya) (based on the UCSC LTRL tables)
- [gavi-tharaka/sinhala_convertor](https://github.com/gavi-tharaka/sinhala_convertor) (FM + ISI tables)
- [unitoisi.github.io](https://github.com/unitoisi/unitoisi.github.io) (ISI rules, read as data only)

Legacy fonts (FM, ISI) are not included here.
