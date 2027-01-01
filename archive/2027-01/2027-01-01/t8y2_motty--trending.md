# t8y2/motty

来源: https://github.com/t8y2/motty

---

SSH, SFTP, port forwarding, VNC/RDP, AI assistant and MCP in one native window — Go desktop app on Viva, no webview. Also runs in a browser via Docker.

## README 摘录

<div align="center">
  <p>English | <a href="README.zh-CN.md">简体中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ru.md">Русский</a></p>

  <p>
    <a href="https://qm.qq.com/cgi-bin/qm/qr?k=&group_code=1131573299"><img src="assets/badge-qq.svg" alt="QQ 群 1131573299" /></a>
    <a href="https://docs.qq.com/doc/DVXBGYnFFdm9UWkVP"><img src="assets/badge-wechat.svg" alt="微信群" /></a>
    <a href="https://discord.gg/6s5tn9H4p2"><img src="assets/badge-discord.svg" alt="Discord" /></a>
    <a href="https://linux.do/t/topic/3086528/1"><img src="assets/badge-linuxdo.svg" alt="LINUX DO Community" /></a>
    <a href="https://hub.docker.com/r/t8y2/motty-web"><img src="assets/badge-docker.svg" alt="Docker Hub: t8y2/motty-web" /></a>
  </p>

  <p>
    <a href="https://hellogithub.com/repository/t8y2/motty" target="_blank"><img src="https://api.hellogithub.com/v1/widgets/recommend.svg?rid=fbc1633f6fa949a5bd4e360f16e2bb68&amp;claim_uid=p0UjnC1TLtyvWSx&amp;theme=neutral" alt="Featured｜HelloGitHub" width="250" height="54" /></a>
    <a href="https://trendshift.io/repositories/324140?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-324140" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/324140/daily?language=Go" alt="t8y2%2Fmotty | Trendshift" width="250" height="55" /></a>
    <a href="https://atomgit.com/t8y2/motty" target="_blank" rel="noopener noreferrer"><img src="https://atomgit.com/t8y2/motty/star/new_badge.svg" alt="AtomGit G-Star" width="250" height="54" /></a>
  </p>

  <p>
    <a href="assets/readme-hero.png"><img src="assets/readme-hero.png" width="900" alt="Motty running a real session: the SFTP panel, a shell tailing a log, and the AI assistant's answer" /></a>
  </p>
  <p><sub>A real session: the file panel, a shell following a deploy log, and the assistant reading the same terminal.</sub></p>
</div>

Motty is a desktop SSH client. The terminal, the SFTP panel, port forwards,
remote desktops and an AI assistant share one window, so a session does not
need a second app for files or a browser tab for a screen. A browser build also
runs from a Docker image, for a NAS, a headless server or any machine where you
would rather not install a desktop app.

The full documentation lives at <https://motty.page/en/docs>; this file covers
the project, the packages and how to build it.

## Sponsors

<table>
  <tr>
    <td align="center" valign="middle" width="200">
      <a href="https://www.infistar.cc/register?aff=K5XPAUYA&ref_source=link"><img src="assets/sponsor-infistar-card.png" alt="Infistar" width="175" /></a>
    </td>
    <td>
      Infistar puts Claude, GPT, Gemini, Grok, DeepSeek and 200+ other models behind one key: official
      channels and 100% official models, down to 0.1% of list price, with a thousand routes switched
      automatically and the recommendation of 100+ top open-source projects. Motty users get ¥5 of credit
      by registering through this link; in Motty, choose “无限星河AI（Infistar）” under
      Settings → AI assistant → Add provider.
      <a href="https://www.infistar.cc/register?aff=K5XPAUYA&ref_source=link">Visit Infistar</a>
    </td>
  </tr>
</table>

## Screenshots

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="assets/readme-hosts.png"><img src="assets/readme-hosts.png" alt="Host list with groups, tags and colours" /></a>
    </td>
    <td width="50%" valign="top">
      <a href="assets/readme-sftp-light.png"><img src="assets/readme-sftp-light.png" alt="The SFTP file panel beside the shell, in the light appearance" /></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="assets/readme-forward-light.png"><img src="assets/readme-forward-light.png" alt="Port forwards as a table of rules, in the light appearance" /></a>
    </td>
    <td width="50%" valign="top">
      <a href="assets/readme-monitor.png"><img src="assets/readme-monitor.png" alt="A split terminal beside the resource monitor" /></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="assets/readme-dashboard.png"><img src="assets/readme-dashboard.png" alt="The dashboard's detailed overview: CPU, memory and network charts for several hosts" /></a>
    </td>
    <td width="50%" valign="top">
      <a href="assets/readme-transfers.png"><img src="assets/readme-transfers.png" alt="The transfer centre: running uploads and downloads, waiting items, history and a failed transfer" /></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="assets/readme-desktop.png"><img src="assets/readme-desktop.png" alt="A remote desktop over VNC" /></a>
    </td>
    <td width="50%" valign="top">
      <a href="assets/readme-settings-colors.png"><img src="assets/readme-settings-colors.png" alt="Terminal color schemes in Settings, in the light appearance" /></a>
    </td>
  </tr>
</table>

## Why Motty?

<table>
  <tr>
    <td width="50%" valign="top">
      <p><stro
