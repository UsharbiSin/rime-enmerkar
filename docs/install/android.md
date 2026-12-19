# Android — Trime

[𒁾 · Akkadian](android.akk.md) · **English** · [中文](android.zh-CN.md)

[Home](../../README.en.md) · [Shared setup](common.md)

Install **Trime** from its official distribution and enable it in Android's
keyboard settings. Open Trime's preferences and identify its configured
**user data directory**. Storage locations and access controls differ by
Trime version and Android release; do not assume that `/sdcard/rime` is
always the active directory.

Extract `rime-enmerkar.zip`, then copy the two root-level YAML files to
that user directory using a file manager or Trime's supported import/file
access mechanism. Grant only the file access needed for that location.
The source checkout's `rime/` directory contains the same two files.

Enable `enmerkar` following [Shared setup](common.md#enable-the-scheme),
then run **Deploy** in Trime. Open its input-scheme selector and choose
**𒂗𒈨𒅕𒃸**. Use an alphabetic keyboard layout, type `en`, and select **𒂗**.

With `Caps Lock` off, `Shift+C` gives š if the keyboard sends the shifted
key to RIME. Continuous transliteration also requires the `Caps Lock`
state. With it on, try `_a` → ā and `^a` → â. If the keyboard inserts
symbols directly or lacks a lock key, try a hardware keyboard. You can
still type cuneiform with `Caps Lock` off.
Tap a candidate to select it.

A missing glyph is usually a font-coverage question, not evidence that the
scheme failed to deploy. No fonts are included. Android deployment and
keyboard-layout behavior require verification on the actual device; the
project's librime tests do not substitute for that.

## References

- [Trime project and installation](https://github.com/osfans/trime)
- [Trime documentation](https://github.com/osfans/trime/wiki)
