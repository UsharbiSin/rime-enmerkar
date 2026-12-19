# macOS — Squirrel（鼠须管）

[𒁾 · 阿卡德语](macos.akk.md) · [English](macos.md) · **中文**

[中文首页](../../README.zh-CN.md) · [通用配置](common.zh-CN.md)

从官方项目安装 **Squirrel（鼠须管）**，在 macOS 的输入法来源设置中添加它。
按安装程序的提示完成所需的会话操作或注销后重新登录。

从 Squirrel 输入法菜单打开用户设定目录，或访问：

```text
~/Library/Rime/
```

将正式发布压缩包中的 `enmerkar.schema.yaml` 和 `enmerkar.dict.yaml`
复制到此目录，**不要放进 Squirrel 应用程序包内部**。

根据[通用配置](common.zh-CN.md#启用方案)启用 `enmerkar`。
在 Squirrel 输入法菜单选择 **Deploy（部署）**，然后在方案选择菜单中选择
**𒂗𒈨𒅕𒃸**。输入 `en` 检查 **𒂗**。

关闭 `Caps Lock` 时按 `Shift+C` 得到 š。打开 `Caps Lock` 后，试打
`Shift+C` → Š、`_a` → ā、`^a` → â 和 `16` → ₁₆。关闭后恢复楔文输入。
详见[安装检查](common.zh-CN.md#检查安装结果)。

在目标应用中使用支持楔形文字的字体。设置候选窗口字体，不代表每个目标应用也
安装或启用了相同的字体。**本项目尚未在 macOS 实机上验证 Squirrel GUI**；
这里只说明操作流程。

## 参考资料

- [Squirrel 官方项目与安装说明](https://github.com/rime/squirrel)
- [RIME 用户目录与部署](https://github.com/rime/home/wiki/RimeWithSchemata)
