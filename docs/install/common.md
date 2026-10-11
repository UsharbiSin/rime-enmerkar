# Shared setup

[𒁾 · Akkadian](common.akk.md) · **English** · [中文](common.zh-CN.md)

[Home](../../README.en.md) · [Linux](linux.md) · [macOS](macos.md) ·
[Windows](windows.md) · [Android](android.md) · [iOS](ios.md)

## Files

Install these three UTF-8 files together in the frontend's **user data
directory**, not its installation directory or compiled `build/` directory:

```text
enmerkar.schema.yaml
enmerkar.dict.yaml
enmerkar_symbols.dict.yaml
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

Use the frontend's **Deploy / Redeploy** command, then open its scheme
switcher and select **𒂗𒈨𒅕𒃸**. Desktop RIME defaults commonly provide
`Ctrl+grave` or `F4`; frontend or user settings can change those keys.

## Check the result

Type `en` and find **𒂗** among the candidates. Type `fa` and find **𒊭**.
Type `;f` for the literal character **š**, and `;0` for **₀**.

If the scheme is absent, confirm the three filenames, the enabled schema
ID `enmerkar`, valid YAML indentation and a successful deployment. If signs
appear as boxes, test font coverage in both the candidate window and the
target application. Installing a font is separate from installing a RIME
scheme; no font files are included here.

## Update or remove

Back up the existing three files and relevant custom configuration before
replacing them with another release, then redeploy. To remove the scheme,
remove its entry from your enabled schema list and redeploy; do not delete
your entire RIME user directory. Keep user-generated data unless you have
separately decided to remove it.

## References

- [RIME schema and user-directory documentation](https://github.com/rime/home/wiki/RimeWithSchemata)
- [RIME customization guide](https://github.com/rime/home/wiki/CustomizationGuide)
