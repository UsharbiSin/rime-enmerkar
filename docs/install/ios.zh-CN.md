# iOS — Hamster（仓输入法）

[𒁾 · 阿卡德语](ios.akk.md) · [English](ios.md) · **中文**

[中文首页](../../README.zh-CN.md) · [通用配置](common.zh-CN.md)

安装 **Hamster（仓输入法）**，并在 iOS 的键盘设置中启用它。
以下步骤依据 Hamster 已公开的 RIME 方案导入说明；新版界面名称可能有所不同。

## 导入方案

从正式发布页将 `rime-enmerkar.zip` 存到“文件”（Files）应用。
在 Hamster 中打开输入方案设置，点击 **+**，选择 **Import Scheme（导入方案）**，
然后选择此 ZIP。压缩包中的两个 YAML 文件应直接位于根目录，
**不能再套一层 `rime-enmerkar/` 文件夹**。本项目正式发布的 ZIP 已按此方式打包；
GitHub 自动生成的源码 ZIP 并非同一种安装包。

也可以使用应用文档介绍的文件管理或 Wi-Fi 导入功能，把两个 YAML 文件复制到
**Application Files → Rime（应用程序文件 → Rime）**。应修改应用程序文件，
而不是键盘运行时副本。

保留现有设置及其他方案。不要使用会清空整个 Rime 目录的导入模式，
除非你确实准备替换其中的所有内容。在方案列表启用 `enmerkar`，
或者将[通用配置](common.zh-CN.md#启用方案)中的内容合并到
`default.custom.yaml`。执行 **RIME → Redeploy（重新部署）**，
随后选择 **𒂗𒈨𒅕𒃸**。

## 测试输入

使用字母布局输入 `en`，选择 **𒂗**。
关闭 `Caps Lock` 时，按 `Shift+C` 应得到 š。连续转写需要键盘向 RIME 传递
`Caps Lock` 状态。打开后可试打 `_a` → ā、`^a` → â。若软键盘直接插入符号
或无法传递锁定状态，可试用外接键盘。关闭 `Caps Lock` 仍可正常输入楔文。
同步功能或自定义键盘功能需要的权限，与本方案的词库文件并非同一回事。

新一代应用另有 [YuanShu 文档](https://ihsiao.com/apps/hamster/v3/docs/)；
应参考与你安装的版本相匹配的导入说明，不要假定它与 Hamster 2.x 菜单完全相同。
**本项目的 Linux 引擎测试不代表已完成 iOS 实机验证。**

## 参考资料

- [Hamster：导入方案](https://ihsiao.com/apps/hamster/docs/guides/input_schema/)
- [Hamster：应用文件及键盘文件](https://ihsiao.com/apps/hamster/docs/guides/file_manager/)
- [Hamster：重新部署](https://ihsiao.com/apps/hamster/docs/guides/rime/)
