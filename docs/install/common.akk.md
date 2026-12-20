# 𒋼𒅕𒌈𒊭𒆗𒈠𒀸𒅗𒉌

**𒁾 · Akkadian** · [English](common.md) · [中文](common.zh-CN.md)

[𒁾𒊭𒊑𒅆𒅎](../../README.md)·[`Linux`](linux.akk.md)·<br>
[`macOS`](macos.akk.md)·[`Windows`](windows.akk.md)·<br>
[`Android`](android.akk.md)·[`iOS`](ios.akk.md)

## 𒁾𒊭𒄩𒀸𒄷𒌋

𒈫𒁾𒊭`UTF-8`𒊭𒀜𒊒𒌑𒀀𒈾𒁉𒀉𒀀𒉿𒇷𒅎𒊭`RIME`𒊭𒅆𒅁𒊒𒌝𒊭𒄿𒈾𒉺𒉌𒋗𒄑𒍝𒊍𒍪𒋗𒆪𒌦.𒀀𒈾𒁉𒀉𒊭𒌑𒉡𒌓𒅆𒅁𒊑𒅎𒊭𒀝𒉡𒌋𒆷<br>
𒋫𒊭𒀝𒅗𒀭;𒀀𒈾𒁉𒀉`build/`𒊭𒁾𒊭𒅁𒁀𒉡𒌑𒆷𒋫𒊭𒀝𒅗𒀭.

```text
enmerkar.schema.yaml
enmerkar.dict.yaml
```

𒄿𒈾𒊑𒅅𒋛𒅎𒊭`ZIP`𒊭𒀀𒈾𒉌𒅆𒅖𒊭𒀊𒉺𒊒𒁾𒋗𒉡𒄿𒈾𒊑𒌍𒊑𒅅𒋛𒅎𒊭𒀝𒉡𒌋.𒄿𒈾𒁾𒊭𒁉𒀉𒉌𒍢𒅕𒋾𒅎𒊭𒅆𒅁𒊑𒅎`rime/`𒄿𒈾𒇷𒅁𒁉𒋗𒊭<br>
𒀝𒉡𒌋.𒁾𒊭𒀀𒉿𒇷𒅎𒊏𒈠𒉌𒋗,`installation.yaml`,`user.yaml`𒅇𒁾`.bin`𒊭𒄿𒈾𒈠𒀸𒅗𒉏𒊭𒉌𒅎𒅁𒁀𒉡𒌑<br>
𒊭𒉌𒅖𒆷𒋫𒊭𒀜𒁕𒅈.

## 𒊭𒅗𒀭𒋼𒅕𒁴

𒆷𒈠 `default.custom.yaml` 𒌅𒊭𒀭𒉡𒌑, 𒀀𒈾𒈾𒍝𒊑𒅎𒊭𒉌𒅖𒋗𒌅𒌨. 𒋳𒈠𒁾𒀭𒉡𒌝𒌌𒄿𒁀𒀸𒅆, 𒆠𒀀𒄠𒋗𒌅𒌨:

```yaml
patch:
  "schema_list/@next":
    schema: enmerkar
```

𒋳𒈠`patch`𒄿𒈾𒁾𒄿𒁀𒀸𒅆,𒅆𒀉𒊏𒄠𒌍𒊭𒄠𒀀𒈾𒇷𒅁𒁉𒋗𒋗𒆪𒌦;`patch`𒊭𒉌𒄠𒆷𒋫𒊭𒀜𒁕𒅈.𒋳𒈠𒋛𒀉𒊏𒄠𒊭<br>
`schema_list`𒅖𒌅𒉺𒉌𒁴𒌅𒊭𒀭𒉡𒌑,`- schema: enmerkar`𒀀𒈾𒆥𒀉𒋛𒀉𒊑𒅎𒋗𒆪𒌦.𒋼𒊑𒋾𒅗𒊭𒈾𒋾𒅎𒌑𒀫;𒋛<br>
𒀉𒊏𒄠𒊭𒋼𒅕𒋾𒄿𒊭𒈾𒋾𒅎𒆷𒌅𒊭𒀭𒉡𒌑.𒋳𒈠𒄿𒈾𒉺𒀭`RIME`𒀸𒀸𒊭𒋼𒅕𒌓𒇷𒆠𒅎𒄿𒁀𒀸𒅆,𒄿𒈾𒀸𒊑𒅎𒋗𒀀𒋾`enmerkar`𒇷𒆠.

𒋳𒈠`enmerkar`𒄿𒈾𒋛𒀉𒊑𒅎𒊭𒋼𒊑𒁴𒊭𒆠𒅔,𒊭𒉌𒅖𒆷𒋫𒊭𒀝𒅗𒀭.

𒅆𒅁𒊏𒄠𒊭`Deploy / Redeploy`𒂊𒁍𒍑𒈠𒋼𒅕𒌓**𒂗𒈨𒅕𒃸**𒇷𒆠.𒄿𒈾𒌑𒉡𒌓𒅆𒅁𒊑𒅎𒊭𒄿𒈾𒀸𒊑𒅎𒊭𒀝𒈾𒀀<br>
`Ctrl+grave`𒇻𒌑`F4`𒋼𒅕𒌓𒋗𒌦𒈾𒄠𒄿𒇷𒂊𒌋𒌋;𒋼𒅕𒌈𒊭𒀀𒉿𒇷𒅎𒊭𒉌𒅖𒅖𒊭𒀝𒅗𒀭.

### `ŋ` · `j` / `y`

𒋳𒈠𒋼𒅕𒌓𒆷𒌅𒊭𒀭𒈾,`j`→`ŋ`𒅇`y`→`y`.𒋳𒈠`y`𒀀𒈾`ŋ`𒅇`j`𒀀𒈾`y`𒆷𒉺𒋫𒄠𒋫𒄩𒀸𒊭𒄴,𒄿𒈾𒁉𒀉𒀀𒉿𒅆𒊭<br>
`RIME`𒁾`enmerkar.custom.yaml`𒆠𒀀𒄠𒋗𒌅𒌨.

𒋳𒈠𒁾𒋗𒌑𒄿𒁀𒀸𒅆,𒆷𒈠𒌅𒊭𒀭𒉡𒌑𒀀𒈾𒈾𒍝𒊑𒅎𒊭𒉌𒅖𒋗𒌅𒌨.𒋳𒈠`patch`𒄿𒈾𒁾𒄿𒁀𒀸𒅆,𒅆𒀉𒊏𒄠𒌍𒊭𒄠𒀀𒈾𒇷𒅁𒁉𒋗𒋗𒆪𒌦.<br>
`patch`𒊭𒉌𒄠𒆷𒋫𒊭𒀜𒁕𒅈.

```yaml
patch:
  "key_binder/bindings/+": { __include: enmerkar.schema:/eng_key/y }
```

𒁾𒄿𒈾`UTF-8`𒋗𒌅𒌨𒈠`Redeploy`𒂊𒁍𒍑.𒋼𒅕𒌓𒊭𒂗𒈨𒅕𒃸𒇷𒆠.

`Caps Lock`𒆷𒊭𒆠𒅔.`yal2`→𒅅·`ja`→𒉿·`Shift+Y`→`ŋ`

`Caps Lock`𒊭𒆠𒅔.`y`→`ŋ`·`Shift+Y`→`Ŋ`

𒋳𒈠`j`𒀀𒈾`ŋ`𒊭𒉌𒅖𒆷𒉺𒋫𒄠𒋫𒄩𒀸𒊭𒄴,𒄿𒈾𒆠𒀉𒅆𒀉𒊑𒅎`/j`𒀀𒊬`/y`𒋗𒆪𒌦.𒄿𒈾𒀸𒊑𒅎𒊭𒉌𒅎𒈪𒅎𒈠𒆷𒌅𒊭𒀭𒈾.<br>
𒁾𒋗𒌅𒌨𒈠`Redeploy`𒂊𒁍𒍑.

`Caps Lock`𒆷𒊭𒆠𒅔.`jal2`→𒅅·`ya`→𒉿·`Shift+J`→`ŋ`

## 𒁀𒊒𒌝𒊭𒊭𒅗𒉏

`Caps Lock`𒆷𒊭𒆠𒅔.`en`𒋗𒌅𒌨𒈠𒂗𒀀𒈬𒌨.`ca`𒇻𒌑`sza`𒋗𒌅𒌨𒈠𒊭𒀀𒈬𒌨.`,a`𒇻𒌑`s,a`𒋗𒌅𒌨𒈠𒍝𒀀𒈬𒌨<br>
.`jal2` → `ŋal₂` → 𒅅, `ya` → `ya` → 𒉿. `Shift+J` → `ŋ`, `Shift+Y` → `y`<br>
.`du10`𒋗𒌅𒌨𒈠`du₁₀`𒀀𒈬𒌨.`Space`𒇻𒁍𒌓𒈠𒄭𒇷𒆠.`Shift`𒍝𒁀𒀜𒈠`carrum`𒋗𒌅𒌨.`šarrum`𒋫<br>
𒈠𒅈.

𒄿𒈾𒉺𒀭`a e i o u`,`_`𒇻𒌑`^`𒋗𒆪𒌦.𒄿𒈾𒌑𒉡𒌓𒆷𒉺𒁴𒊭`US`,𒀀𒈾`_`,`Shift+-`𒇻𒁍𒌓.𒀀𒈾`^`,<br>
`Shift+6`𒇻𒁍𒌓.
`Caps Lock`𒇻𒁍𒌓.`_a_A^a^A16`𒋗𒌅𒌨𒈠`āĀâÂ₁₆`𒀀𒈬𒌨.`Caps Lock`𒊭𒉌𒅖𒇻𒁍𒌓.`ca`𒋗𒌅𒌨<br>
𒈠`Space`𒇻𒁍𒌓.𒊭𒋼𒇷𒅅𒆠.

𒅆𒅁𒊒𒌝𒊭𒆷𒉺𒁴𒋼𒅎`Caps Lock`𒀀𒈾`RIME`𒇷𒅖𒁓.𒋳𒈠`_a`𒋫𒊭𒀜𒁕𒅈𒈠`ā`𒆷𒋫𒈠𒅈,𒋼𒅕𒌓𒊭𒂗𒈨𒅕𒃸𒅇𒋼𒅎<br>
`Caps Lock`𒀀𒈬𒌨.𒈫𒁾𒊭`RIME`𒅖𒌅𒉌𒄑𒄭𒅎𒅖𒋼𒂗𒇷𒆠.
𒈬𒊭𒈫𒁾𒀉𒋾𒈬𒊭𒄿𒈾`manifest.json`𒊭𒁲𒊒𒋗𒋫𒄠𒄭𒅕.𒄿𒈾`version`𒈬𒅖𒋼𒂗𒇻𒌑𒊭𒆠𒅔.

𒋳𒈠`ca`𒋫𒊭𒀜𒁕𒅈𒈠𒊭𒆷𒋫𒈠𒅈,𒈫𒁾𒅖𒌅𒊑𒅅𒋛𒅎𒅖𒋼𒂗𒇷𒆠.𒇻𒌑𒌓𒊭𒁾𒌍𒋗𒁴𒄿𒈾𒉺𒀭𒌓𒊭𒁾𒈠𒄴𒊒𒁴𒊭𒆠𒅔,𒆠𒆷𒇷𒋗𒉡𒅖𒋼𒉌𒅖𒋗𒆪𒌦𒈠<br>
`Redeploy`𒂊𒁍𒍑.

𒋳𒈠𒋼𒅕𒌈𒆷𒅔𒈾𒄠𒈠𒅈,𒈬𒈫𒁾,`enmerkar`,𒋛𒀉𒊏𒄠𒊭`YAML`𒅇𒂊𒉿𒊭𒄠𒊭𒊭𒅗𒉏𒀀𒈬𒌨.𒋳𒈠𒀉𒋫𒌈𒆠𒈠𒍮𒊏𒋾𒅎𒊭𒆷𒅔<br>
𒈾𒄠𒈠𒊒𒌑𒅔𒈾𒄠𒈠𒊒𒌑,`font`𒊭𒄿𒈾𒉺𒀭𒀉𒋫𒁴𒅇𒄿𒈾𒅆𒅁𒊑𒅎𒊭𒀀𒈾𒇷𒅁𒁉𒋗𒄿𒊭𒀜𒁕𒊒𒀀𒈬𒌨.`font`𒊭𒅗𒉡𒌝𒊭𒋼𒅕𒁴𒊭𒅗𒉏𒊭𒉡<br>
𒌝;𒄿𒈾𒊑𒅅𒋛𒅎𒀭𒉌𒅎`font`𒌌𒄿𒁀𒀸𒅆.

## 𒌓𒁺𒋗𒌝𒅇𒈾𒊓𒄷𒌝

𒆷𒈠𒁾𒌅𒊭𒀭𒉡𒌑,𒁾𒅇𒋼𒅕𒌓𒊭𒀀𒉿𒇷𒅎𒊭𒉌𒅖𒋗𒌅𒌨𒈠𒌑𒀫.𒉿𒅈𒆠𒅖𒈫𒁾𒌍𒋗𒁴𒀀𒈾𒀀𒊬𒁾𒈠𒄴𒊒𒁴𒊭𒉌𒅖𒋗𒌅𒌨𒈠<br>
`Redeploy`𒂊𒁍𒍑.𒋳𒈠𒋼𒅕𒌓𒈾𒊓𒄩𒄠𒋫𒄩𒀸𒊭𒄴,`enmerkar`𒅖𒌅𒋛𒀉𒊑𒅎𒊭𒋼𒊑𒁴𒌋𒋢𒄴𒈠`Redeploy`𒂊𒁍𒍑.𒁉<br>
𒀉𒀀𒉿𒇷𒅎𒊭`RIME`𒅗𒆷𒀀𒋗𒆷𒋫𒈾𒊍𒊓𒄴;𒁾𒊭𒀀𒉿𒇷𒅎𒌑𒀫.

## 𒁾𒊭𒆷𒈠𒁲𒅎

- [𒋼𒅕𒌈𒊭 `RIME`](https://github.com/rime/home/wiki/RimeWithSchemata)
- [𒋼𒅕𒌈𒊭𒋗𒌦𒉌𒅎](https://github.com/rime/home/wiki/CustomizationGuide)
