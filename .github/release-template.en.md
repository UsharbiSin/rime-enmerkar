# 𒂗𒈨𒅕𒃸 {{version}}

This release provides the portable Enmerkar RIME scheme for entering cuneiform
with Latin keys. Install the YAML source files through a RIME frontend; the
archive is not a standalone keyboard application and contains no fonts or
personal user dictionaries.

## Changes in this release

The list below records changes since the preceding release reachable in
the current history. When no preceding release is present, it includes the
recorded history from its beginning:

{{changes}}

## Download and verify

`rime-enmerkar.zip` contains `enmerkar.schema.yaml` and `enmerkar.dict.yaml`
at the archive root. It also contains the introductions,
installation guides and license notices.

`manifest.json` records the version, source revision and SHA-256 of each
packaged file. `SHA256SUMS` gives the hashes of the ZIP and manifest. Check
these values before replacing an existing installation. These checks detect
changed bytes; they are not a digital signature or a warranty.

## Install or update

Back up your existing configuration. Copy both YAML files to your
frontend's RIME user directory, enable `enmerkar`, redeploy, and select
𒂗𒈨𒅕𒃸. Keep other schemes and personal data. Follow the relevant guide in
`docs/install/` for Linux, macOS, Windows, Android or iOS. Ordinary
installation needs neither Python nor a fresh download of OGSL.

Replace both files even if the extracted copies have earlier timestamps.
After redeployment, `ca` should give 𒊭 and `,a` should give 𒍝.

Use `j` for ŋ and `y` for y in both modes. Try `jal2` → 𒅅 and `ya` → 𒉿.
To swap the physical keys for both lookup and transliteration, follow
the `enmerkar.custom.yaml` example in `docs/install/common.md` and redeploy.
The following examples use the defaults.

With `Caps Lock` off, type `du10` to see `du₁₀`, then press `Space` to
commit 𒄭. Hold `Shift` throughout `carrum` to write `šarrum` directly.

For continuous transliteration, leave ASCII mode off and press `Caps Lock`.
Hold `Shift` for capitals. Use `Shift+-` for `_` or `Shift+6` for `^`,
then type the vowel. The pair commits one letter. Try `_a` → ā, `_A` → Ā,
`^a` → â and `^A` → Â. The number row and keypad with `Num Lock` on
produce subscript digits.

With `Caps Lock` on, type `_a_A^a^A16` for `āĀâÂ₁₆`. Turn `Caps Lock` off
to resume cuneiform.

`README.md` is the Akkadian introduction; `README.en.md` and
`README.zh-CN.md` provide English and Chinese versions. Engine tests do not
replace checks on your particular mobile keyboard and its file-access rules.

## Source and terms

The primary table and key layout come from Enmerkar. The source revision is
recorded in `data/enmerkar.lock.json`. Supplementary readings come from
OGSL (Oracc Global Sign List) at revision `{{source_commit}}`.
The source locks and build statistics are included in `data/`.
OGSL covers multiple periods. The scheme does not check Old Babylonian
grammar or orthography. A sign's appearance depends on the chosen font.

Read `NOTICE.md`, `LICENSE` and `LICENSES/` for original-code and third-party
terms. The project's MIT license does not replace the terms of OGSL data or
upstream material. This is an independent project, not an official Oracc or
RIME-frontend release.
