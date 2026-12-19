# iOS — Hamster

[𒁾 · Akkadian](ios.akk.md) · **English** · [中文](ios.zh-CN.md)

[Home](../../README.en.md) · [Shared setup](common.md)

Install **Hamster (仓输入法)** and enable its keyboard in iOS keyboard
settings. This procedure follows Hamster's documented RIME schema-import
interface; newer interfaces may use different labels.

## Import the scheme

Save `rime-enmerkar.zip` from the release to Files. In Hamster, open input
scheme settings, tap **+**, select **Import Scheme**, and choose that ZIP.
The archive's two YAML files must be at the root, without an enclosing
`rime-enmerkar/` directory. The release asset is packaged that way; GitHub's
automatic source-code ZIP is not the same installation archive.

Alternatively, use the app's documented file-management or Wi-Fi import
and copy the two YAML files into **Application Files → Rime**. Edit the
application files rather than the keyboard's runtime copy.

Keep existing settings and other schemes. Do not use an import mode that
clears the entire Rime directory unless you intend to replace everything.
Enable `enmerkar` in the scheme list, or merge the patch from
[Shared setup](common.md#enable-the-scheme) into `default.custom.yaml`.
Run **RIME → Redeploy**, then select **𒂗𒈨𒅕𒃸**.

## Test the keyboard

Choose an alphabetic keyboard, type `en` and select **𒂗**.
With `Caps Lock` off, `Shift+C` gives š if the keyboard sends the shifted
key to RIME. Continuous transliteration also requires the `Caps Lock`
state. With it on, try `_a` → ā and `^a` → â. If the keyboard inserts
symbols directly or lacks a lock key, try a hardware keyboard. You can
still type cuneiform with `Caps Lock` off.
Permission requirements for an app's synchronization or custom keyboard
features are separate from this scheme's data files.

A newer application generation also has [YuanShu documentation](https://ihsiao.com/apps/hamster/v3/docs/).
Use the matching frontend's schema-import instructions rather than assuming
its menus are identical to Hamster 2.x. No physical iOS frontend verification
is claimed by the project's Linux engine tests.

## References

- [Hamster: importing schemes](https://ihsiao.com/apps/hamster/docs/guides/input_schema/)
- [Hamster: application and keyboard files](https://ihsiao.com/apps/hamster/docs/guides/file_manager/)
- [Hamster: redeployment](https://ihsiao.com/apps/hamster/docs/guides/rime/)
