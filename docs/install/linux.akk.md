# `Linux` — `Fcitx5 Rime` 𒅇 `IBus Rime`

**𒁾 · Akkadian** · [English](linux.md) · [中文](linux.zh-CN.md)

[𒁾𒊭𒊑𒅆𒅎](../../README.md) · [𒋼𒅕𒌈𒊭𒆗𒈠𒀸𒅗𒉌](common.akk.md)

## `Fcitx5 Rime`

𒄿𒈾𒈠𒀸𒅗𒉌𒅗`Fcitx5 Rime`𒊭𒁁𒂖𒈠𒀸𒅗𒉏𒄿𒈾𒀜𒁲𒉡𒋗𒆪𒌦.𒈬𒋗𒄿𒈾𒈠𒀸𒅗𒉌𒈠𒄴𒊒𒁴`fcitx5-rime`.<br>
`Fcitx5`𒀀𒈾𒅆𒅁𒊑𒅎𒊭𒀸𒊑𒅎𒊭𒀀𒉿𒇷𒅎𒋗𒆪𒌦.𒄿𒈾𒋼𒅕𒁴𒊭`Fcitx5`·`Rime`𒀀𒈾𒋛𒀉𒊑𒅎𒊭𒋼𒅕𒋾𒄿𒋗𒆪𒌦.𒋳𒈠𒆷𒅔𒈾<br>
𒄠𒈠𒅈,𒋼𒅕𒌓𒊭𒇷𒊭𒉌𒊭𒊭𒀜𒊏𒀀𒊭𒊺𒄿𒅎𒈾𒊓𒄩𒄠𒀀𒈬𒌨.𒀀𒈾𒊭𒅗𒀭`Fcitx5`𒄿𒈾𒀸𒊑𒅎𒊭𒀀𒉿𒇷𒅎𒋼𒅕𒌓𒊭<br>
[𒁁𒂖𒅆𒅁𒊑𒅎](https://fcitx-im.org/wiki/Install_Fcitx_5)𒀀𒈬𒌨.

𒁉𒀉𒀀𒉿𒇷𒅎𒊭 `RIME` 𒊭𒈠𒄴𒊒𒌋𒌝:

```text
~/.local/share/fcitx5/rime/
```

𒋳𒈠`$XDG_DATA_HOME`𒊭𒉡𒌝𒊭𒆠𒅔,`$XDG_DATA_HOME/fcitx5/rime/`𒇷𒆠.𒋳𒈠𒀀𒉿𒈝𒁉𒌓𒊭𒉌𒄠𒌑<br>
𒆠𒅔𒉡𒌑,𒅆𒅁𒊏𒄠𒊭𒄿𒈾𒉺𒀭`RIME`𒄑𒍝𒊍𒍪𒊭𒁉𒀉𒀀𒉿𒇷𒅎𒉿𒋼𒅎𒇷𒆠.

𒅖𒌅𒁉𒀉𒊭𒁾𒊭𒅆𒅁𒊑𒅎, 𒈫𒁾𒊭𒉌𒅖𒋗𒌅𒌨. `cp -i` 𒆷𒈠𒁾𒈠𒄴𒊑𒄠𒌑𒊭𒀭𒉌𒀀𒉿𒇴𒄿𒊭𒀀𒀠:

```sh
rime_dir="${XDG_DATA_HOME:-$HOME/.local/share}/fcitx5/rime"
mkdir -p "$rime_dir"
cp -i rime/enmerkar.schema.yaml rime/enmerkar.dict.yaml "$rime_dir/"
```

𒋳𒈠`ZIP`𒊭𒊭𒉺𒊑𒅎𒇷𒆠,𒈫𒁾𒊭𒄿𒈾𒊑𒌍𒊑𒅅𒋛𒅎𒊭𒀝𒉡𒌋𒊭𒉌𒅖𒋗𒌅𒌨.[𒋼𒅕𒌓𒊭𒆗𒈠𒀸𒅗𒉌](common.akk.md)𒂊𒁍<br>
𒍑𒈠`enmerkar`𒋗𒆪𒌦;𒄿𒈾`Rime` · `Deploy`𒂊𒁍𒍑.𒉿𒅈𒆠𒅖**𒂗𒈨𒅕𒃸**𒇷𒆠.

## `IBus Rime`

𒄿𒈾𒈠𒀸𒅗𒉌𒅗`ibus-rime`𒋗𒆪𒌦𒈠`Rime`𒀀𒈾𒋼𒅕𒋾𒄿`IBus`𒋗𒆪𒌦.𒁉𒀉𒀀𒉿𒇷𒅎𒊭𒈠𒄴𒊒𒌋𒌝<br>
`~/.config/ibus/rime/`:

```sh
mkdir -p "$HOME/.config/ibus/rime"
cp -i rime/enmerkar.schema.yaml rime/enmerkar.dict.yaml "$HOME/.config/ibus/rime/"
```

𒆠𒈠[𒋼𒅕𒁴𒊭𒆗𒈠𒀸𒅗𒉌](common.akk.md),`enmerkar`𒋗𒆪𒌦.𒄿𒈾`IBus Rime`·`Deploy`𒂊𒁍𒍑<br>
𒈠𒋼𒅕𒌓𒇷𒆠.𒁾𒀭𒉡𒋾𒀀𒈾`/usr/share`𒊭𒉌𒅖𒆷𒋫𒊭𒀜𒁕𒅈.

𒋳𒈠`Caps Lock`𒆷𒊭𒆠𒅔,`Shift+C`𒇻𒁍𒌓𒈠`š`𒀀𒈬𒌨.`Caps Lock`𒇻𒁍𒌓.`Shift+C`→`Š`·<br>
`_a`→`ā`·`^a`→`â`·`16`→`₁₆`.`Caps Lock`𒊭𒉌𒅖𒇻𒁍𒌓.

## 𒈪𒍢𒅕𒅆𒅁𒊑𒅎𒊭𒁀𒊑𒅎

𒅆𒅁𒊒𒊭𒁀𒊑𒅎𒋼𒅕𒌓𒄿𒈾𒁉𒀉𒀀𒉿𒇷𒅎𒊭𒉌𒅎𒊭𒀝𒉡𒌑𒈠𒄿𒈾`librime`𒀉𒋫𒁴𒊭𒀀𒉿𒈝𒄿𒆷𒀊𒉺𒌅𒄿𒁀𒅈𒊒𒌑.𒊭𒅗𒀭𒅆𒅁𒊑𒅎𒄿𒈾𒀸𒊑𒅎𒊭<br>
𒀀𒉿𒇷𒅎,𒅆𒆠𒅔𒀉𒋫𒁴𒄿𒈾𒅆𒅁𒊑𒄿𒊭𒉡𒁴,𒅇𒋼𒊑𒌈𒊭𒆗𒈠𒀸𒅗𒉌𒄿𒈾𒁀𒊑𒅎𒀭𒉌𒅎𒌌𒆠𒉡𒌋.

## 𒁾𒊭𒆷𒈠𒁲𒅎

- [`Fcitx5` 𒊭𒅗𒉡𒌝](https://fcitx-im.org/wiki/Install_Fcitx_5)
- [𒀸𒊒𒊭 `Fcitx5`](https://fcitx-im.org/wiki/Upgrade_from_Fcitx_4)
- [`IBus Rime`](https://github.com/rime/ibus-rime)
