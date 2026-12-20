# Dictionary generators

[Home](../../README.en.md)

Python 3.10 or newer is sufficient. Neither entry point needs third-party
Python packages. The historical source is **OGSL (Oracc Global Sign List)**.
The current builder also uses the original Enmerkar release table and
US keyboard layout.

```python
OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
```

## Original program

`tools/build_rime_dict.py` preserves the original program's executable
logic. Only comments have been replaced. It downloads the moving XML URL,
reads the `hex` attribute of each sign's `utf8` child, takes direct `v`
readings, uses the historical ASCII key mappings for letters and indices,
removes characters outside `[a-z0-9,]`, deduplicates, sorts and writes
`enmerkar.dict.yaml` in the **current working directory**.

Run it in an isolated output directory so that it does not overwrite your
installed or release dictionary:

```sh
mkdir -p .cache/original-generator
cd .cache/original-generator
python3 ../../tools/build_rime_dict.py
```

The original program retains its historical `4.0 (Crash-Free)` header and
console messages; that label is not a claim that any input engine can never
crash. It does not pin a revision, reject every invalid character or signal
every download failure with a nonzero exit status. It is included for
provenance and the original workflow.

## Reproducible release generator

From the repository root:

```sh
python3 -m tools.build_dictionary
python3 -m tools.build_dictionary --check
```

### Source files and validation

The [Enmerkar lock](../../data/enmerkar.lock.json) pins the release commit,
paths and SHA-256 hashes for the original
[composition table](https://github.com/eggrobin/Enmerkar/blob/90f3c505325328fba76f142a38033e93f6e7cb71/Samples/IME/cpp/SampleIME/Dictionary/sign_list.utf-8.txt)
and the [US QWERTŊ layout](https://github.com/eggrobin/Enmerkar#layout).
The [OGSL lock](../../data/ogsl.lock.json) pins the supplementary XML.
The builder downloads missing inputs from those commits into `.cache/`.
It checks the bytes before replacing a stale cache. An explicit
`--input` overrides only the XML path and must match its lock.

The first 47 characters of the layout, ignoring whitespace and the byte
order mark, correspond to the unshifted keys of a US keyboard in row order.
The build verifies this layout against `tools/keyboard.py` before translating
each composition into its physical keys. The locked layout remains unchanged.
`ORACC_LAYOUT` assigns ŋ to the US J key and y to the Y key. The source
composition table writes the glide as j, so `KEYS` indexes that value under
source j and maps it to the Y key. The table parser rejects duplicate
compositions, unknown keys and invalid outputs. The only non-cuneiform
output in the composition table is the zero-width space on `/`.

### Oracc lookup spellings

The [Oracc sign list](https://oracc.museum.upenn.edu/osl/signlist/)
accepts simplified transliteration. This scheme adds `sz` for š, `s,` for ṣ,
`t,` for ṭ and `ss` for ś. The primary US key is the first choice for each
letter. `spellings` takes the product of the choices, so a value with two
such letters has four spellings. Each primary assignment is checked for
collisions before supplemental readings are added.

The pinned tables use ś initially or at the end of a reading before its
index or variant. The display rules restrict `ss` to these positions so
that `lamassu` and `dussa2` retain both s characters. Recheck the rules
when refreshing either source. The RIME scheme uses `f` for the female
determinative, `v` for variants, `j` for ŋ and `y` for y.

### Optional physical key swap

The `eng_key` lists in the schema are inactive until a user includes one
from `enmerkar.custom.yaml`. The `j` list is empty. Appending the `y` list
redirects both physical keys before spelling and overrides their Lock bindings.
Use the `/+` suffix to keep the other bindings. RIME displays the resulting
reading, so typing `ja` with the swap active shows ya. No alias or extra
dictionary is needed. See the [configuration example](../install/common.md).

### Reading sources

Enmerkar has priority. Only direct `v` children of encoded OGSL `sign`
records supply additional readings. The builder rejects missing or invalid
signs and disagreements between the `utf8` body and its hex attribute.
Nested `form` readings remain separate. A sign omitted from this XML pass
can still have an independent entry in Enmerkar.

The builder normalizes case and combining marks. It folds vowel length
and accents, maps `h` to ḫ, normalizes OGSL y to the source spelling j before
key conversion, and retains the slash in fractions. Thus both sources yield
`ya` for the glide followed by a and `ja2` for ŋa₂. The two keys are distinct
throughout lookup, preedit, comments and direct typing.
For lookup it omits punctuation such as the hyphens separating components.
Readings containing `@` or `~` modifiers are excluded from this pass.
The keyboard uses `x` for ₓ. Pure integer and fraction readings can also
use a project alias with an initial `n`, an English name for each digit
and `over` for a slash. For example, `1/8` also has `noneovereight`.

An OGSL reading can fill an unused code. When an otherwise unreachable
sign string has only occupied readings, the builder uses its first
normalized reading in sorted order and assigns an available `vN` suffix.
These extra variant numbers are project lookup keys. They do not change
an upstream code or assert a new reading. The build report records them
separately and excludes the zero-width space from the sign count.

### Direct transliteration

`SHIFT_DIRECT` pairs the shifted US keys with their `ORACC_LAYOUT` characters.
`CAPS_DIRECT` supplies the capital letters. `VOWELS` maps each mark
(`_` or `^`) and one of `aeiouAEIOU` to a single precomposed character.
The report counts all direct outputs separately from composition codes.

With Caps Lock on, `key_binder` handles the `Lock` modifier before
`speller`. A mark alone has no candidate. The next vowel supplies its
case, and `auto_select_pattern` commits the completed pair. The
`has_menu` bindings take priority over `composing` so that a highlighted
cuneiform sign is confirmed before a new letter starts.

The number row and keypad produce subscripts. An internal `[` prefix
separates the capitals and the literal Shift mappings for `_` and `^`
from the vowel prefixes. Both `Shift+6` with Caps Lock off and plain
`6` with Caps Lock on reach the same subscript ₆ entry.

Pressing the physical `[` key pages back when a menu is open and produces
a literal bracket when idle. `selector` handles `-` and `=` after the
recognizer has had a chance to match a form suffix.

### Checking the generated files

`--check` compares the exact bytes of the dictionary and statistics without
rewriting them. Regeneration
preserves existing file permissions. Newly generated files use mode
`0644` on POSIX systems.

## Candidate order

The three columns are the output string, key sequence and fixed priority.
Within a reading the unindexed form comes first. Digit runs are compared
numerically from left to right, with `x` (ₓ) after numeric indices. The
variant suffix `vN` is compared separately as an integer. Leading quantities
and `x`-prefixed catalogue codes have their own lookup path.

RIME merges spellings by descending weight. The generator assigns
consecutive weights in reverse order within each group. `sort: original`
retains file order for equal codes. All translators disable the user
dictionary. A complete form ending in `-` or `=` is recognized before
the page bindings. Keep the two lists under `recognizer/patterns/indexed`
in sync with those codes. The integration tests check the first choice of every
composition code and exercise direct characters through their key events.

## Refreshing OGSL

Identify the desired upstream commit affecting `sign/ogsl-sl.xml`. Update
the lock's source commit, immutable URL, SHA-256, byte count and retrieval
metadata after inspecting that source. Then regenerate and review the
resulting pairs and statistics. A change in upstream `master` does not
silently alter a build using the existing lock.

The locked export's last file-change date is recorded separately from its
retrieval date. A recent local build date does not imply a recent OGSL XML
revision. Source attribution and data-license terms are in
[NOTICE.md](../../NOTICE.md).
