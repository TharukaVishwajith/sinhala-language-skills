#!/usr/bin/env python3
"""Sample pairs (Unicode -> ISI). Each ISI value was checked by rendering with
IsiAlakamanda next to SinhalaSangamMN-Bold. Run: python3 test_uni2isi.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uni2isi import convert, runs

PAIRS = [
    ("අ ආ ඇ ඉ උ එ ඒ ඔ ඕ", "R R£ R¥ S U W A X B"),
    ("ක කා කැ කි කී කු කූ කෘ", "Y Y£ Y¥ Ã Ä Yª Y® Y¯"),
    ("කෙ කේ කෛ කො කෝ කං", "»Y »YŠ »»Y »Y£ »Y£Š Y¹"),
    ("චේ ජි ටී මී දා දු දො රු රැ ළු ඞ", "»D Ë Ò ò à ã »à y¥ ÷ † ö"),
    ("ප්‍රශ්න ක්‍රේ ව්‍යාපාර අවශ්‍ය", "r±|Šp »Y±Š {³£r£y R{|³"),
    ("ධර්‍මය ලක්‍ෂය සත්‍ව", "ov˜x z¿}x ~À{"),
    ("ඔක්කොම කපලා දැම්මා. මේ මෙච්චර ඉතුරු කරේ",
     "XYŠ»Y£v Yrz£ áKv£. »K »vDay Slªy¥ Y»M"),
    ("නැත්නම් ඒක හරි කරදරයි.", "p¥lŠpK AY ƒù Yynyx‹."),
]

def main():
    bad = 0
    for u, f in PAIRS:
        got = convert(u)
        if got != f:
            bad += 1
            print(f"FAIL {u!r}\n  want {f!r}\n  got  {got!r}")
    r = runs("villa එකේ AI")
    if [x["fm"] for x in r] != [False, True, False]:
        bad += 1; print("FAIL runs", r)
    print(f"{len(PAIRS) + 1 - bad}/{len(PAIRS) + 1} pass")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
