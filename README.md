# 𒂗𒈨𒅕𒃸

[中文](README.zh-CN.md) · [English](README.en.md) · **𒁾**

𒂗𒈨𒅕𒃸𒌑𒉡𒌈𒀀𒈾𒊭𒁕𒊑𒅎

𒈬: `enmerkar` · `RIME`

𒅆𒀉𒊒𒌝𒅖𒌅 **OGSL (Oracc Global Sign List)**

```python
OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
```

[𒁾](data/ogsl.lock.json) · [𒈠𒉡𒌝](data/dictionary-stats.json)

## 𒋼𒅕𒌈

[𒊭𒉺𒊒𒌝](../../releases): `rime-enmerkar.zip`

𒐈𒁾𒇷𒆠

```text
enmerkar.schema.yaml
enmerkar.dict.yaml
enmerkar_symbols.dict.yaml
```

𒁾𒄿𒈾 `RIME` 𒋗𒆪𒌦

| 𒈬 | RIME | 𒋼𒅕𒌈 |
| --- | --- | --- |
| Linux | Fcitx5 / IBus | [𒋼𒅕𒌈](docs/install/linux.md) |
| macOS | Squirrel | [𒋼𒅕𒌈](docs/install/macos.md) |
| Windows | Weasel | [𒋼𒅕𒌈](docs/install/windows.md) |
| Android | Trime | [𒋼𒅕𒌈](docs/install/android.md) |
| iOS | Hamster | [𒋼𒅕𒌈](docs/install/ios.md) |

[𒋼𒅕𒌈](docs/install/common.md): `default.custom.yaml`

```yaml
patch:
  "schema_list/@next":
    schema: enmerkar
```

𒌓𒁲𒅖

𒂗𒈨𒅕𒃸𒋗𒆪𒌦

## 𒅆𒀉𒊒𒌝

𒈬𒋗𒌅𒌨

𒅆𒀉𒊏𒄠𒇷𒆠

| 𒈬 | 𒅆𒀉𒊒𒌝 |
| --- | --- |
| `en` | 𒂗 |
| `me` | 𒈨 |
| `ir` | 𒅕 |
| `kar` | 𒃸 |
| `fa` | 𒊭 |
| `noneovereight` | 𒑟 |
| `noneoversix` | 𒑡 |
| `noneoverfour` | 𒑢 |

| 𒈬 | 𒈬 |
| --- | --- |
| `h` | ḫ |
| `c` | ṣ |
| `x` | ṭ |
| `f` | š |
| `j` | ŋ |
| `,` | ʾ |
| `o` | ś |

| 𒈬 | 𒅆𒀉𒊒𒌝 |
| --- | --- |
| `;a ;e ;i ;u` | ā ē ī ū |
| `;A ;E ;I ;U` | â ê î û |
| `;f ;c ;x ;h` | š ṣ ṭ ḫ |
| `;F ;C ;X ;H` | Š Ṣ Ṭ Ḫ |
| `;j ;o ;,` | ŋ ś ʾ |
| `;J ;O` | Ŋ Ś |
| `;0` … `;9` | ₀ … ₉ |
| `;v` | ₓ |

## 𒁾𒊭𒅆𒀉𒊑𒅎

`tools/build_rime_dict.py` · `tools/build_dictionary.py`

𒌑𒉡𒌈𒀀𒈾𒊭𒁕𒊑𒅎

[𒋼𒅕𒌈](docs/development/generator.md)

```sh
python3 -m tools.build_dictionary
python3 -m tools.build_dictionary --check
python3 -m unittest discover -s tests -v
```

## 𒈠𒉡𒌝

| 𒈬 | 𒅆𒀉𒊒𒌝 |
| --- | --- |
| `0.1.0` | `𒑱.𒁹.𒑱` |
| `1.60.0` | `𒁹.𒐕.𒑱` |
| `0` | 𒑱 |
| `60` | 𒐕 |
| `61` | 𒐕𒁹 |
| `120` | 𒐖 |

[𒋼𒅕𒌈](docs/development/releases.md) · `VERSION.json`

## 𒁾

[NOTICE.md](NOTICE.md) · [LICENSE](LICENSE) · [LICENSES](LICENSES)
