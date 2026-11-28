#!/usr/bin/env python3
"""Convert Unicode Sinhala text to ISI legacy font encoding (IsiAlakamanda etc.).

Usage:
  uni2isi.py [FILE]            convert FILE (or stdin) -> stdout
  uni2isi.py --text "සිංහල"     convert a string
  uni2isi.py --srt IN.srt      convert only subtitle text lines (keep index/timing)
  uni2isi.py --map other.json ...   use another mapping file (same schema)
  uni2isi.py --runs [FILE]     output JSON runs: [{"text": ..., "fm": true|false}]
                              (fm=false runs are Latin/other text: draw them with a
                               normal font, because ISI fonts remap ASCII to Sinhala)
Python 3, no external deps. Import: from uni2isi import convert, runs
"""
import json
import os
import re
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_MAP = "isi_mapping.json"
ZWJ, ZWNJ, HAL = "\u200d", "\u200c", "\u0dca"
SINHALA = re.compile(r"[\u0d80-\u0dff\u200c\u200d]")


def load_mapping(path):
    """Load a mapping JSON (same schema as fm_mapping.json) into the module."""
    global M, VOW, CON, SIG, PRE, ANU, LIG, PUN, CONJ, RAK, YAN, REP
    with open(path, encoding="utf-8") as f:
        M = json.load(f)
    VOW, CON, SIG = M["vowels"], M["consonants"], M["signs"]
    PRE, ANU, LIG, PUN = M["prebase"], M["anusvara"], M["ligatures"], M["punctuation"]
    CONJ = sorted(M["conjuncts"].items(), key=lambda kv: -len(kv[0]))
    RAK, YAN, REP = M["rakaransaya"], M["yansaya"], M["repaya"]


load_mapping(os.path.join(_HERE, DEFAULT_MAP))


def _is_con(ch):
    return ch in CON


def _syllable(s, i):
    """Parse one consonant cluster at s[i]. Return (fm_string, new_index)."""
    repaya = False
    # repaya: ර ් ZWJ + consonant
    if s.startswith("ර" + HAL + ZWJ, i) and i + 3 < len(s) and _is_con(s[i + 3]):
        repaya = True
        i += 3

    # base: conjunct (needs ZWJ) or single consonant
    base, single, whole = None, None, False
    for u, f in CONJ:
        if s.startswith(u, i):
            base = f
            # conjuncts that already include a vowel sign
            whole = u[-1] in SIG or u[-1] in PRE
            i += len(u)
            break
    if base is None:
        single = s[i]
        base = CON[single]
        i += 1

    # rakaransaya / yansaya (C ් ZWJ ර|ය)
    medial = ""
    while s.startswith(HAL + ZWJ, i) and i + 2 < len(s) and s[i + 2] in "රය":
        medial += RAK if s[i + 2] == "ර" else YAN
        i += 3

    sign = ""
    if not whole and i < len(s) and (s[i] in SIG or s[i] in PRE):
        sign = s[i]
        i += 1
        # hal + ZWJ/ZWNJ not used above (touching letters): drop the joiner
        if sign == HAL and i < len(s) and s[i] in (ZWJ, ZWNJ):
            i += 1
    anu = ""
    while i < len(s) and s[i] in ANU:
        anu += ANU[s[i]]
        i += 1

    rep = REP if repaya else ""
    lig = LIG if (single and not medial) else {}

    if sign in PRE:
        pre, suf = PRE[sign]
        cons = base
        if sign == "ේ" and single and not medial and (single + HAL) in LIG:
            cons, suf = LIG[single + HAL], ""   # කේ = fla, but චේ = fÉ
        elif sign in ("ො", "ෝ") and single and not medial and (single + "ා") in LIG:
            cons, suf = LIG[single + "ා"], suf[len(SIG["ා"]):]   # ISI: දො = »à
        return pre + cons + rep + medial + suf + anu, i

    if sign and (single + sign if single else None) in lig:
        g = lig[single + sign]
        return g[:1] + rep + g[1:] + anu, i
    if sign in ("ි", "ී") and single and medial and (single + sign) in LIG:
        # e.g. ඛ්‍රි = Å%
        return LIG[single + sign] + rep + medial + anu, i
    return base + rep + medial + SIG.get(sign, "") + anu, i


def convert(text):
    """Convert Unicode Sinhala to FM ASCII. Non-Sinhala chars: punctuation is
    remapped, other chars are passed through unchanged."""
    out, i, n = [], 0, len(text)
    while i < n:
        ch = text[i]
        if _is_con(ch) or (ch == "ර" and text.startswith("ර" + HAL + ZWJ, i)):
            f, i = _syllable(text, i)
            out.append(f)
        elif ch in VOW:
            out.append(VOW[ch])
            i += 1
            while i < n and text[i] in ANU:
                out.append(ANU[text[i]])
                i += 1
        elif ch in SIG:
            out.append(SIG[ch]); i += 1
        elif ch in PRE:
            p, s_ = PRE[ch]; out.append(p + s_); i += 1
        elif ch in ANU:
            out.append(ANU[ch]); i += 1
        elif ch in (ZWJ, ZWNJ):
            i += 1
        elif ch in PUN:
            out.append(PUN[ch]); i += 1
        else:
            out.append(ch); i += 1
    return "".join(out)


_LATIN = re.compile(r"[A-Za-z]")


def runs(text):
    """Split text into runs. Sinhala runs (with the spaces/punctuation/digits
    between them) -> converted, fm=True. Runs with Latin letters -> unchanged,
    fm=False. Use a normal font for fm=False runs."""
    tokens = re.findall(r"\s+|[^\s]+", text)
    res = []
    for t in tokens:
        if t.isspace():
            kind = None
        elif _LATIN.search(t) and not SINHALA.search(t):
            kind = False
        else:
            kind = True
        if kind is None and res:
            res[-1]["raw"] += t
            continue
        if res and res[-1]["fm"] == kind:
            res[-1]["raw"] += t
        else:
            res.append({"raw": t, "fm": True if kind is None else kind})
    return [{"text": convert(r["raw"]) if r["fm"] else r["raw"], "fm": r["fm"]} for r in res]


def convert_srt(text):
    out = []
    for line in text.split("\n"):
        if re.fullmatch(r"\s*\d+\s*", line) or "-->" in line:
            out.append(line)
        else:
            out.append(convert(line))
    return "\n".join(out)


def main(argv):
    mode, args = "plain", []
    it = iter(argv)
    text = None
    for a in it:
        if a == "--text":
            text = next(it)
        elif a == "--map":
            load_mapping(next(it))
        elif a in ("--srt", "--runs"):
            mode = a[2:]
        elif a in ("-h", "--help"):
            print(__doc__); return 0
        else:
            args.append(a)
    if text is None:
        text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    if mode == "srt":
        sys.stdout.write(convert_srt(text))
    elif mode == "runs":
        sys.stdout.write(json.dumps(runs(text), ensure_ascii=False) + "\n")
    else:
        sys.stdout.write(convert(text))
        if argv and "--text" in argv:
            sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
