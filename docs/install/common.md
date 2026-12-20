# Shared setup

[𒁾 · Akkadian](common.akk.md) · **English** · [中文](common.zh-CN.md)

[Home](../../README.en.md) · [Linux](linux.md) · [macOS](macos.md) ·
[Windows](windows.md) · [Android](android.md) · [iOS](ios.md)

## Files

Install these two UTF-8 files together in the frontend's **user data
directory**, not its installation directory or compiled `build/` directory:

```text
enmerkar.schema.yaml
enmerkar.dict.yaml
```

The release ZIP contains these files at its root. A source-code download
contains them in `rime/`. Do not copy user databases, `installation.yaml`,
`user.yaml` or another platform's compiled `.bin` files.

## Enable the scheme

Back up `default.custom.yaml` before editing. If it does not exist, create:

```yaml
patch:
  "schema_list/@next":
    schema: enmerkar
```

If it already contains `patch`, merge the new entry into that mapping;
do not add a second `patch` key. If you already override `schema_list`,
append `- schema: enmerkar` to your existing list instead. Preserve other
schemes and unrelated settings. A frontend's scheme-selection screen is
also suitable when it offers the installed scheme.

If `enmerkar` is already enabled, keep just its existing entry.

Use the frontend's **Deploy / Redeploy** command, then open its scheme
switcher and select **𒂗𒈨𒅕𒃸**. Desktop RIME defaults commonly provide
`Ctrl+grave` or `F4`; frontend or user settings can change those keys.

### Choose the key for ŋ

By default, `j` types ŋ and `y` types y. To type ŋ with `y` and y with `j`, create
or edit `enmerkar.custom.yaml` in your RIME user directory. Back up any
existing file and merge the indented line into the existing `patch:` mapping.
Avoid duplicate keys and keep your other settings.

```yaml
patch:
  "key_binder/bindings/+": { __include: enmerkar.schema:/eng_key/y }
```

Save as UTF-8, redeploy and select the scheme. Now `yal2` gives 𒅅 and `ja` gives 𒉿.
With Caps Lock off, `Shift+Y` types ŋ. With Caps Lock on, `y` types ŋ and
`Shift+Y` types Ŋ. To restore the default, replace the final `/y` with `/j`,
save and redeploy. The checks below assume the defaults.

## Check the result

With `Caps Lock` off, type `en` to find **𒂗**. Use these checks after installation or upgrade.

| Keys | Expected result |
| --- | --- |
| `ca` or `sza`, then `Space` | 𒊭 (ša) |
| `,a` or `s,a`, then `Space` | 𒍝 (ṣa) |
| `jal2` or `ya`, then `Space` | ŋal₂ → 𒅅, ya → 𒉿 |
| `Shift+J`, `Shift+Y` | ŋ, y |
| `du10`, then `Space` | Both digits stay in `du₁₀` until you commit 𒄭. |
| Hold `Shift` throughout `carrum` | `šarrum` appears immediately. |

Turn `Caps Lock` on and type `_a_A^a^A16`. Expect `āĀâÂ₁₆`. Use
`Shift+-` for `_` and `Shift+6` for `^`. Keep `Shift` down through a
vowel to capitalize it. Turn `Caps Lock` off, type `ca` and press
`Space` to confirm 𒊭.

If `_a` appears literally or gives the wrong character, keep **𒂗𒈨𒅕𒃸**
selected and turn off RIME's ASCII mode. Download `manifest.json` from
the same release as the ZIP. Compare its `version` with the `version`
fields in both YAML headers. All three should match.

If pressing `Caps Lock` changes the input source, check the system and
frontend key settings. RIME needs the lock state as well as the key itself.

If the sign for `ca` is wrong, check that both YAML files came from the
same archive. Replace both even if the extracted files have earlier
timestamps. Redeploy and select **𒂗𒈨𒅕𒃸** again.

If the scheme is absent, confirm the two filenames, the enabled schema
ID `enmerkar`, valid YAML indentation and a successful deployment. If signs
appear as boxes, test font coverage in both the candidate window and the
target application. Installing a font is separate from installing a RIME
scheme; no font files are included here.

## Update or remove

Back up your settings, replace the schema and dictionary together, then
redeploy. To remove the scheme,
remove its entry from your enabled schema list and redeploy; do not delete
your entire RIME user directory. Keep user-generated data unless you have
separately decided to remove it.

## References

- [RIME schema and user-directory documentation](https://github.com/rime/home/wiki/RimeWithSchemata)
- [RIME customization guide](https://github.com/rime/home/wiki/CustomizationGuide)
