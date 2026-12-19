# 𒂗𒈨𒅕𒃸 · RIME Enmerkar

**中文** · [English](README.en.md) · [𒁾 · Akkadian](README.md)

使用拉丁键位输入苏美尔语、阿卡德语楔形文字的 RIME 输入方案。
方案标识为 `enmerkar`，方案菜单显示名称为 **𒂗𒈨𒅕𒃸**。
本项目由已有的 Enmerkar 风格键位方案整理而来，不是独立的输入法客户端。

字形及读音数据来自 **OGSL (Oracc Global Sign List)**：

```python
OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
```

当前锁定的数据生成 **9,027 条字形—输入码映射**，覆盖 **1,848 个不同的
楔文字符串**。来源版本及校验值见 [数据记录](data/ogsl.lock.json)，
计数见 [生成统计](data/dictionary-stats.json)。不包含个人词频、用户词库或运行时数据库。

## 安装

从 [Releases](../../releases) 下载 `rime-enmerkar.zip`，按系统打开教程。
压缩包没有外层文件夹，三个方案文件位于根目录。也可以使用本仓库 `rime/` 中的文件。

| 系统 | RIME 客户端 | 安装教程 |
| --- | --- | --- |
| Linux | Fcitx5 Rime / IBus Rime | [Linux](docs/install/linux.zh-CN.md) |
| macOS | 鼠须管 Squirrel | [macOS](docs/install/macos.zh-CN.md) |
| Windows | 小狼毫 Weasel | [Windows](docs/install/windows.zh-CN.md) |
| Android | 同文 Trime | [Android](docs/install/android.zh-CN.md) |
| iOS | 仓 Hamster | [iOS](docs/install/ios.zh-CN.md) |

通用流程是：安装客户端 → 复制三个文件到 RIME 用户目录 → 启用 `enmerkar`
方案 → 重新部署 → 选择 **𒂗𒈨𒅕𒃸**。编辑现有配置前先备份，保留其他方案。
详见 [通用配置](docs/install/common.zh-CN.md)。平台教程及通用配置均提供中文、英文和阿卡德语版本。

## 输入文字

输入读音的普通拉丁键位，在候选中选择需要的楔文。例如依次输入并选字：

| 输入码 | 可选字形 |
| --- | --- |
| `en` | 𒂗 |
| `me` | 𒈨 |
| `ir` | 𒅕 |
| `kar2` | 𒃸 |
| `fa` | 𒊭 |

在读音后用主键盘数字行或小键盘输入下标。用方向键移动高亮，按空格提交选中的字形。
候选框打开时，按 `-` 向前翻页，按 `=` 向后翻页。

### 特殊读音的键位

| 键位 | 显示读音 | 键位 | 显示读音 |
| --- | --- | --- | --- |
| `h` | ḫ | `c` | ṣ |
| `x` | ṭ | `f` | š |
| `j` | ŋ | `,` | ʾ |
| `o` | ś | | |

只输入 `du` 可以浏览同音候选，继续键入数字就能缩小范围。
第一位数字后还可以接着输入。例如输入 `du10`，输入区显示 `du₁₀`，按空格后才提交 𒄭。

| 按键 | 输入区显示 | 按空格上屏 |
| --- | --- | --- |
| `e2` | e₂ | 𒂍 |
| `du2` | du₂ | 𒌅 |
| `du10` | du₁₀ | 𒄭 |
| `fa3` | ša₃ | 𒊮 |

同一读音先列无下标的字形，再按下标数值从小到大排列，最后列出下标为 `ₓ`（按键 `v`）的字形。
例如 `du₉` 排在 `du₁₀` 前面。同下标的字形按词库中的顺序排列，多次选用也不会改变顺序。

生成输入码时会规范化长元音、重音及其他读音标记，部分不同的学术转写会共用一个输入码。

### 只有数值的读音

对于 OGSL 的纯数值或分数读音，增加以 `n` 开头的输入别名：逐位使用英文
数字名，斜杠写成 `over`。它们是本项目的输入码，不是新增的古代读音。

| OGSL 读音 | 输入码 | 字形 |
| --- | --- | --- |
| `1/8` | `noneovereight` | 𒑟 |
| `1/6` | `noneoversix` | 𒑡 |
| `1/4` | `noneoverfour` | 𒑢 |

词库保留原始数字码。未输入读音时，数字键直接输入普通数字。输入分数字形请用上表中的别名。
当前构建包含 9,023 条来源读音映射和 4 条项目输入别名。

### 直接输入拉丁学术符号

先键入分号，再键入对应按键。这里输出拉丁字母或下标，不是楔文：

| 按键 | 输出 | 按键 | 输出 |
| --- | --- | --- | --- |
| `;a ;e ;i ;u` | ā ē ī ū | `;A ;E ;I ;U` | â ê î û |
| `;f ;c ;x ;h` | š ṣ ṭ ḫ | `;F ;C ;X ;H` | Š Ṣ Ṭ Ḫ |
| `;j ;o ;,` | ŋ ś ʾ | `;J ;O` | Ŋ Ś |
| `;0` … `;9` | ₀ … ₉ | `;v` | ₓ |

手机键盘必须能够把分号和相应字母作为按键发送给 RIME；部分键盘皮肤的
符号面板直接提交字符，不能触发组合码，详见手机教程。

## 数据与生成程序

`tools/build_rime_dict.py` 是原始 `enmerkar.dict.yaml` 生成程序，保留其执行逻辑。
它下载指定 OGSL XML，从 `sign` 的 `utf8` 和直接 `v` 子节点提取字形与读音，
转换输入码，去重排序后输出词库。

正式构建使用 `tools/build_dictionary.py`：锁定 OGSL 提交和 SHA-256，拒绝无效
Unicode 与空字符，规范化输入码并生成可复现词库、来源统计及符号表引用。
它不会把未编码字形或嵌套 `form` 的读音默默加入主字形。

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
rime/                 可直接部署的三个 RIME 文件
tools/                原始生成器、可复现构建与发版工具
data/                 OGSL 来源锁定和生成统计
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
