# GuangYiDing/OPPO-Pad-Mini-macOS-Release

来源: https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release

---

Native macOS 27.3 on OPPO Pad Mini (OPD2515, 8.8-inch 2.5K 144Hz OLED) with iPadOS-grade touch UX, boot images & dual-boot guides

## README 摘录

# OPPO Pad Mini (OPD2515) · 原生 macOS 27.3 掌上生产力

<div align="center">

**简体中文** | [English](README_EN.md)

### **「Apple 十年不肯造的终极形态，我们亲手把它变成了现实。」**

**把 iPadOS 灵魂级触控交互，原汁原味注入满血桌面级原生 macOS 27.3**  
**塞进一台 8.8 英寸 · 2.5K (1680×2520) · 144Hz OLED · 5.39mm 超薄旗舰小平板！**

<table>
  <tr>
    <td align="center" width="57%">
      <img src="assets/screenshots/hero-handheld-landscape.png" alt="横屏手握生产力形态（2.99mm 极窄边框 · 骁龙 8 Gen 5 · macOS 27.3 实机画面）" width="100%" /><br/>
      <b>横屏生产力形态（90° · 2520×1680 · 144Hz OLED）</b><br/>
      <sub>屏幕内为实机无损 PNG 直出 · <a href="assets/screenshots/01-hero-about-this-mac.png">查看原图</a></sub>
    </td>
    <td align="center" width="43%">
      <img src="assets/screenshots/hero-handheld-portrait.png" alt="竖屏单手掌持形态（Safari + Liquid Glass 虚拟键盘实机画面）" width="100%" /><br/>
      <b>竖屏掌持形态（0° · 1680×2520 · 裸机无外设）</b><br/>
      <sub>屏幕内为实机无损 PNG 直出 · <a href="assets/screenshots/08b-portrait-productivity-keyboard.png">查看原图</a></sub>
    </td>
  </tr>
</table>

<p>
  <img src="assets/screenshots/auto-rotate-demo.gif" alt="类 iPadOS 四向自动旋屏与竖屏虚拟键盘实机动态演示" width="680" /><br/>
  <sub><b>ADSP 6 轴 IMU 四向自动旋屏动态演示</b>（实机帧缓冲直出：横屏 90° ↔ 竖屏 0° 零拷贝硬件直出 + 竖屏 Liquid Glass 虚拟键盘无缝适配）</sub>
</p>

> **不是远程桌面、VNC 或模拟器。**  
> 这是直接裸金属运行在高通 **骁龙 8 Gen 5（SM8845P / 8 核 Oryon）+ Adreno 829 Metal GPU + 306 GiB UFS 4.0** 上的**原生 ARM64e macOS 27.3（Golden Gate `26C5035r`）**——支持 **60/90/120/144Hz OLED 真高刷与原生亮度滑块**、**原生 AirDrop**、**AV1 10-bit 硬解**、**SuperVOOC 67W + 第三方 USB-PD PPS 快充**、**OPPO Pencil 3 主动笔**、**类 iPadOS 触控/软键盘/自动旋屏/锁屏套件**，以及**脱线无损 Android ↔ macOS 双系统**。

[更新日志 (v0.4.0)](CHANGELOG.md) · [AI 一句话引导](#ai-agent-一句话自动引导启动) · [降级解锁与 Root](docs/UNLOCK_AND_ROOT_GUIDE.md) · [从零装机 (0→1)](docs/FIRST_TIME_INSTALL.md) · [安全升级 (→v0.4.0)](docs/UPGRADE_GUIDE.md) · [日常启动](docs/BOOT_GUIDE.md) · [无损双系统](docs/DUALBOOT_GUIDE.md) · [从源码构建](docs/BUILD_FROM_SOURCE.md) · [风险说明](#风险说明与免责声明) · [校验清单](releases/SHA256SUMS.txt)

</div>

---

> **最新版本 [`v0.4.0`](https://github.com/GuangYiDing/OPPO-Pad-Mini-macOS-Release/releases/tag/v0.4.0)**：前后双摄像头 + 后置手电筒（原生 `CMIOExtension`）、原生双槽 OTA 系统更新引擎与 Liquid Glass 更新界面、117 px 物理圆角 / 自适应菜单栏 / 鼠标四角防越界（PR #18）、「照片」闪退与 iCloud 同步修复（PR #19 + `AdrenoMetal#2`），以及 QuickTime High 画质闪烁与 2.4 GHz Wi-Fi 稳定性根治。  
> 完整版本历史请见 **[CHANGELOG.md](CHANGELOG.md)**，从任意旧版本 100% 无损升级请见 **[docs/UPGRADE_GUIDE.md](docs/UPGRADE_GUIDE.md)**。

---

## AI Agent 一句话自动引导启动

本仓库内置面向 AI 助手的安全规范 **[AGENTS.md](AGENTS.md)**（只读体检先行、严禁盲刷关键分区与 `EF00` 误设、自动核验 SHA-256 与机型）。用 **Claude Code / Codex / Cursor / Antigravity / T3 Code** 打开本仓库，直接发送以下任意一句话即可自动执行：

- **① 全新从零装机（0→1，构建 16.4 GiB 根盘 + 提取本机固件 + 首次 `--init-data`）**：
  > 请严格阅读并遵守本仓库的 `AGENTS.md` 与 `docs/FIRST_TIME_INSTALL.md`，先运行 `scripts/check_prereqs.sh` 只读体检我这台 OPPO Pad Mini (`OPD2515`) 还缺少哪些前置条件，用 `scripts/build_shngroot.py` 和 `scripts/extract_vendor_fw.sh` 带我一步步补齐（涉及写盘的步骤必须先备份并征得我明确确认），就绪后完成首次 `--init-data` 引导并部署外置固件与随行套件。

- **② 日常零写盘纯内存启动**：
  > 请严格阅读并遵守本仓库的 `AGENTS.md`，先运行 `scripts/check_prereqs.sh` 只读检查环境与 GBL (`canoe`) 状态，全部就绪后用 `scripts/boot_macos.sh` 纯内存零写盘启动原生 macOS 27.3。

- **③ 部署脱离电脑线无损双系统**：
  > 请严格阅读并遵守本仓库的 `AGENTS.md` 与 `docs/DUALBOOT_GUIDE.md`，先做只读体检和 GPT/`efisp` 完整备份，展示变更清单与 1 分钟回滚方案并经我明确确认后，再部署 `0700` FAT32 双系统引导。

- **④ 从 `v0.1.0`–`v0.3.2` 无损升级至 `v0.4.0`（保留全部个人数据，512 GB / 256 GB 通用）**：
  > 请严格阅读并遵守本仓库的 `AGENTS.md` 与 `docs/UPGRADE_GUIDE.md`，绝不要使用 `--init-data`。先校验解压 `v0.4.0` 镜像并完成纯内存试跑；若已部署 `p17 unixnu_esp`，先备份并用 `scripts/prepare_esp_upgrade.py --existing-toml ... --set-ui-scale 4 --enable-boot-guard` 将全部 5 个内核组件（含新版 `.gpuaddon` 与 `.trustcache`）写入 `next` 槽位（推荐同步更新新版 `UniXNU.efi` 以启用 FDT-less Boot Guard 自动回退；从 `v0.2.5` 及更早版本升级时**务必同步更新 `EFI/UniXNU/Drivers/DarwinBoot.efi` 与 `unixnu.toml` 启动参数**，保持 `stable` 不动），经我确认后再写入升格；最后更新随行套件（推荐更新 `OPDTouchControl.app` 启用系统更新/手电筒，按需安装 `OPDCamera-kit.tar.zst` 启用前后双摄）。

- **⑤ 一键采集脱敏诊断包排查问题（100% 只读）**：
  > 请严格遵守 `AGENTS.md`（仅只读，绝不写盘）。运行 `python3 scripts/collect_logs.py` 自动探测平板状态并生成脱敏诊断包 `opd2515-diag-*.zip`（或阅读我提供的桌面导出包中的 `SUMMARY.md`、`hardware.json`、`sysctls.txt` 与 `klog-current.log`），给出最可能的根因和最小安全排查步骤。

---

## 核心亮点

1. **纯触控 + 主动笔的掌上 macOS 生态（无需外接键鼠）**：原生 5 点直触 + 解锁原生「系统设置 → 触控板」11 项多指手势（四指双击毫秒切换）；Liquid Glass 虚拟键盘（6KRO / 悬浮迷你 / 竖屏全宽 / 终端快捷键栏 / 长按变 2D 光标板）+ Rime 中文输入法 + **OPPO Pencil 3 主动笔与磁吸无线充** + 大按钮 PIN / 3×3 手势锁屏 + 四向 IMU 零拷自动旋屏。
2. **2.5K 144Hz OLED 视网膜屏 + 真息屏休眠**：`60/90/120/144 Hz` 动态热切、原生控制中心 OLED 亮度滑块、Display P3 广色域持久化 + True Tone + HBM，以及 DSI PHY v7.2 5-lane ULPS 真息屏（息屏低至 `539 mW`）与零闪屏电源键秒醒。
3. **满血旗舰硬件 + 苹果生态**：骁龙 8 Gen 5（8 核 Oryon + ARMv8 硬件加密）、Adreno 829 Metal（120 Hz 深度降温稳帧）、Iris 4 全格式含 AV1 10-bit 600 fps 硬解、UFS 4.0（`73,648 IOPS` / `1,079 MB/s`，306 GiB 持久 Data 卷 + ROSV 原生支持 Xcode CLT）、WCN7750 Wi-Fi（WPA3 H2E / HE80 / 定位 / 自恢复）+ **原生 AirDrop** + 原生蓝牙 + **SuperVOOC 67W & 第三方 USB-PD PPS 双快充**。
4. **零写盘尝鲜 + 脱线无损双系统**：支持 `fastboot boot` 零写盘纯内存体验，也支持 LUN0 独立 `512 MiB` 双槽位 ESP——出门不带线，开机按住「音量上键」即可在 macOS 27.3 与原厂 Android 间自由切换。

---

## 全量适配硬件与功能 · 100% 实机直出截图画廊

> 以下 **20+ 张实机截图全部采集自实机运行的 OPPO Pad Mini（BOE 2.5K 144Hz OLED 帧缓冲原生直出，无裁剪、零 P 图）**。
