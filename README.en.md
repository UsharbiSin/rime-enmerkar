# 𒂗𒈨𒅕𒃸 · RIME Enmerkar

[中文](README.zh-CN.md) · **English** · [𒁾 · Akkadian](README.md)

A RIME input scheme for typing Sumero-Akkadian cuneiform with Latin keys.
Its schema ID is `enmerkar`; its display name is **𒂗𒈨𒅕𒃸**.
The keyboard layout is adapted from an existing Enmerkar-style scheme.
This is a portable scheme, not a standalone keyboard application.

Sign and reading data comes from **OGSL (Oracc Global Sign List)**:

```python
OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
```

The pinned export produces **9,027 sign–code pairs**, covering **1,848 distinct
cuneiform strings**. See the [source lock](data/ogsl.lock.json) and
[build statistics](data/dictionary-stats.json). Personal text, learned
frequencies and runtime user databases are not distributed.

## Installation

Download `rime-enmerkar.zip` from [Releases](../../releases), then follow the
platform guide. The archive has no enclosing directory: the three scheme
files are at its root. Alternatively, use the files in this repository's
`rime/` directory.

| Platform | RIME frontend | Guide |
| --- | --- | --- |
| Linux | Fcitx5 Rime / IBus Rime | [Linux](docs/install/linux.md) |
| macOS | Squirrel | [macOS](docs/install/macos.md) |
| Windows | Weasel | [Windows](docs/install/windows.md) |
| Android | Trime | [Android](docs/install/android.md) |
| iOS | Hamster | [iOS](docs/install/ios.md) |

Install a frontend, copy the three files into its RIME user directory,
enable `enmerkar`, redeploy and select **𒂗𒈨𒅕𒃸**.
Back up existing configuration and retain your other schemes.
See [shared configuration](docs/install/common.md).

## Typing

Type a reading and select the intended sign from the candidates:

| Code | Available sign |
| --- | --- |
| `en` | 𒂗 |
| `me` | 𒈨 |
| `ir` | 𒅕 |
| `kar2` | 𒃸 |
| `fa` | 𒊭 |

After a reading, type its index with the number row or numeric keypad.
Use the arrow keys to move the highlight and press `Space` to commit the
selected sign. With the menu open, `-` goes back one page and `=` goes
forward one page.

### Reading keys

| Key | Displayed reading | Key | Displayed reading |
| --- | --- | --- | --- |
| `h` | ḫ | `c` | ṣ |
| `x` | ṭ | `f` | š |
| `j` | ŋ | `,` | ʾ |
| `o` | ś | | |

Type `du` to browse readings, or add digits to narrow the list.
You can keep typing after the first digit. For example, `du10` displays
`du₁₀` until you press `Space`. The table shows which sign each code
commits with `Space`.

| Keys | Display | Sign |
| --- | --- | --- |
| `e2` | e₂ | 𒂍 |
| `du2` | du₂ | 𒌅 |
| `du10` | du₁₀ | 𒄭 |
| `fa3` | ša₃ | 𒊮 |

For each reading the unindexed form comes first, followed by numeric
indices in ascending order, then `ₓ` (typed `v`). For example, `du₉` precedes
`du₁₀`. Signs with the same index keep their dictionary order. Choosing a
sign repeatedly leaves the order unchanged.

Input codes normalize vowel length, accents and other reading marks.
Some distinctions in scholarly transliteration share a code.

### Numeric-only readings

Numeric OGSL readings receive additional Latin-key aliases, prefixed by `n`.
Digits are spelled individually in English and `/` becomes `over`:

| OGSL reading | Input code | Sign |
| --- | --- | --- |
| `1/8` | `noneovereight` | 𒑟 |
| `1/6` | `noneoversix` | 𒑡 |
| `1/4` | `noneoverfour` | 𒑢 |

These aliases belong to this project. OGSL's original numeric codes are
retained in the dictionary. With no reading in progress, digits pass
through to the application. Use the aliases above for fractions.
The current build has 9,023 source reading pairs and 4 project aliases.

### Literal scholarly characters

Type a semicolon followed by a key to output a Latin character or a
subscript rather than a cuneiform sign:

| Keys | Output | Keys | Output |
| --- | --- | --- | --- |
| `;a ;e ;i ;u` | ā ē ī ū | `;A ;E ;I ;U` | â ê î û |
| `;f ;c ;x ;h` | š ṣ ṭ ḫ | `;F ;C ;X ;H` | Š Ṣ Ṭ Ḫ |
| `;j ;o ;,` | ŋ ś ʾ | `;J ;O` | Ŋ Ś |
| `;0` … `;9` | ₀ … ₉ | `;v` | ₓ |

A mobile keyboard must send the semicolon and letter as RIME key events.
A symbol panel that commits text directly cannot activate these shortcuts;
see the mobile guides.

## Data and generation

`tools/build_rime_dict.py` is the original generator of `enmerkar.dict.yaml`,
with its executable logic preserved. It downloads the specified OGSL XML,
extracts each sign's `utf8` value and direct `v` children, converts reading
codes, deduplicates and sorts the pairs, and writes the dictionary.

Release builds use `tools/build_dictionary.py`. It pins the OGSL revision
and SHA-256, rejects invalid or unencoded characters, normalizes input
codes, and produces a reproducible dictionary and statistics. Unencoded
signs and readings nested inside `form` records are not silently assigned
to the parent sign. The generated header imports the symbol dictionary.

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
`𒑱.𒁹.𒑱` represents `0.1.0`. Sixty is `𒐕`, without a hyphen or trailing
zero; zero itself is `𒑱`. Integer components are stored in `VERSION.json`,
so version order does not depend on Unicode lexical sorting.
See [building and releasing](docs/development/releases.md).

```text
rime/                 Three deployable RIME files
tools/                Original generator, reproducible build and release tools
data/                 OGSL source lock and build statistics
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
