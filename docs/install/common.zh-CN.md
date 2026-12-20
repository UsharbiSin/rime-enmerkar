# 通用配置

[𒁾 · 阿卡德语](common.akk.md) · [English](common.md) · **中文**

[中文首页](../../README.zh-CN.md) · [Linux](linux.zh-CN.md) · [macOS](macos.zh-CN.md) ·
[Windows](windows.zh-CN.md) · [Android](android.zh-CN.md) · [iOS](ios.zh-CN.md)

## 需要的文件

把以下两个 UTF-8 编码的文件一起放入所用 RIME 客户端的**用户数据目录**，
而不是程序安装目录或已编译的 `build/` 目录：

```text
enmerkar.schema.yaml
enmerkar.dict.yaml
```

正式发布的 ZIP 根目录直接包含这两个文件；下载仓库源码时，它们位于 `rime/` 下。
不要复制其他用户数据库、`installation.yaml`、`user.yaml` 或其他平台生成的 `.bin` 文件。

## 启用方案

修改前备份 `default.custom.yaml`。若此文件不存在，可新建：

```yaml
patch:
  "schema_list/@next":
    schema: enmerkar
```

如果文件已有 `patch`，把新条目合并到原有映射，**不要再添加第二个 `patch` 键**。
如果你已自行覆盖 `schema_list`，则应在已有列表追加 `- schema: enmerkar`，
不要丢弃其他输入方案和设置。客户端提供方案选择界面时，也可以在那里启用已安装的方案。

如果已启用 `enmerkar`，保留原来的条目即可，无需重复添加。

执行客户端的 **Deploy / Redeploy（部署 / 重新部署）**，然后在方案切换界面选择
**𒂗𒈨𒅕𒃸**。桌面端 RIME 常见的切换快捷键为 `Ctrl+grave` 或 `F4`，
但客户端和用户自定义设置可能改变它们。

## 检查安装结果

关闭 `Caps Lock`，输入 `en`，确认候选中有 **𒂗**。安装或升级后，可以用下面几组按键检查实际生效的键位。

| 按键 | 预期结果 |
| --- | --- |
| 输入 `ca` 或 `sza`，按空格 | 𒊭（ša） |
| 输入 `,a` 或 `s,a`，按空格 | 𒍝（ṣa） |
| 输入 `jal2` 或 `ya`，按空格 | ŋal₂ → 𒅅，ya → 𒉿 |
| 按 `Shift+J`、`Shift+Y` | 依次得到 ŋ、y。 |
| 输入 `du10`，按空格 | 先显示 `du₁₀`，按空格才提交 𒄭。 |
| 按住 `Shift` 连续输入 `carrum` | 直接上屏 `šarrum`。 |

打开 `Caps Lock`，输入 `_a_A^a^A16`，应得到 `āĀâÂ₁₆`。
按 `Shift+-` 输入 `_`，按 `Shift+6` 输入 `^`。输入大写元音时保持按住 `Shift`。
再关闭 `Caps Lock`，输入 `ca` 并按空格，应得到 𒊭。

如果 `_a` 原样上屏或输出不对，确认当前选中 **𒂗𒈨𒅕𒃸**，并关闭 RIME 西文模式。
在下载 ZIP 的同一个发布页下载 `manifest.json`。检查它的 `version` 字段，
确认与两个 YAML 文件开头的 `version` 一致。

如果按 `Caps Lock` 后切换了输入源，请检查系统和客户端的按键设置，
确保 RIME 能同时收到按键和锁定状态。

如果 `ca` 的首选字与表中不符，请检查两个 YAML 文件是否来自同一个安装包。
即使解压后的文件日期更早，也要一起替换，再重新部署并选择 **𒂗𒈨𒅕𒃸**。

如找不到方案，检查这两个文件的名称、启用的方案 ID `enmerkar`、YAML 缩进、
部署过程是否成功。若候选或目标应用内出现方框，分别检查候选窗和目标应用的字体覆盖。
**安装字体和安装 RIME 方案是两件事**；此项目不附带字体。

## 更新和移除

更新前备份自定义配置。一起替换方案和词库，重新部署。
移除时，从已启用方案列表去掉 `enmerkar` 并重新部署；
**不要删除整个 RIME 用户目录**，除非你已另外决定删除其中的个人数据。

## 参考资料

- [RIME 方案与用户目录](https://github.com/rime/home/wiki/RimeWithSchemata)
- [RIME 自定义配置](https://github.com/rime/home/wiki/CustomizationGuide)
