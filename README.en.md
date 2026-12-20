# 𒂗𒈨𒅕𒃸 · RIME Enmerkar

[中文](README.zh-CN.md) · **English** · [𒁾 · Akkadian](README.md)

A RIME input scheme for typing Sumero-Akkadian cuneiform with Latin keys.
Its schema ID is `enmerkar`; its display name is **𒂗𒈨𒅕𒃸**.
The US layout adapts [Enmerkar](https://github.com/eggrobin/Enmerkar#layout).
For both lookup and direct typing, use `j` for ŋ and `y` for y, following the
[Oracc sign list](https://oracc.museum.upenn.edu/osl/signlist/).
To use `y` for ŋ, [swap the J and Y keys](docs/install/common.md).
Type readings for cuneiform. Hold `Shift` for a few
transliteration characters or turn on `Caps Lock` for a longer passage.

The primary table comes from Enmerkar release `𒀭𒄑𒉈𒂵𒈩`.
The build also uses **OGSL (Oracc Global Sign List)** for additional readings.

```python
OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
```

The build includes **15,574 upstream compositions** and covers **2,924
distinct cuneiform strings**. See the [Enmerkar lock](data/enmerkar.lock.json),
[OGSL lock](data/ogsl.lock.json) and [build statistics](data/dictionary-stats.json).
The package excludes personal text, learned frequencies and user databases.

## Installation

Download `rime-enmerkar.zip` from [Releases](../../releases), then follow the
platform guide. The scheme and dictionary are at the archive root. You can
also use the files in this repository's `rime/` directory.

| Platform | RIME frontend | Guide |
| --- | --- | --- |
| Linux | Fcitx5 Rime / IBus Rime | [Linux](docs/install/linux.md) |
| macOS | Squirrel | [macOS](docs/install/macos.md) |
| Windows | Weasel | [Windows](docs/install/windows.md) |
| Android | Trime | [Android](docs/install/android.md) |
| iOS | Hamster | [iOS](docs/install/ios.md) |

Install a frontend, copy both files into its RIME user directory,
enable `enmerkar`, redeploy and select **𒂗𒈨𒅕𒃸**.
Back up existing configuration and retain your other schemes.
See [shared configuration](docs/install/common.md).

## Keyboard quick reference

Use `enmerkar.schema.yaml` and `enmerkar.dict.yaml` from the same archive.
After redeployment, select **𒂗𒈨𒅕𒃸** and leave RIME's ASCII mode off.

| Keys | Caps Lock off | Caps Lock on |
| --- | --- | --- |
| `du10` | `du₁₀` → `Space` → 𒄭 | `du₁₀` |
| `Shift+C` | `š` | `Š` |
| `Shift+6` | `₆` | `^` then `a` → `â` |
| `Shift+-` | `-` | `_` then `a` → `ā` |

Turn on `Caps Lock` for continuous transliteration. For a lowercase vowel,
release `Shift` after the mark. For a capital, keep holding it through the
vowel. Type `_a_A^a^A16` to check for `āĀâÂ₁₆`. Turn `Caps Lock` off again
for cuneiform.

## Typing

Type a reading and select the intended sign from the candidates:

| Code | Available sign |
| --- | --- |
| `en` | 𒂗 |
| `me` | 𒈨 |
| `ir` | 𒅕 |
| `kar2` | 𒃸 |
| `ca` | 𒊭 |

Type the index on the number row or keypad. Select with the arrow keys
and confirm with `Space` or `Enter`. Use `Page Up` / `Page Down` or
`[` / `]` to turn pages.

The keys `-` and `=` select a simpler or more complex form when the full
code exists. For example, `gu7` gives 𒅥 and `gu7-` gives 𒅗. The `=` key
types Enmerkar's `+`, so `du5=` shows `du₅+` and gives 𒂆. With the
menu open, `-` and `=` otherwise go back and forward one page.

### Reading keys

| Key | Displayed reading | Key | Displayed reading |
| --- | --- | --- | --- |
| `c` | š | `,` | ṣ |
| `.` | ṭ | `h` | ḫ |
| `j` | ŋ | `'` | ʾ |
| `o` | ś | `x` | ₓ |

Four additional spellings come from the
[Oracc sign list lookup](https://oracc.museum.upenn.edu/osl/signlist/).
Both spellings give the same signs in the same order for a complete reading.

| Reading | Enmerkar | Oracc alternative | Sign |
| --- | --- | --- | --- |
| ša | `ca` | `sza` | 𒊭 |
| ṣa | `,a` | `s,a` | 𒍝 |
| ṭup | `.up` | `t,up` | 𒁾 |
| śa | `oa` | `ssa` | 𒊓 |

You can mix spellings. For gišmaš, `gicmac`, `giszmac`, `gicmasz` and
`giszmasz` all give 𒀣. The double s in `lamassu` stays intact.
After the complete reading, RIME may show additional matches for shorter
prefixes. These depend on which keys you typed.

Type `dijir` for diŋir and press `Space` for 𒀭. For the Akkadian glide
written j in some sources, use y. Enter `ya`, `ye`, `yi` or `yu` for 𒉿.
Switch to English mode to type literal Latin j or J.

Type `d`, `m` or `f` and confirm
to enter the determinatives 𒀭, 𒁹 or 𒊩. An apostrophe enters ʾ.

Type `du` to browse readings, or add digits to narrow the list.
You can keep typing after the first digit. For example, `du10` displays
`du₁₀` until you press `Space`. The table shows which sign each code
commits with `Space`.

| Keys | Display | Sign |
| --- | --- | --- |
| `e2` | e₂ | 𒂍 |
| `du2` | du₂ | 𒌅 |
| `du10` | du₁₀ | 𒄭 |
| `ca3` | ša₃ | 𒊮 |
| `,a` | ṣa | 𒍝 |
| `.up` | ṭup | 𒁾 |
| `dijir` | diŋir | 𒀭 |
| `jal2` | ŋal₂ | 𒅅 |
| `'a` | ʾa | 𒀪 |
| `ya` | ya | 𒉿 |
| `emexgir2` | emeₓgir₂ | 𒅨 |
| `duxv1` | duₓv1 | 𒄸 |

The unindexed reading comes first, followed by numeric indices, then
the unknown index `x` (ₓ). Use `v` and a number to select a variant.
The order is fixed, even across pages and repeated selections.
For example, `du9` precedes `du10` and `gurxv2` precedes `gurxv10`.

Input codes normalize vowel length, accents and other reading marks.
Some distinctions in scholarly transliteration share a code.

### Numbers, fractions and sign lists

Initial digits enter quantities. Switch to ASCII mode to type ordinary
digits directly. Type `x` at the beginning of a code, followed by the
list abbreviation and number, to look up a sign by catalogue entry.

| Keys | Available signs |
| --- | --- |
| `30` | 𒌍 |
| `1/2` | 𒈦 |
| `1/8` · `noneovereight` | 𒑟 |
| `1/6` · `noneoversix` | 𒑡 |
| `1/4` · `noneoverfour` | 𒑠 · 𒑢 |
| `xmzl164` · `xmea99` | 𒂗 |

The `noneover…` spellings are project shortcuts. Type `/` and confirm for a
zero-width space, or `/v1` for 𒑰. Type `;` for 𒑱 and `;v1` for 𒑲.

### Literal scholarly characters

With `Caps Lock` off and no composition in progress, hold `Shift` and press a
US keyboard key to write the corresponding character immediately.

| Keys | Output | Keys | Output |
| --- | --- | --- | --- |
| `Shift+C` | š | `Shift+,` | ṣ |
| `Shift+.` | ṭ | `Shift+H` | ḫ |
| `Shift+J` | ŋ | `Shift+O` | ś |
| `Shift+'` | ʾ | `Shift+X` | ₓ |
| `Shift+2` | ₂ | `Shift+0` | ₀ |
| `Shift+A` | a | `Shift+Y` | y |

Type `carrum` and press `Space` for 𒈗. Hold `Shift` throughout `carrum`
to write `šarrum` directly. The same gesture with `ku3sig17` produces
`ku₃sig₁₇`. Release `Shift` to resume cuneiform input.

The semicolon is reserved for cuneiform punctuation. Mobile keyboards
must pass shifted keys through to RIME.

### Continuous transliteration with Caps Lock

In **𒂗𒈨𒅕𒃸**, leave ASCII mode off and press `Caps Lock`. Letters now
appear immediately. Hold `Shift` for capitals. Press `Caps Lock`
again to resume cuneiform input.

| US keys | Caps Lock on | With Shift |
| --- | --- | --- |
| `c , . h j o y` | `š ṣ ṭ ḫ ŋ ś y` | `Š Ṣ Ṭ Ḫ Ŋ Ś Y` |

Type `carrum` for `šarrum`. Hold `Shift` on the first key for `Šarrum` or
throughout the word for `ŠARRUM`.

#### Long and circumflex vowels

Type the mark first, then the vowel. On a US keyboard, press `Shift+-`
for `_` (macron) or `Shift+6` for `^` (circumflex). Release `Shift` before
the vowel for lowercase, or keep it down for uppercase.

| Key | Long vowel | Long capital | Circumflex | Circumflex capital |
| --- | --- | --- | --- | --- |
| `a` | `_a` → ā | `_A` → Ā | `^a` → â | `^A` → Â |
| `e` | `_e` → ē | `_E` → Ē | `^e` → ê | `^E` → Ê |
| `i` | `_i` → ī | `_I` → Ī | `^i` → î | `^I` → Î |
| `o` | `_o` → ō | `_O` → Ō | `^o` → ô | `^O` → Ô |
| `u` | `_u` → ū | `_U` → Ū | `^u` → û | `^U` → Û |

The mark waits for a vowel. The second key commits one precomposed
character without a selection or a space. Press `Esc` or `Backspace`
to cancel the mark, or press `Space` to insert it literally.

Try `b_itum` → bītum, `aw_ilum` → awīlum or `c^u` → šû. A plain hyphen
in `a-na` stays a hyphen. The unmarked `o` key still gives ś.

#### Subscripts

The number row and the numeric keypad with `Num Lock` on both produce
subscripts. Type `1234567890` for `₁₂₃₄₅₆₇₈₉₀`. With `Caps Lock` off,
`Shift+6` still gives ₆ and `Shift+-` still gives a hyphen.

If a cuneiform candidate is highlighted, entering the first letter or
mark confirms that candidate as `Space` would. To discard the pending
reading, press `Esc` first.

This layer requires a frontend that reports the Caps Lock state to RIME.
If `_a` does not produce `ā`, check the keyboard and the installed files
using the [shared setup guide](docs/install/common.md#check-the-result).

## Data and generation

`tools/build_rime_dict.py` is the original generator of `enmerkar.dict.yaml`,
with its executable logic preserved. It downloads the specified OGSL XML,
extracts each sign's `utf8` value and direct `v` children, converts reading
codes, deduplicates and sorts the pairs, and writes the dictionary.

The release generator `tools/build_dictionary.py` verifies both source
revisions and SHA-256 hashes. It maps the original compositions to this scheme’s
US keys and supplements them from OGSL without overriding existing codes.
Additional strings with occupied readings receive project variant
numbers. One dictionary holds both cuneiform and transliteration entries.

```sh
python3 -m tools.build_dictionary
python3 -m tools.build_dictionary --check
python3 -m unittest discover -s tests -v
```

Installing the scheme does not require Python or downloading OGSL again.
See the [generator guide](docs/development/generator.md) for the original
script's behavior and the distinction between the two entry points.

## Versions and layout

Versions contain three integers, displayed as cuneiform tags: for example,
`𒑱.𒐊.𒑱` represents `0.5.0`. Sixty is `𒐕`, without a hyphen or trailing
zero; zero itself is `𒑱`. Integer components are stored in `VERSION.json`,
so version order does not depend on Unicode lexical sorting.
See [building and releasing](docs/development/releases.md).

```text
rime/                 Two deployable RIME files
tools/                Original generator, reproducible build and release tools
data/                 Source locks and build statistics
docs/install/         Shared setup and five platform guides
docs/development/     Generator and release documentation
tests/                Unit tests and librime input verification
.github/              Checks, releases and pull-request template
```

## Scope and licensing

OGSL covers multiple periods. This is neither an exclusively Old Babylonian
sign list nor a grammar, meaning or orthography checker. A Unicode sign's
appearance depends on the font. No fonts are bundled.

Original code and documentation use the MIT license. See
[NOTICE.md](NOTICE.md) and [LICENSES](LICENSES) for OGSL attribution and
independent upstream terms. This is not an official distribution of Oracc,
Enmerkar or any RIME frontend.
