# Android — Trime（同文输入法）

[𒁾 · 阿卡德语](android.akk.md) · [English](android.md) · **中文**

[中文首页](../../README.zh-CN.md) · [通用配置](common.zh-CN.md)

从官方发布渠道安装 **Trime（同文输入法）**，在 Android 的键盘设置中启用它。
进入 Trime 偏好设置，查找其当前配置的**用户数据目录**。
目录位置与文件访问权限可能随 Trime 版本和 Android 版本变化，
**不要假定 `/sdcard/rime` 始终是实际生效的路径**。

解压 `rime-enmerkar.zip`，使用文件管理器或 Trime 支持的导入／文件访问功能，
将压缩包根目录的三个 YAML 文件复制到该用户目录。
只授予访问该位置所必需的文件权限。源码仓库的 `rime/` 目录也提供同样的三个文件。

依据[通用配置](common.zh-CN.md#启用方案)启用 `enmerkar`，然后在 Trime 中执行
**Deploy（部署）**。打开方案选择器，选择 **𒂗𒈨𒅕𒃸**。
使用字母键盘布局输入 `en`，选择 **𒂗**。

输入 `;f` 或 `;0` 时，键盘必须向 RIME 分别发送两个按键事件。
有些手机符号面板会直接插入标点文字，切换到这种面板可能使两键组合失效。
可以选择合适的键盘布局，或者使用硬件键盘进行检查。
触摸候选字形即可选字，不必依赖桌面键盘数字行。

如果楔文字形显示为空框，通常应先检查字体覆盖情况，不能仅凭此判断方案部署失败。
本项目不附带字体。**Android 的实际部署和键盘布局仍需真机验证**；
现有 librime 测试不能替代真机测试。

## 参考资料

- [Trime 官方项目及安装](https://github.com/osfans/trime)
- [Trime 文档](https://github.com/osfans/trime/wiki)
