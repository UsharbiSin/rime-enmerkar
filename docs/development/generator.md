# Dictionary generators

[Home](../../README.en.md)

Python 3.10 or newer is sufficient. Neither entry point needs third-party
Python packages. The source is **OGSL (Oracc Global Sign List)**:

```python
OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
```

## Original program

`tools/build_rime_dict.py` preserves the original program's executable
logic. Only comments have been replaced. It downloads the moving XML URL,
reads the `hex` attribute of each sign's `utf8` child, takes direct `v`
readings, translates the existing ASCII keyboard mappings and subscripts,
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
crash. It does not pin a revision, reject every invalid character, add the
symbol dictionary import, or signal every download failure with a nonzero
exit status. It is included for provenance and the original workflow, not
used to produce release assets directly.

## Reproducible release generator

From the repository root:

```sh
python3 -m tools.build_dictionary
python3 -m tools.build_dictionary --check
```

This entry point reads `data/ogsl.lock.json`, downloads the immutable source
URL when needed, verifies SHA-256 and caches it under `.cache/`. An obsolete
or corrupt cache is replaced only after the pinned download is verified.
Network errors and downloaded checksum mismatches fail the build without
replacing existing files. An explicit `--input` file must match the lock;
a mismatch is an error and never triggers a network fallback.

Only direct `v` readings of encoded `sign` records are used. Empty readings,
invalid code points, U+0000 and inconsistent `utf8`/`hex` values are rejected.
Readings of nested `form` records are not inherited by the parent sign.
NFC/NFKD normalization handles decomposed diacritics and vowel accents;
ASCII keyboard mappings remain `h c x f j , o` for `ḫ ṣ ṭ š ŋ ʾ ś`.
Pure integer and fraction readings also receive typeable project aliases:
`n` plus each digit spelled in English, with `/` rendered as `over`. For
example, `1/8` gets `noneovereight`. Original codes remain unchanged; alias
counts are recorded separately from source reading pairs in the statistics.

The output header imports `enmerkar_symbols`. `data/dictionary-stats.json`
records the entry counts and hashes. `--check` compares exact generated
bytes with the checked-in files and does not rewrite them. Regeneration
preserves existing destination permissions; new artifacts use mode `0644`
on systems with POSIX permissions.

## Candidate order

The release dictionary has three tab-separated columns. The first two
contain the sign and its original input code. The third gives the code a
fixed priority within its unindexed reading. The generator groups codes
by removing digits and `v`, matching the schema's spelling rule. It compares
each run of digits as a number, from left to right in compound readings.
The unmarked reading comes first, then numeric indices (including `0`),
then `v` (ₓ). Codes starting with a quantity, such as `2u`, follow the
ordinary readings so that `u₂` stays next to `u`.

RIME gives higher weights priority when it merges different spellings.
The generator assigns consecutive weights in reverse order within each
group. Signs sharing an identical code have the same weight, and
`sort: original` keeps their file order. Both lookups disable the user
dictionary, so selections do not change the order. The original generator
retains its historical two-column format.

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
