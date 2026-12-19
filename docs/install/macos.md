# macOS — Squirrel

[𒁾 · Akkadian](macos.akk.md) · **English** · [中文](macos.zh-CN.md)

[Home](../../README.en.md) · [Shared setup](common.md)

Install **Squirrel** from its official project and add it in macOS input
source settings. Follow the installer's session or logout instructions.

Open Squirrel's user settings directory from the input menu, or open:

```text
~/Library/Rime/
```

Copy `enmerkar.schema.yaml` and `enmerkar.dict.yaml`
from the release archive into that directory.
Do not put them inside the Squirrel application bundle.

Enable `enmerkar` following [Shared setup](common.md#enable-the-scheme).
In Squirrel's input menu choose **Deploy**, then select **𒂗𒈨𒅕𒃸** in the
scheme switcher. Type `en` to find **𒂗**.

With `Caps Lock` off, `Shift+C` gives š. Turn `Caps Lock` on and try
`Shift+C` → Š, `_a` → ā, `^a` → â and `16` → ₁₆. Turn it off to resume
cuneiform. See the [input checks](common.md#check-the-result) for details.

Use a font with cuneiform coverage in the destination application. A
candidate-window font setting does not install or select a font in every
application. This guide does not imply that Squirrel's GUI has been tested
on a macOS device by this project.

## References

- [Squirrel and installation instructions](https://github.com/rime/squirrel)
- [RIME user directories and deployment](https://github.com/rime/home/wiki/RimeWithSchemata)
