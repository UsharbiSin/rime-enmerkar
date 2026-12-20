# 𒌑𒉡𒌓𒆷𒉺𒁴𒊭𒂗𒈨𒅕𒃸
from __future__ import annotations

from collections import defaultdict
from itertools import product
import math
import re
import unicodedata

US_KEYS = (
    "`1234567890-="
    "qwertyuiop[]\\"
    "asdfghjkl;'"
    "zxcvbnm,./"
)
QWERTY = (
    "⫶1234567890-+"
    "qwertŋuiśp[]\\"
    "asdfgḫjkl:ʾ"
    "zxšvbnmṣṭ/"
)
ORACC_LAYOUT = QWERTY.translate(str.maketrans("ŋj", "yŋ"))
KEYS = dict(zip(ORACC_LAYOUT, US_KEYS, strict=True))
KEYS["j"] = KEYS.pop("y")
SHIFTED_US = (
    "~!@#$%^&*()_+"
    "QWERTYUIOP{}|"
    'ASDFGHJKL:"'
    "ZXCVBNM<>?"
)
SUBSCRIPTS = str.maketrans("0123456789x", "₀₁₂₃₄₅₆₇₈₉ₓ")
SHIFT_DIRECT = {key: letter.translate(SUBSCRIPTS)
                for key, letter in zip(SHIFTED_US, ORACC_LAYOUT, strict=True) if key != "+"}

# `[`𒄿𒈾𒇷𒅁𒁉𒅆𒅁𒊑𒅎𒈠𒊭𒆠𒅔.
CAPS_DIRECT = {"[" + key: letter.upper()
               for key, letter in zip(SHIFTED_US, ORACC_LAYOUT, strict=True)
               if key.isalpha() or key in "<>"}

# 𒄿𒈾𒉺𒀭𒄿𒀉𒁴`_`𒇻𒌑`^`𒋗𒆪𒌦.
VOWELS = {
    marker + key: vowel
    for marker, letters in (("_", "āēīōūĀĒĪŌŪ"), ("^", "âêîôûÂÊÎÔÛ"))
    for key, vowel in zip("aeiouAEIOU", letters, strict=True)
}
DIRECT = {("[" + key if key in "_^" else key): glyph
          for key, glyph in SHIFT_DIRECT.items()} | CAPS_DIRECT | VOWELS

LOOKUP = {"š": "sz", "ṣ": "s,", "ṭ": "t,", "ś": "ss"}
OGSL_CHARS = str.maketrans("₀₁₂₃₄₅₆₇₈₉ₓāēīūâêîûhy", "0123456789xaeiuaeiuḫj")
BASE = re.compile(r"[a-uwyz,.'0-9x]+(?:v[0-9]+|[-=])?")
VARIANT = re.compile(r"v([0-9]+)$")
Entry = tuple[str, str]


def check_layout(data: bytes) -> None:
    # 𒀉𒋫𒀜𒆷𒉺𒁴𒆠𒈠𒋛𒀉𒊑𒅆𒈾𒀀𒈬𒌨.
    lower = "".join(data.decode("utf-8-sig").split()[:len(US_KEYS)])
    if lower != QWERTY:
        raise ValueError("𒌑𒉡𒌓: QWERTŊ")


def spellings(value: str) -> tuple[str, ...]:
    # 𒀀𒈾𒆗𒄿𒀉𒁴𒅖𒋼𒂗𒄿𒈾𒅆𒈾𒋾𒇷𒆠.
    choices = [(KEYS[c], LOOKUP[c]) if c in LOOKUP else (KEYS[c],) for c in value]
    return tuple("".join(parts) for parts in product(*choices))


def ogsl_value(value: str) -> str | None:
    value = unicodedata.normalize("NFC", value).lower()
    if not re.fullmatch(r"[0-9]+/[0-9]+", value):
        value = value.strip("/")
    if "@" in value or "~" in value:
        return None
    value = re.sub(r"[.(){}\[\]\-]", "", value)
    value = value.translate(OGSL_CHARS)
    if not re.fullmatch(r"[a-zšṣṭḫŋʾś0-9]+[+]?|[0-9]+/[0-9]+", value):
        return None
    return value if all(c in KEYS for c in value) else None


def reading_parts(code: str) -> tuple[str, tuple[int | float, ...], str, int]:
    # 𒋳𒈠𒈪𒈾𒌈𒈪𒀉𒄩𒊏,𒈪𒈾𒀜𒍮𒊏𒁴𒀀𒈬𒌨.
    if code[0].isdigit() or code.startswith("x") or not BASE.fullmatch(code):
        return code, (), "", 0
    suffix = VARIANT.search(code)
    stem = code[:suffix.start()] if suffix else code
    modifier = stem[-1] if stem[-1] in "-=" else ""
    base = re.sub(r"[0-9x=-]", "", stem)
    indices = tuple(math.inf if part == "x" else int(part)
                    for part in re.findall(r"[0-9]+|x", stem))
    return base, indices, modifier, int(suffix[1]) if suffix else 0


def reading_weights(entries: tuple[Entry, ...]) -> dict[str, int]:
    groups = defaultdict(list)
    for code in {key for _, key in entries}:
        base, indices, modifier, variant = reading_parts(code)
        groups[base].append((indices, modifier, variant, code))
    weights = {}
    for group in groups.values():
        for weight, (*_, code) in enumerate(sorted(group, reverse=True), start=1):
            weights[code] = weight
    return weights
