# yushu-ing/MacOverseas

来源: https://github.com/yushu-ing/MacOverseas

---

【Mac外区伴侣 / MacOverseas】原生 macOS 跨区 Apple 生态体检与解锁启动台（Liquid Glass · 简体中文 / 日本語）

## README 摘录

> [!NOTE]
> **最新动态**：作者正在测试 **macOS 27.3** 相关功能，即将发版，敬请期待。

<div align="center">

<img src="assets/icon.png" alt="Mac解锁助手 (MacOverseas) — macOS Apple Ecosystem Unlock App Icon" width="96" />

# Mac解锁助手（MacOverseas）

<p>
  <b>简体中文</b> · <a href="README.ja.md">日本語</a> · <a href="README.en.md">English</a>
</p>

**原生 macOS 跨区 Apple 生态体检与解锁启动台。**  
<sub>Native macOS unlock tool to diagnose &amp; **unlock** Apple Intelligence, ChatGPT Extension, Siri Any-Model Bridge, Apple News, Global Maps &amp; iCloud+ Private Relay.</sub>

开机免密码只读体检 · 内置跨区定位与硬件区码解锁 · 原生 Liquid Glass 质感 · 支持简体中文 / 日本語 / English  
支持 Apple Silicon（M 系列）与 Intel 芯片 · 需 macOS 13 及以上（macOS 26+ 自动启用液态玻璃）  
<sub>※ <b>Siri AI / Apple 智能</b>、<b>ChatGPT 扩展</b>与 <b>Siri 使用任何模型</b>受苹果硬件限制仅支持 <b>Apple Silicon（M 系列）</b>，Intel 芯片无法解锁，仅支持 Apple News / 国际版地图等其余 5 项免 SIP 外区功能。</sub>

<p>
  <img src="https://img.shields.io/badge/macOS-13%2B%20%7C%20Liquid%20Glass%2026%2B-111827?style=flat-square&logo=apple&logoColor=white" alt="macOS 13+" />
  <img src="https://img.shields.io/badge/Arch-Apple%20Silicon%20%26%20Intel-2563EB?style=flat-square" alt="Universal 2" />
  <img src="https://img.shields.io/badge/Version-v1.2.3-EA580C?style=flat-square" alt="Version v1.2.3" />
  <img src="https://img.shields.io/badge/Languages-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87%20%7C%20%E6%97%A5%E6%9C%AC%E8%AA%9E%20%7C%20English-7C3AED?style=flat-square" alt="Languages 简体中文 | 日本語 | English" />
  <img src="https://img.shields.io/badge/License-MIT%20%2F%20Apache--2.0-16A34A?style=flat-square" alt="License" />
</p>

<p>
  <a href="https://github.com/yushu-ing/MacOverseas/releases/download/v1.2.3/MacOverseas-1.2.3-macOS-Universal.dmg"><img src="assets/btn-download.png" alt="下载最新版本 v1.2.3 (Universal 2 DMG)" width="368" /></a>
</p>

[📦 全部版本 / ZIP](https://github.com/yushu-ing/MacOverseas/releases) · [💬 问题反馈](#问题反馈与交流) · [✨ 8 大解锁场景](#覆盖的-8-大外区解锁场景) · [🚀 快速上手](#怎么用) · [🛡 权限与隐私](#权限边界风险声明与网络隐私披露)

<p>
  <a href="https://yushu.ing"><picture><source
    media="(prefers-color-scheme: dark)" srcset="assets/studio/yushu.svg#dark" /><img
    src="assets/studio/yushu.svg" width="24%" height="76" alt="宇数工作室 · yushu.ing" /></picture></a><a href="assets/qr-wechat.png"><picture><source
    media="(prefers-color-scheme: dark)" srcset="assets/studio/wechat.svg#dark" /><img
    src="assets/studio/wechat.svg" width="19%" height="76" alt="公众号 · 小宇黑科技，查看二维码" /></picture></a><a href="https://space.bilibili.com/82363089"><picture><source
    media="(prefers-color-scheme: dark)" srcset="assets/studio/bilibili.svg#dark" /><img
    src="assets/studio/bilibili.svg" width="19%" height="76" alt="B 站 · 小宇Boi" /></picture></a><a href="https://x.com/xiaoyuboi"><picture><source
    media="(prefers-color-scheme: dark)" srcset="assets/studio/x.svg#dark" /><img
    src="assets/studio/x.svg" width="19%" height="76" alt="X · @xiaoyuboi" /></picture></a><a href="https://github.com/yushu-ing/.github/blob/main/profile/QQ.md"><picture><source
    media="(prefers-color-scheme: dark)" srcset="assets/studio/qq.svg#dark" /><img
    src="assets/studio/qq.svg" width="19%" height="76" alt="QQ · 复制号码或加入频道" /></picture></a>
</p>

<img src="assets/preview-home.png" alt="Mac解锁助手 (MacOverseas) 主界面：macOS Unlock Launchpad 全部已就绪与 8 项外区能力" width="760" />

</div>

## 问题反馈与交流

使用中遇到问题、有功能建议或想交流折腾心得，**优先推荐通过 QQ 频道反馈**（方便贴图排查、响应最快），也可以通过微信公众号、X（Twitter）或直接提交 GitHub Issue 联系小宇：

<table>
  <tr>
    <td align="center" width="33%">
      <img src="assets/qr-wechat.png" alt="微信公众号二维码" width="148" /><br />
      <b>微信公众号</b><br />
      <sub>扫码关注 · 教程更新与留言反馈</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/qr-qq-channel.png" alt="QQ 频道二维码：小宇黑科技" width="148" /><br />
      <b>QQ 频道 · 优先推荐</b><br />
      <sub>小宇黑科技 · 频道号 <code>XiaoyuBoi001</code></sub>
    </td>
    <td align="center" width="34%">
      <b>在线直达渠道</b><br /><br />
      <a href="https://x.com/xiaoyuboi"><img src="https://img.shields.io/badge/Follow-@xiaoyuboi-111827?style=for-the-badge&logo=x&logoColor=white" alt="X @xiaoyuboi" /></a><br /><br />
      <a href="https://github.com/yushu-ing/MacOverseas/issues"><img src="https://img.shields.io/badge/GitHub-提交%20Issue-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="提交 GitHub Issue" /></a><br /><br />
      <sub>动态 / 私信交流 · Bug 与需求追踪</sub>
    </td>
  </tr>
</table>

> [!IMPORTANT]
> **首次打开提示「已损坏」或「无法验证开发者」？**  
> 本软件免费开源、采用 Ad-hoc 本地签名（未购买付费 Apple 开发者公证），被系统拦截属于正常现象；**macOS 15 起仅靠右键打开已无法放行**，按下面任一方式操作一次即可：
> - **方式一（终端一行，最快）**：把解压后的 `Mac解锁助手.app` 拖入「应用程序」，在终端执行：
>   ```sh
>   xattr -dr com.apple.quarantine /Applications/Mac解锁助手.app
>   ```
> - **方式二（系统设置）**：先双击打开一次并点「完成」，再前往 **系统设置 → 隐私与安全性** 拉到底部，点击 **「仍要打开」**（或 **「允许」**）并验证密码。
> - **覆盖升级提示**：从旧版 `Mac外区伴侣.app` 升级可直接删除旧 App，原有配置与系统备份自动继承；若启用了桌面 AI「自动 ⌘V 粘贴」，升级后请在 **隐私与安全性 → 辅助功能** 重新取消并勾选一次 `Mac解锁助手`。

---

## 界面一览

<table>
  <tr>
    <td align="center" width="33%">
      <img src="assets/preview-purity.png" alt="网络纯净度 6 维体检与模型 CDN 防卡 13%" width="100%" /><br /
