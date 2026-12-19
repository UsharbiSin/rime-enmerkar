# Windows — Weasel

[𒁾 · Akkadian](windows.akk.md) · **English** · [中文](windows.zh-CN.md)

[Home](../../README.en.md) · [Shared setup](common.md)

Install **Weasel** from the official project. Open its **User Folder**
command from the Start menu or input-method menu. The usual default is:

```text
%APPDATA%\Rime
```

Use the folder opened by Weasel when your installation has a custom path.
Copy the release archive's two files into it:

```text
enmerkar.schema.yaml
enmerkar.dict.yaml
```

Enable `enmerkar` using [Shared setup](common.md#enable-the-scheme), or
select it in Weasel's scheme settings once available. Choose **Redeploy**
from Weasel's menu, then select **𒂗𒈨𒅕𒃸** in the scheme switcher.
Test `en` for **𒂗**.

With `Caps Lock` off, `Shift+C` gives š. Turn `Caps Lock` on and try
`Shift+C` → Š, `_a` → ā, `^a` → â and `16` → ₁₆. Turn it off to resume
cuneiform. See the [input checks](common.md#check-the-result) for details.

When editing YAML, retain UTF-8 and actual `.yaml` extensions. Windows
Explorer may hide extensions, making an accidental `.yaml.txt` difficult
to notice. Do not replace the install directory's shared RIME data.

Cuneiform rendering depends on font coverage in both Weasel and the
application receiving text. This guide does not imply a physical Windows
frontend test; portable Python tests and frontend GUI behavior are distinct.

## References

- [Weasel](https://github.com/rime/weasel)
- [RIME user directories and deployment](https://github.com/rime/home/wiki/RimeWithSchemata)
