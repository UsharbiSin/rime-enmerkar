# Windows — Weasel（小狼毫）

[𒁾 · 阿卡德语](windows.akk.md) · [English](windows.md) · **中文**

[中文首页](../../README.zh-CN.md) · [通用配置](common.zh-CN.md)

从官方项目安装 **Weasel（小狼毫）**。从开始菜单或输入法菜单打开
**User Folder（用户文件夹）**，其常见默认位置是：

```text
%APPDATA%\Rime
```

如安装位置经过自定义，应以 Weasel 实际打开的目录为准。
把正式发布包的两个方案文件复制到其中：

```text
enmerkar.schema.yaml
enmerkar.dict.yaml
```

根据[通用配置](common.zh-CN.md#启用方案)启用 `enmerkar`；
如果 Weasel 的方案设置中已列出它，也可直接勾选。
在 Weasel 菜单选择 **Redeploy（重新部署）**，然后选择 **𒂗𒈨𒅕𒃸**。
输入 `en` 检查 **𒂗**。

关闭 `Caps Lock` 时按 `Shift+C` 得到 š。打开 `Caps Lock` 后，试打
`Shift+C` → Š、`_a` → ā、`^a` → â 和 `16` → ₁₆。关闭后恢复楔文输入。
详见[安装检查](common.zh-CN.md#检查安装结果)。

编辑 YAML 文件时，保持 UTF-8 编码和真正的 `.yaml` 扩展名。
Windows 文件资源管理器可能隐藏扩展名，导致文件意外成为 `.yaml.txt`。
**不要替换 Weasel 安装目录中的共享 RIME 数据。**

楔文显示同时依赖 Weasel 候选窗口和目标应用的字体覆盖情况。
本项目的跨平台 Python 测试**不代表 Windows 实机输入法 GUI 测试**。

## 参考资料

- [Weasel 官方项目](https://github.com/rime/weasel)
- [RIME 用户目录与部署](https://github.com/rime/home/wiki/RimeWithSchemata)
