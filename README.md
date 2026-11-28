# Sinhala Language Skills

Claude Code skills for Sinhala (සිංහල) text: font encodings, conversion, captions.

## Skills

| Skill | What it does |
|---|---|
| [sinhala-unicode-to-wijesekara](skills/sinhala-unicode-to-wijesekara/) | Unicode Sinhala → FM / Wijesekara ASCII (FM Abhaya, FM Malithi, FM Ganganee, FM Bindumathi) |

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

The FM Abhaya mapping started from these MIT-licensed projects, then was checked and fixed
by rendering FMAbhayax next to a Unicode Sinhala font:

- [akuruAI/pandukabhaya](https://github.com/akuruAI/pandukabhaya) (based on the UCSC LTRL tables)
- [gavi-tharaka/sinhala_convertor](https://github.com/gavi-tharaka/sinhala_convertor)

FM fonts are proprietary and are not included here.
