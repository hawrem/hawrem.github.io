#!/usr/bin/env python3
"""Decode the legacy-font text layer of Bwar Nureddin's bibliography into Unicode Sorani.

The PDF stores each glyph as a Private Use code (0xF2xx) in visual, left-to-right order.
MAP was read off a rendered chart of the 201 glyphs the book uses.
"""
import re, sys

def rng(a, b, ch):
    return {c: ch for c in range(a, b + 1)}

MAP = {}
MAP.update({0x220: " ", 0x0B7: "•", 0x221: "!", 0x222: '"', 0x225: "%", 0x226: "×",
            0x228: ")", 0x229: "(",            # mirrored: the text is in visual order
            0x22B: "+", 0x22C: "،", 0x22D: "-", 0x22E: ".", 0x22F: "/",
            0x23A: ":", 0x23D: "=", 0x23F: "؟", 0x25E: ",", 0x25F: "", 0x25B: "", 0x25D: ""})
for i in range(10):
    MAP[0x230 + i] = str(i)
MAP.update(rng(0x241, 0x242, "ا")); MAP.update(rng(0x243, 0x244, "أ")); MAP[0x247] = "إ"
MAP.update(rng(0x245, 0x246, "ێ"))
MAP.update(rng(0x249, 0x24C, "ب")); MAP.update(rng(0x24D, 0x250, "ت")); MAP.update(rng(0x251, 0x254, "پ"))
MAP.update(rng(0x255, 0x258, "ج")); MAP.update({0x259: "ح", 0x25A: "ح", 0x25C: "ح", 0x260: "ح"})
MAP.update(rng(0x261, 0x264, "خ")); MAP.update(rng(0x265, 0x266, "د")); MAP.update(rng(0x267, 0x268, "ژ"))
MAP.update(rng(0x269, 0x26A, "ر")); MAP.update(rng(0x26B, 0x26C, "ز")); MAP.update(rng(0x26D, 0x270, "س"))
MAP.update(rng(0x271, 0x274, "ش")); MAP.update(rng(0x275, 0x278, "ص"))
MAP.update({0x279: "چ", 0x27A: "چ", 0x27C: "چ", 0x27E: "چ", 0x27F: "گ", 0x2F1: "گ", 0x2A1: "گ", 0x2A2: "گ"})
MAP.update(rng(0x2A3, 0x2A5, "ڤ")); MAP.update(rng(0x2A7, 0x2AA, "ع")); MAP.update(rng(0x2AB, 0x2AE, "غ"))
MAP.update(rng(0x2AF, 0x2B2, "ف")); MAP.update(rng(0x2B3, 0x2B6, "ق")); MAP.update(rng(0x2B7, 0x2BA, "ک"))
MAP.update(rng(0x2BB, 0x2BE, "ل")); MAP.update(rng(0x2BF, 0x2C2, "م")); MAP.update(rng(0x2C3, 0x2C6, "ن"))
MAP.update(rng(0x2C7, 0x2CA, "ه")); MAP.update({0x2CB: "و", 0x2CC: "و", 0x2D5: "و"})
MAP.update(rng(0x2CD, 0x2D0, "ی")); MAP.update(rng(0x2D3, 0x2D4, "ی")); MAP.update(rng(0x2D1, 0x2D2, "ە"))
MAP.update(rng(0x2D6, 0x2D7, "ئ")); MAP.update(rng(0x2DA, 0x2DB, "ۆ"))
MAP.update(rng(0x2DC, 0x2DD, "لا")); MAP.update(rng(0x2DE, 0x2DF, "ڵ")); MAP.update(rng(0x2E0, 0x2E1, "ڵا"))
# ligatures (logical order of the letters)
LIG = {0x201: "الله", 0x202: "بم", 0x203: "تم", 0x205: "لم", 0x206: "نم", 0x210: "لمح", 0x213: "لح",
       0x215: "بر", 0x216: "تر", 0x217: "یر", 0x218: "سم", 0x219: "شم", 0x21A: "له", 0x21D: "بی",
       0x21E: "تی", 0x21F: "نی", 0x280: "بج", 0x281: "بح", 0x282: "بخ", 0x284: "تح", 0x286: "لج",
       0x287: "لح", 0x288: "لخ", 0x289: "مج", 0x28A: "مح", 0x28B: "مخ", 0x28C: "نج", 0x28D: "نح",
       0x28E: "نخ", 0x28F: "یج", 0x290: "یح", 0x291: "یخ", 0x292: "بن", 0x293: "تن", 0x294: "ین",
       0x295: "لی", 0x296: "بم", 0x297: "تم", 0x298: "نم", 0x299: "یم", 0x29A: "جم", 0x29B: "حم",
       0x29C: "خم", 0x29D: "لم", 0x29E: "مم", 0x29F: "فی"}
MAP.update(LIG)
ABOVE = {0x2E4, 0x2F2}      # small v above: turns ی into ێ, و into ۆ, ل into ڵ
BELOW = {0x2F8, 0x2EA}      # small v below: turns ر into ڕ
DROP = {0x2E5, 0x2E9, 0x2EB}
UP = "\u02C7"; DOWN = "\u02EC"

HACEK_UP = {"ی": "ێ", "و": "ۆ", "ل": "ڵ", "ر": "ڕ"}

def decode_line(line):
    out = []
    for ch in line:
        o = ord(ch)
        if 0xF000 <= o <= 0xF8FF:
            c = o & 0xFFF
            if c in ABOVE: out.append(UP)
            elif c in BELOW: out.append(DOWN)
            elif c in DROP: continue
            else:
                m = MAP.get(c)
                out.append(m[::-1] if m is not None else "\uFFFD")   # reversed again below
        else:
            out.append(ch)
    s = "".join(out)[::-1]                         # visual -> logical
    s = re.sub(r"[0-9]+(?:[.,:][0-9]+)*", lambda m: m.group(0)[::-1], s)   # numbers were not mirrored
    s = re.sub(r"[A-Za-z][A-Za-z .'\-]*[A-Za-z]", lambda m: m.group(0)[::-1], s)
    return s

def attach(s):
    """Fold the loose hacek marks into the letter they sit on."""
    for mark in (UP, DOWN):
        # a mark may come out before or after its base once the line is reversed
        s = re.sub("([یولر])" + mark, lambda m: HACEK_UP[m.group(1)], s)
        s = re.sub(mark + "([یولر])", lambda m: HACEK_UP[m.group(1)], s)
    return s

def decode(text, fold=True):
    lines = [decode_line(l) for l in text.split("\n")]
    s = "\n".join(lines)
    return attach(s) if fold else s

if __name__ == "__main__":
    raw = open("all.txt", encoding="utf-8").read()
    raw = re.sub("[\u200e\u200f\u202a-\u202e\u2066-\u2069]", "", raw)
    pages = raw.split("\f")
    if len(sys.argv) > 1:
        for a in sys.argv[1:]:
            print("=== PAGE", a); print(decode(pages[int(a) - 1], fold=False))
    else:
        open("decoded.txt", "w", encoding="utf-8").write("\f".join(decode(p) for p in pages))
        print("pages", len(pages))
