# BitterSecurity/Decepticon

来源: https://github.com/BitterSecurity/Decepticon

---

Autonomous Hacking Agent for Red Team

## README 摘录

<a href="README.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Language-English-blue?style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Language-English-blue?style=for-the-badge" alt="English"/>
  </picture>
</a>
<a href="README_KO.md">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Language-한국어-red?style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Language-한국어-red?style=for-the-badge" alt="한국어"/>
  </picture>
</a>

<div align="center">
  <img src="assets/logo_banner.png" alt="Decepticon Logo">
</div>

<h1 align="center">Decepticon — Autonomous Red Team Agent</h1>

> **What you can install:** The [latest final OSS release](https://github.com/BitterSecurity/Decepticon/releases/latest) provides the terminal CLI and its Docker Compose stack. The Rust runtime is an opt-in source preview. The new native desktop app and upcoming self-hosted web workspace are not part of the current OSS installer.

<p align="center"><i>"Another AI hacker? Let us guess — it runs nmap and writes a report."</i></p>

<div align="center">

<a href="https://trendshift.io/repositories/15987?utm_source=repository-badge&amp;utm_medium=badge&amp;utm_campaign=badge-repository-15987" target="_blank" rel="noopener noreferrer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trendshift.io/api/badge/repositories/15987?theme=dark"/>
    <img src="https://trendshift.io/api/badge/repositories/15987" alt="BitterSecurity/Decepticon | Trendshift repository" width="250" height="55"/>
  </picture>
</a>
<a href="https://trendshift.io/repositories/15987?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-15987" target="_blank" rel="noopener noreferrer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trendshift.io/api/badge/trendshift/repositories/15987/daily?language=Python&amp;theme=dark"/>
    <img src="https://trendshift.io/api/badge/trendshift/repositories/15987/daily?language=Python" alt="BitterSecurity/Decepticon | Trendshift daily" width="250" height="55"/>
  </picture>
</a>
<a href="https://trendshift.io/repositories/15987?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-15987" target="_blank" rel="noopener noreferrer">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://trendshift.io/api/badge/trendshift/repositories/15987/weekly?language=Python&amp;theme=dark"/>
    <img src="https://trendshift.io/api/badge/trendshift/repositories/15987/weekly?language=Python" alt="BitterSecurity%2FDecepticon | Trendshift" width="250" height="55"/>
  </picture>
</a>

<br/>

<a href="https://github.com/BitterSecurity/Decepticon/blob/main/LICENSE">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/license/BitterSecurity/Decepticon?style=for-the-badge&amp;color=blue&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/github/license/BitterSecurity/Decepticon?style=for-the-badge&amp;color=blue" alt="License: Apache 2.0"/>
  </picture>
</a>
<a href="https://github.com/BitterSecurity/Decepticon/stargazers">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/stars/BitterSecurity/Decepticon?style=for-the-badge&amp;color=yellow&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/github/stars/BitterSecurity/Decepticon?style=for-the-badge&amp;color=yellow" alt="Stargazers"/>
  </picture>
</a>
<a href="https://github.com/BitterSecurity/Decepticon/graphs/contributors">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/contributors/BitterSecurity/Decepticon?style=for-the-badge&amp;color=orange&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/github/contributors/BitterSecurity/Decepticon?style=for-the-badge&amp;color=orange" alt="Contributors"/>
  </picture>
</a>

<br/>

<a href="https://discord.gg/TZUYsZgrRG">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Discord-Join%20Us-7289DA?logo=discord&amp;logoColor=white&amp;style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Discord-Join%20Us-7289DA?logo=discord&amp;logoColor=white&amp;style=for-the-badge" alt="Join us on Discord"/>
  </picture>
</a>
<a href="https://decepticon.red">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/Website-decepticon.red-brightgreen?logo=vercel&amp;logoColor=white&amp;style=for-the-badge&amp;labelColor=30363d"/>
    <img src="https://img.shields.io/badge/Website-decepticon.red-brightgreen?logo=vercel&amp;logoColor=white&amp;style=for-the-badge" alt="Website"/>
  </picture>
</a>
<a href="https://docs.decepticon.red">
  <picture>
    <source media="(prefers-color-schem
