# shellus/phonelink

来源: https://github.com/shellus/phonelink

---

用闲置安卓机在浏览器里接打电话、收发短信、切换 BeeSIM。Self-hosted Android calls and SMS over WebRTC.

## README 摘录

# PhoneLink

**把备用机上的手机卡，变成主力机里随时可用的第二部手机。**

国内号、海外号、多张 eSIM 插在家里一台备用 Android 手机上，主力机装一个 PhoneLink 客户端，在任何网络下都能用这些号码接打电话、收发短信。来电时锁屏全屏响铃，接起来就是正常通话；验证码短信到了点一下就复制；要用哪个 eSIM 号，远程切过去即可。

服务端、托管端、客户端全部自建，不依赖第三方转发服务、FCM 推送或 `ntfy`。

<p align="center">
  <img src="./docs/architecture.svg" width="100%" alt="PhoneLink 全链路自托管架构图" />
</p>

<p align="center">
  <img src="./docs/screenshots/demo-call.gif" width="240" alt="来电接听、免提与挂断" />
  &nbsp;
  <img src="./docs/screenshots/demo-sms.gif" width="240" alt="验证码短信到达、复制与回复" />
  &nbsp;
  <img src="./docs/screenshots/demo-esim-switch.gif" width="240" alt="远程切换 eSIM" />
</p>
<p align="center"><sub>来电接听 · 免提 · 挂断　｜　验证码到达即复制 · 会话内回复　｜　远程切换 eSIM（2 倍速）</sub></p>

## 能做什么

### 用备用机的号码打真电话

不是“来电提醒”，而是真正的双向通话：对方打进备用机的号码，主力机响铃、接听、说话，和用本机打电话一样；也可以在主力机上选好卡直接拨出。

- 语音走公网 WebRTC/Opus，经自建 coturn 中继，5G、Wi-Fi、外地都能用。
- 托管端在系统层采集和注入通话音轨（`AudioPolicyRoute` / `INCALL_MUSIC`），对方听到的就是普通手机通话。
- 按 `TelephonyRegistry` 精确通话状态控制麦克风，对方真正接通前不开麦；音频全程不落盘。
- 通话中可切换听筒/免提、静音；挂断后音频模式立即复位，不会压低后续铃声和短信提示音。

### 锁屏也能接到来电

客户端常驻一条前台通知维持 WSS 长连接（25 秒心跳、网络切换与链路变化主动防抖重连、Doze 休眠闹钟唤醒重连、15 分钟系统 `JobScheduler` 自愈看门狗、亮屏/解锁通知自愈），实测日常耗电只增加约 1%～3%。

- 锁屏时亮屏弹出**全屏来电界面并外放响铃**，解锁状态下顶部横幅弹出；
- 点击短信通知直达对应会话，点击来电通知直接接听；
- 内置 Android 全品牌保活引导（自动识别小米 HyperOS/MIUI、华为 HarmonyOS/EMUI、荣耀 MagicOS、OPPO/一加/realme ColorOS、vivo/iQOO OriginOS、三星 One UI、魅族 Flyme 与原生 Android，直达对应省电策略、自启动/后台管理、锁屏/悬浮窗与全屏通知设置，并核验电池无限制、小米 `MILLET_NO_RESTRICT_APP` 与系统后台限制状态），展示 Android 11+ 历史退出原因诊断，并提供“5 秒后触发锁屏来电”自测按钮。

### 一台备用机，管多张卡

- 实体卡与 eSIM 混用，每张卡都有自己的号码、信号格数 / dBm、蜂窝制式、IMS 与 Wi-Fi Calling 状态；托管机电量和充电状态一并上报。
- **远程切换 eSIM**：在主力机上点“切换”，托管机自动亮屏、通过 SIM 卡 STK 菜单启用目标配置、切完息屏，并核实目标 ICCID 已激活、网络已注册后才报告成功。
- 每条短信和通话都记录当时使用的本机号码；未激活的卡禁止发信和拨号，避免静默换成另一张卡发送或拨出、产生意外扣费。
- 支持多台托管机（多线路），数据、接口与实时事件按线路完全隔离。

### 像原生 App 一样顺手

- 底部四个 Tab：电话 / 短信 / 通话 / 设置；单层页头，无双顶栏。
- 短信按号码聚合成会话，验证码自动识别为胶囊，一点即复制。
- 会话、写短信、编辑号码等二级页都写入历史记录，系统返回键行为符合预期。
- 浅色 / 深色主题，与 Android 状态栏同步；设置页内检查更新、一键下载新版客户端。

## 界面预览

| 拨号 | 短信会话 | 对话详情 | 通话记录 | 设备与 SIM |
| :---: | :---: | :---: | :---: | :---: |
| <img src="./docs/screenshots/dialer.png" width="160" alt="拨号" /> | <img src="./docs/screenshots/sms-list.png" width="160" alt="短信会话" /> | <img src="./docs/screenshots/sms-thread.png" width="160" alt="对话详情" /> | <img src="./docs/screenshots/calls.png" width="160" alt="通话记录" /> | <img src="./docs/screenshots/settings.png" width="160" alt="设备与 SIM" /> |
| <img src="./docs/screenshots/dialer-dark.png" width="160" alt="拨号（深色）" /> | <img src="./docs/screenshots/sms-list-dark.png" width="160" alt="短信会话（深色）" /> | <img src="./docs/screenshots/sms-thread-dark.png" width="160" alt="对话详情（深色）" /> | <img src="./docs/screenshots/calls-dark.png" width="160" alt="通话记录（深色）" /> | <img src="./docs/screenshots/settings-dark.png" width="160" alt="设备与 SIM（深色）" /> |

> 截图与动图均为脱敏演示数据，由 `scripts/capture-readme-media.mjs` 生成。锁屏全屏来电为 Android 原生界面，未包含在浏览器录制中。

## 仓库结构

```text
server/            Node.js 服务端（ESM + node:sqlite + ws + @roamhq/wrtc）
src/               React 19 + Vite PWA 前端（单层页头 + 四 Tab 原生移动交互、全屏二级页、深浅色主题）
host/              Android 托管 APK Gradle 工程（app.phonelink.host，插卡备用机特权进程）
client/            Android 主力机保活壳 APK Gradle 工程（app.phonelink.client，WSS 保活 + 锁屏来电 + WebView 桥接）
bridge/telephony/  托管 APK 特权进程复用的 Android 精确信令与通话音频逻辑
scripts/           host/client APK 构建、有线激活、ABI 校验、无 SIM TURN 双向媒体验证与 README 演示素材录制脚本
deploy/            Docker Compose 部署模板与 systemd 服务单元模板（根目录 Dockerfile 构建服务端镜像）
tests/             Node 后端/鉴权/多卡测试与 Java AudioPolicyRoute 单元测试
```

## 快速安装与配置（推荐：预构建镜像与安装包）

无需安装 Node.js、JDK 或 Android SDK，直接使用 [GitHub Releases](https://github.com/shellus/phonelink/releases/latest) 的预构建安装包与 GHCR 多架构 Docker 镜像（`linux/amd64` + `linux/arm64`，已内置最新版客户端 APK）即可完成部署。

### 1. 启动服务端（Docker Compose）

```bash
mkdir -p /opt/phonelink/config /opt/phonelink/data && cd /opt/phonelink
curl -fsSL https://raw.githubusercontent.com/shellus/phonelink/main/deploy/docker-compose.yml -o docker-compose.yml
curl -fsSL https://raw.githubusercontent.com/shellus/phonelink/main/config.example.yaml -o config/config.yaml
# 编辑 config/config.yaml：填写真实 admin.password、auth.apiToken、telephony.iceServers 与 hosts[]，
# 并将 server.host 改为 0.0.0.0、stateDbPath 改为 /data/phonelink.db
chown -R 1000:1000 config data
docker compose pull && docker compose up -d
curl -fsS http://127.0.0.1:8080/health
```

- `config/` 需以目录挂载：将 `admin.password` 填为明文密码（UTF-8 不超过 72 字节）后启动，服务端会自动以 bcrypt cost 12 哈希原子写回原字段（保留注释与其他配置）；改密码同样改回明文后重启即可。
- 网页登录默认下发 7 天 `HttpOnly` / `SameSite=Lax` / HTTPS `Secure` 会话 Cookie；原生客户端自动换取 365 天设备会话 Token。
- TURN 中继（如 `coturn`）需要宿主机网络与 UDP 端口段，建议直接运行在宿主机，并将公网地址与凭据填入 `telephony.iceServers`。
- 不使用容器时，也可参考 `deploy/phonelink.service` 以 systemd 运行。

#### 配置 HTTPS 反向代理

服务需要可从手机访问的域名与受信任的 HTTPS 证书。以下 Nginx 片段适用于直接接收客户端连接的 HTTPS `server` 块（网页与两个 WebSocket 路径共用同一域名）：

```nginx
location / {
    proxy_pass http://127.0.0.1:8080;
    proxy_http_version 1.1;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_set_header X-Forward
