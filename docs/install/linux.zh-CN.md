# Linux — Fcitx5 Rime / IBus Rime

[𒁾 · 阿卡德语](linux.akk.md) · [English](linux.md) · **中文**

[中文首页](../../README.zh-CN.md) · [通用配置](common.zh-CN.md)

## Fcitx5 Rime

安装发行版提供的 Fcitx5 Rime 软件包，通常名为 `fcitx5-rime`，并配置好桌面会话的
Fcitx5。在输入法配置中添加 **Rime**；如果搜索不到，可能需要关闭语言过滤器。
桌面会话的集成方式参见 Fcitx 的官方文档。

默认 RIME 用户目录：

```text
~/.local/share/fcitx5/rime/
```

如果设置了其他 XDG 数据目录，应使用 `$XDG_DATA_HOME/fcitx5/rime/`。
对于自定义目录的安装，优先使用客户端提供的“打开用户目录”功能。

从本项目源码目录运行以下命令，把两个文件复制到用户目录；`cp -i` 可避免未经确认的覆盖：

```sh
rime_dir="${XDG_DATA_HOME:-$HOME/.local/share}/fcitx5/rime"
mkdir -p "$rime_dir"
cp -i rime/enmerkar.schema.yaml rime/enmerkar.dict.yaml "$rime_dir/"
```

如果使用正式发布 ZIP，则复制解压后根目录的两个 YAML 文件即可。
按照[通用配置](common.zh-CN.md#启用方案)启用 `enmerkar`，在 Rime 菜单选择
**Deploy（部署）**，部署完毕后切换到 **𒂗𒈨𒅕𒃸**。

## IBus Rime

通过发行版安装 `ibus-rime`，并在 IBus 输入法中添加 Rime。
默认用户目录为 `~/.config/ibus/rime/`：

```sh
mkdir -p "$HOME/.config/ibus/rime"
cp -i rime/enmerkar.schema.yaml rime/enmerkar.dict.yaml "$HOME/.config/ibus/rime/"
```

按照[通用配置](common.zh-CN.md#启用方案)启用 `enmerkar`，执行 IBus Rime 的部署操作，
然后选用方案。**不要将这些用户方案文件复制进 `/usr/share`。**

关闭 `Caps Lock` 时按 `Shift+C` 得到 š。打开 `Caps Lock` 后，试打
`Shift+C` → Š、`_a` → ā、`^a` → â 和 `16` → ₁₆。关闭后恢复楔文输入。
详见[安装检查](common.zh-CN.md#检查安装结果)。

## 测试范围

项目的集成测试会在隔离的用户目录中编译并部署方案，通过 librime 执行输入序列。
桌面环境整合、各应用中的字体显示，以及每个发行版的软件包兼容性，
不包含在这些引擎测试的保证范围内。

## 参考资料

- [Fcitx5 安装](https://fcitx-im.org/wiki/Install_Fcitx_5)
- [Fcitx5 数据目录](https://fcitx-im.org/wiki/Upgrade_from_Fcitx_4)
- [IBus Rime](https://github.com/rime/ibus-rime)
