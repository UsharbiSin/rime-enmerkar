# 𒂗𒈨𒅕𒃸 · RIME Enmerkar

**中文** · [English](README.en.md) · [𒁾 · Akkadian](README.md)

使用拉丁键位输入苏美尔语、阿卡德语楔形文字的 RIME 输入方案。
方案标识为 `enmerkar`，方案菜单显示名称为 **𒂗𒈨𒅕𒃸**。
本方案采用 [Enmerkar 原版](https://github.com/eggrobin/Enmerkar#layout) 的美式 **QWERTŊ** 布局。
输入读音可以查找楔文。需要少量转写字符时按住 `Shift`，整段转写时打开 `Caps Lock`。

主词表来自 Enmerkar 正式版 `𒀭𒄑𒉈𒂵𒈩`，补充读音来自 **OGSL (Oracc Global Sign List)**。

```python
OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
```

本方案收录原版 **15,574 条编码**，合并后覆盖 **2,924 个不同的楔文字符串**。
详见 [Enmerkar 来源](data/enmerkar.lock.json)、[OGSL 来源](data/ogsl.lock.json)和
[生成统计](data/dictionary-stats.json)。安装包不包含个人文本、词频或用户数据库。

## 安装

从 [Releases](../../releases) 下载 `rime-enmerkar.zip`，按系统打开教程。
压缩包没有外层文件夹，两个方案文件位于根目录。也可以使用本仓库 `rime/` 中的文件。

| 系统 | RIME 客户端 | 安装教程 |
| --- | --- | --- |
| Linux | Fcitx5 Rime / IBus Rime | [Linux](docs/install/linux.zh-CN.md) |
| macOS | 鼠须管 Squirrel | [macOS](docs/install/macos.zh-CN.md) |
| Windows | 小狼毫 Weasel | [Windows](docs/install/windows.zh-CN.md) |
| Android | 同文 Trime | [Android](docs/install/android.zh-CN.md) |
| iOS | 仓 Hamster | [iOS](docs/install/ios.zh-CN.md) |

安装客户端后，将两个文件复制到 RIME 用户目录，启用 `enmerkar`
方案，重新部署并选择 **𒂗𒈨𒅕𒃸**。编辑现有配置前先备份，保留其他方案。
详见 [通用配置](docs/install/common.zh-CN.md)。平台教程及通用配置均提供中文、英文和阿卡德语版本。

## 从 0.3.0 升级到 0.4.0（`𒑱.𒐉.𒑱`）

从同一安装包中取出 `enmerkar.schema.yaml` 和 `enmerkar.dict.yaml`，
一起替换后重新部署。已启用的 `enmerkar` 无需重复添加。选择 **𒂗𒈨𒅕𒃸**，
保持 RIME 西文模式关闭。

| 按键 | 关闭 Caps Lock | 打开 Caps Lock |
| --- | --- | --- |
| `du10` | `du₁₀` → `Space` → 𒄭 | `du₁₀` |
| `Shift+C` | `š` | `Š` |
| `Shift+6` | `₆` | `^` 再按 `a` → `â` |
| `Shift+-` | `-` | `_` 再按 `a` → `ā` |

打开 `Caps Lock` 即可连续转写。输入小写元音时，按完前缀就松开 `Shift`。
输入大写元音时，按住 `Shift` 直到按完元音。试打 `_a_A^a^A16`，应直接得到
`āĀâÂ₁₆`。关闭 `Caps Lock` 即可继续输入楔文。原有读音和候选顺序不变。

### 旧版键位变化（0.2.0 至 0.3.0 · `𒑱.𒐈.𒑱`）

如果上次使用的是 0.2.0，请留意 `ca` 的变化。从 0.3.0 起，输入 `ca` 得到
𒊭（ša），原先的 𒍝（ṣa）改用 `,a`。

| 读音 | 0.2.0 | 0.3.0 | 字形 |
| --- | --- | --- | --- |
| `ša` | `fa` | `ca` | 𒊭 |
| `ṣa` | `ca` | `,a` | 𒍝 |
| `ṭup` | `xup` | `.up` | 𒁾 |
| `ŋal₂` | `jal2` | `yal2` | 𒅅 |
| `ya` → `ja` | `ya` | `ja` | 𒉿 |
| `ʾa` | `,a` | `'a` | 𒀪 |
| `emeₓgir₂` | `emevgir2` | `emexgir2` | 𒅨 |

读音中间和末尾的未知下标 ₓ 都用 `x` 输入。`duxv1` 中的 `v1` 指定 duₓ 的第一个异体。

## 输入文字

输入读音的普通拉丁键位，在候选中选择需要的楔文。例如依次输入并选字：

| 输入码 | 可选字形 |
| --- | --- |
| `en` | 𒂗 |
| `me` | 𒈨 |
| `ir` | 𒅕 |
| `kar2` | 𒃸 |
| `ca` | 𒊭 |

在读音后用数字行或小键盘输入下标。用方向键选择候选，按空格或回车确认。
按 `Page Up`、`Page Down` 或 `[`、`]` 翻页。

原版用 `-` 和 `+` 标记部分字的简化形和增繁形。例如 `gu7` 输入 𒅥，`gu7-` 输入 𒅗。
美式键盘直接按 `=` 即可输入原版的 `+`，所以 `du5=` 显示为 `du₅+`，上屏为 𒂆。
当整个编码没有对应的形体后缀时，候选框中的 `-` 和 `=` 仍然向前、向后翻页。

### 特殊读音的键位

| 键位 | 显示读音 | 键位 | 显示读音 |
| --- | --- | --- | --- |
| `c` | š | `,` | ṣ |
| `.` | ṭ | `h` | ḫ |
| `y` | ŋ | `'` | ʾ |
| `o` | ś | `x` | ₓ |

还可以用 [Oracc 字表检索栏](https://oracc.museum.upenn.edu/osl/signlist/) 的四组替代拼法。
两种写法对应同一个读音，该读音的候选和下标顺序相同。

| 读音 | Enmerkar 键位 | Oracc 兼容写法 | 字形 |
| --- | --- | --- | --- |
| ša | `ca` | `sza` | 𒊭 |
| ṣa | `,a` | `s,a` | 𒍝 |
| ṭup | `.up` | `t,up` | 𒁾 |
| śa | `oa` | `ssa` | 𒊓 |

同一读音里也可以混用。例如 gišmaš 写成 `gicmac`、`giszmac`、`gicmasz` 或
`giszmasz` 都能输入 𒀣。`lamassu` 中的两个 s 会照常保留。
完整读音的候选之后，RIME 还可能列出根据开头几个按键匹配的短读音，具体取决于实际拼法。

`j` 保留 j 的读法。单独输入 `d`、`m`、`f` 并确认，依次得到限定符 𒀭、𒁹、𒊩。
单引号用于输入 ʾ。

只输入 `du` 可以浏览同音候选，继续键入数字就能缩小范围。
第一位数字后还可以接着输入。例如输入 `du10`，输入区显示 `du₁₀`，按空格后才提交 𒄭。

| 按键 | 输入区显示 | 按空格上屏 |
| --- | --- | --- |
| `e2` | e₂ | 𒂍 |
| `du2` | du₂ | 𒌅 |
| `du10` | du₁₀ | 𒄭 |
| `ca3` | ša₃ | 𒊮 |
| `,a` | ṣa | 𒍝 |
| `.up` | ṭup | 𒁾 |
| `yal2` | ŋal₂ | 𒅅 |
| `'a` | ʾa | 𒀪 |
| `duxv1` | duₓv1 | 𒄸 |

同一读音先列无下标的字形，再按下标数值升序排列，最后列未知下标 `ₓ`（键入 `x`）。
`v` 后接数字可指定异体。同一下标内，异体也按编号升序排列。例如 `du9` 在 `du10` 前，
`gurxv2` 在 `gurxv10` 前。翻页和反复选字都不会改变顺序。

生成输入码时会规范化长元音、重音及其他读音标记，部分不同的学术转写会共用一个输入码。

### 数值、分数和字表编号

在开头输入数字可以查找楔文数值。要直接键入普通数字，请切换到英文模式。
在开头输入 `x`，再接字表缩写和编号，可以按字表号查字。

| 按键 | 可选字形 |
| --- | --- |
| `30` | 𒌍 |
| `1/2` | 𒈦 |
| `1/8` · `noneovereight` | 𒑟 |
| `1/6` · `noneoversix` | 𒑡 |
| `1/4` · `noneoverfour` | 𒑠 · 𒑢 |
| `xmzl164` · `xmea99` | 𒂗 |

`noneover…` 是本项目提供的分数别名。单独输入 `/` 并确认可插入零宽空格，
`/v1` 输入 𒑰，`;` 输入 𒑱，`;v1` 输入 𒑲。

### 直接输入拉丁学术符号

关闭 `Caps Lock`，在没有待选编码时按住 `Shift` 再按美式键盘上的对应键，即可直接上屏。

| 按键 | 输出 | 按键 | 输出 |
| --- | --- | --- | --- |
| `Shift+C` | š | `Shift+,` | ṣ |
| `Shift+.` | ṭ | `Shift+H` | ḫ |
| `Shift+Y` | ŋ | `Shift+O` | ś |
| `Shift+'` | ʾ | `Shift+X` | ₓ |
| `Shift+2` | ₂ | `Shift+0` | ₀ |
| `Shift+A` | a | `Shift+J` | j |

输入 `carrum` 后按空格，得到 𒈗。按住 `Shift` 连续输入 `carrum`，直接得到 `šarrum`。
同样，按住 `Shift` 输入 `ku3sig17` 得到 `ku₃sig₁₇`。松开 `Shift` 就能继续输入楔文。

分号用于楔文标点。手机键盘需能将带 `Shift` 的按键交给 RIME 处理。

### 打开 Caps Lock 连续转写

在 **𒂗𒈨𒅕𒃸** 方案中保持 RIME 西文模式关闭，按一次 `Caps Lock`。
此时普通字母直接上屏，按住 `Shift` 输入大写。再按一次 `Caps Lock` 即可恢复楔文输入。

| 美式键盘键位 | 打开 Caps Lock 后 | 同时按住 Shift |
| --- | --- | --- |
| `c , . h y o` | `š ṣ ṭ ḫ ŋ ś` | `Š Ṣ Ṭ Ḫ Ŋ Ś` |

输入 `carrum` 得到 `šarrum`。只在第一个字母上按住 `Shift` 得到 `Šarrum`，
全程按住则得到 `ŠARRUM`。

#### 长元音和抑扬元音

**先按音标，再按元音。** 美式键盘用 `Shift+-` 输入长音前缀 `_`，
用 `Shift+6` 输入抑扬音前缀 `^`。输入小写时，在按元音前松开 `Shift`。
输入大写时，可以一直按住 `Shift`。

| 元音键 | 小写长元音 | 大写长元音 | 小写抑扬元音 | 大写抑扬元音 |
| --- | --- | --- | --- | --- |
| `a` | `_a` → ā | `_A` → Ā | `^a` → â | `^A` → Â |
| `e` | `_e` → ē | `_E` → Ē | `^e` → ê | `^E` → Ê |
| `i` | `_i` → ī | `_I` → Ī | `^i` → î | `^I` → Î |
| `o` | `_o` → ō | `_O` → Ō | `^o` → ô | `^O` → Ô |
| `u` | `_u` → ū | `_U` → Ū | `^u` → û | `^U` → Û |

前缀会暂时显示在输入区。按下元音后，单个预组合字符直接上屏，无需选字或按空格。
按 `Esc` 或退格取消前缀，按空格可单独输入前缀本身。

例如 `b_itum` → bītum、`aw_ilum` → awīlum、`c^u` → šû。
`a-na` 中的连字符 `-` 照常输入，单按 `o` 仍得到 ś。

#### 下标

主键盘数字行和打开 `Num Lock` 的小键盘都能直接输入下标。
按 `1234567890` 得到 `₁₂₃₄₅₆₇₈₉₀`。关闭 `Caps Lock` 后，
`Shift+6` 仍输出 ₆，`Shift+-` 仍输出连字符。

如果已有高亮的楔文候选，第一个字母或音标前缀会先按空格的规则确认该候选。
如需放弃尚未提交的读音，请先按 `Esc`。

这一功能要求客户端把 `Caps Lock` 状态传给 RIME。若 `_a` 没有输出 `ā`，
请按[通用配置中的检查步骤](docs/install/common.zh-CN.md#检查安装结果)核对键盘和安装文件。

## 数据与生成程序

`tools/build_rime_dict.py` 是原始 `enmerkar.dict.yaml` 生成程序，保留其执行逻辑。
它下载指定 OGSL XML，从 `sign` 的 `utf8` 和直接 `v` 子节点提取字形与读音，
转换输入码，去重排序后输出词库。

正式构建使用 `tools/build_dictionary.py`，校验两份来源记录中的提交和 SHA-256。
先按原版键位生成输入码，再从 OGSL 补充读音。与原版重码且尚无其他输入途径的字形
会获得本项目的补充异体编号。楔文和转写字符共用一个词库。

```sh
python3 -m tools.build_dictionary
python3 -m tools.build_dictionary --check
python3 -m unittest discover -s tests -v
```

普通安装无需 Python，也无需重新下载 OGSL。
原程序的运行方法、保留行为以及两个生成入口的区别见
[生成程序说明](docs/development/generator.md)。

## 版本与文件

版本按三个整数递增，对外使用楔文标签，例如 `𒑱.𒁹.𒑱` 对应 `0.1.0`。
`60` 写作 `𒐕`，不添加连字符或尾部零；数值零使用 `𒑱`。
内部以 `VERSION.json` 保存整数，避免按 Unicode 字符顺序比较版本。
详见 [构建与发布](docs/development/releases.md)。

```text
rime/                 可直接部署的两个 RIME 文件
tools/                原始生成器、可复现构建与发版工具
data/                 两份来源记录和生成统计
docs/install/         五平台安装与通用配置
docs/development/     生成与发版说明
tests/                单元测试及 librime 输入验证
.github/              检查、发布与 PR 模板
```

## 范围与许可

OGSL 是跨时期字表；本词库不是只收古巴比伦字形的专门字表，也不检查词义、
语法或正字法。Unicode 字符的显示形态取决于字体。本项目不附带字体。

原创代码与文档使用 MIT 许可。OGSL 数据及上游 Enmerkar 内容的归属、
独立许可与保留声明见 [NOTICE.md](NOTICE.md) 和 [LICENSES](LICENSES)。
本项目不是 Oracc、Enmerkar 或任何 RIME 客户端的官方发行版。
