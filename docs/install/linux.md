# Linux

[𒁾 · Akkadian](linux.akk.md) · **English** · [中文](linux.zh-CN.md)

[Home](../../README.en.md) · [Shared setup](common.md)

## Fcitx5 Rime

Install your distribution's Fcitx5 Rime package, usually `fcitx5-rime`, and
configure Fcitx5 for your desktop session. Add **Rime** in Fcitx5's input
method configuration; the language filter may need to be disabled to find
it. Desktop-session integration is covered by the Fcitx documentation.

The default RIME user directory is:

```text
~/.local/share/fcitx5/rime/
```

With a custom XDG data home, use `$XDG_DATA_HOME/fcitx5/rime/`. Prefer the
frontend's user-directory action when your installation overrides paths.

From a source checkout, copy the files without replacing global settings:

```sh
rime_dir="${XDG_DATA_HOME:-$HOME/.local/share}/fcitx5/rime"
mkdir -p "$rime_dir"
cp -i rime/enmerkar.schema.yaml rime/enmerkar.dict.yaml "$rime_dir/"
```

For a release ZIP, copy its two root-level YAML files instead. Follow
[Shared setup](common.md#enable-the-scheme), activate Rime and choose
**Deploy** from its menu. Select **𒂗𒈨𒅕𒃸** after deployment.

## IBus Rime

Install `ibus-rime` through your distribution and add Rime to IBus's input
methods. Its default user directory is `~/.config/ibus/rime/`:

```sh
mkdir -p "$HOME/.config/ibus/rime"
cp -i rime/enmerkar.schema.yaml rime/enmerkar.dict.yaml "$HOME/.config/ibus/rime/"
```

Enable `enmerkar` as in the shared guide, then use IBus Rime's deployment
command and select the scheme. Do not copy these files into `/usr/share`.

With `Caps Lock` off, `Shift+C` gives š. Turn `Caps Lock` on and try
`Shift+C` → Š, `_a` → ā, `^a` → â and `16` → ₁₆. Turn it off to resume
cuneiform. See the [input checks](common.md#check-the-result) for details.

## Verification scope

The project's integration tests compile the scheme in an isolated user
directory and send input through librime. Desktop-session configuration,
application font rendering and every distribution's packaging are separate
from those engine tests.

## References

- [Fcitx5 installation](https://fcitx-im.org/wiki/Install_Fcitx_5)
- [Fcitx5 data locations](https://fcitx-im.org/wiki/Upgrade_from_Fcitx_4)
- [IBus Rime](https://github.com/rime/ibus-rime)
