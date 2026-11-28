#!/usr/bin/env python3
"""Sample pairs (Unicode -> FM). Each FM value was checked by rendering with
FMAbhayax next to SinhalaSangamMN-Bold. Run: python3 test_uni2fm.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uni2fm import convert, runs

PAIRS = [
    # vowels
    ("අ ආ ඇ ඈ ඉ ඊ උ ඌ එ ඒ ඔ ඕ ඖ", "w wd we wE b B W W! t ta T ´ T!"),
    # pili, incl. pre-base reorder
    ("ක කා කැ කෑ කි කී කු කූ කෘ", "l ld le lE ls lS l= l+ lD"),
    ("කෙ කේ කෛ කො කෝ කෞ කං", "fl fla ffl fld flda fl! lx"),
    # ligatures
    ("චේ ජි ටී මී බි දු ලු රු රූ රැ රෑ ළු", "fÉ ð à ó ì ÿ ¨ re rE / ? ¿"),
    ("ක් ර් ම් ව් ට්", "la ¾ ï õ Ü"),
    # rakaransaya / yansaya
    ("ප්‍රශ්න ක්‍රේ ප්‍රෝ ඛ්‍රි", "m%Yak fl%a fm%da Å%"),
    ("ව්‍යාපාර ත්‍යෝ අවශ්‍ය", "jHdmdr f;Hda wjYH"),
    # repaya (ර ් ZWJ + C): mark comes after the consonant
    ("ධර්‍මය කාර්‍ය සූර්‍ය", "Ou–h ldh– iQh–"),
    # conjuncts
    ("ශ්‍රී ලක්‍ෂය බුද්‍ධ සත්‍ව", "› ,CIh nqŠ i…"),
    # SRT sample lines
    ("ඔක්කොම කපලා දැම්මා. මේ මෙච්චර ඉතුරු කරේ",
     "Tlafldu lm,d oeïud' fï fuÉpr b;=re lf¾"),
    ("නැත්නම් ඒක හරි කරදරයි.", "ke;akï tal yß lrorhs'"),
    ("පුළුවන් වෙලා වලට එනකොට", "mq¿jka fj,d j,g tkfldg"),
    # punctuation + digits
    ("1, 2. (3) 4: 5? 6!", "1\" 2' ^3& 4( 5@ 6æ"),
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
