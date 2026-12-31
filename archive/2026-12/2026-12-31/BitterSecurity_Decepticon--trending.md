# BitterSecurity/Decepticon

来源: https://github.com/BitterSecurity/Decepticon

---

Autonomous Hacking Agent for Red Team

## README 摘录

<!-- One drawing in adjoining slices, made by art/decepticon.js in BitterSecurity/.github. The README stats workflow draws the live numbers. Keep the tags touching: whitespace between slices shows up as gaps. -->
<p align="center"
><a href="https://decepticon.red"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-hero-compact.webp"><img align="top" src="assets/readme/decepticon-hero.webp" width="100%" alt="Decepticon by Bitter Security — autonomous red team agent. Runs realistic attack chains inside the scope you approve."></picture></a
><a href="https://decepticon.red"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-nav-website-compact.webp"><img align="top" src="assets/readme/decepticon-nav-website.webp" width="20%" alt="Website"></picture></a
><a href="https://docs.decepticon.red"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-nav-docs-compact.webp"><img align="top" src="assets/readme/decepticon-nav-docs.webp" width="20%" alt="Docs"></picture></a
><a href="https://discord.gg/TZUYsZgrRG"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-nav-discord-compact.webp"><img align="top" src="assets/readme/decepticon-nav-discord.webp" width="20%" alt="Discord"></picture></a
><a href="README_KO.md"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-nav-language-a-compact.webp"><img align="top" src="assets/readme/decepticon-nav-language-a.webp" width="20%" alt="한국어"></picture></a
><a href="README_TR.md"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-nav-language-b-compact.webp"><img align="top" src="assets/readme/decepticon-nav-language-b.webp" width="20%" alt="Türkçe"></picture></a
><a href="https://github.com/BitterSecurity/Decepticon/"><picture><source media="(max-width: 760px)" srcset="https://raw.githubusercontent.com/BitterSecurity/Decepticon/readme-stats/stars-compact.svg"><img align="top" src="https://raw.githubusercontent.com/BitterSecurity/Decepticon/readme-stats/stars.svg" width="33.333%" alt="GitHub stars, live count"></picture></a
><a href="benchmark/results/README.md"><picture><source media="(max-width: 760px)" srcset="https://raw.githubusercontent.com/BitterSecurity/Decepticon/readme-stats/score-compact.svg"><img align="top" src="https://raw.githubusercontent.com/BitterSecurity/Decepticon/readme-stats/score.svg" width="33.333%" alt="XBOW challenges solved, from the published results"></picture></a
><a href="benchmark/results/README.md#confirmed-exploit-coverage-by-web-attack-class"><picture><source media="(max-width: 760px)" srcset="https://raw.githubusercontent.com/BitterSecurity/Decepticon/readme-stats/classes-compact.svg"><img align="top" src="https://raw.githubusercontent.com/BitterSecurity/Decepticon/readme-stats/classes.svg" width="33.333%" alt="Web attack classes covered, from the published results"></picture></a
><a href="https://github.com/user-attachments/assets/b3fd40d8-e859-4a39-97f4-bd825694ad96"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-about-compact.webp"><img align="top" src="assets/readme/decepticon-about.webp" width="100%" alt="“Another AI hacker? Let us guess — it runs nmap and writes a report.” That's not what this is. Decepticon works the way a real adversary would, not the way a scanner does. Watch the CLI demo."></picture></a
><a href="#install"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-install-compact.webp"><img align="top" src="assets/readme/decepticon-install.webp" width="100%" alt="Install. Needs Docker with Compose v2. macOS, Linux, WSL2: curl -fsSL https://decepticon.red/install | bash. Windows PowerShell: irm https://decepticon.red/install.ps1 | iex. Copyable below."></picture></a
><a href="benchmark/results/README.md"><picture><source media="(max-width: 760px)" srcset="https://raw.githubusercontent.com/BitterSecurity/Decepticon/readme-stats/benchmark-compact.svg"><img align="top" src="https://raw.githubusercontent.com/BitterSecurity/Decepticon/readme-stats/benchmark.svg" width="100%" alt="XBOW validation benchmarks by difficulty, black-box with vulnerability tags given as hints. One bar per challenge, red where it was not solved."></picture></a
><a href="benchmark/results/README.md"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-results-compact.webp"><img align="top" src="assets/readme/decepticon-results.webp" width="50%" alt="Every result and trace"></picture></a
><a href="docs/benchmark-comparison.md"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-comparison-compact.webp"><img align="top" src="assets/readme/decepticon-comparison.webp" width="50%" alt="Compared with other agents"></picture></a
><a href="docs/engagement-workflow.md"><picture><source media="(max-width: 760px)" srcset="assets/readme/decepticon-why-compact.webp"><img align="top" src="assets/readme/decepticon-why.w
