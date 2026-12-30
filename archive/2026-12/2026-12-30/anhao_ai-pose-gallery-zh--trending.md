# anhao/ai-pose-gallery-zh

来源: https://github.com/anhao/ai-pose-gallery-zh

---

Open-source AI Character Reference Workbench & ComfyUI Plugin — 4-in-1 gallery with 1,000 Original Character Sheets (3-view + outfit breakdown), Pose (Depth), Costume & Portrait + GPT Image, Gemini, Qwen, Doubao, PixAI & ComfyUI Studio (中文 / EN / ไทย)

## README 摘录

# AI 角色参考与合成工作台 · 中文版（4合1）

**中文** | [한국어](README.ko.md)

> **原创角色卡（1,000 张：13 大分类，正/侧/背三视图 + 隐形人台服装拆解） + 姿势库（1,439 张素体白模 + 1,439 张深度图 Depth） + 服装库（3,224 套：ギア写实 1,407 + Shisei 中国历代 57 套/227 视角 + ギア动漫 1,320 + CharaDB 二次元 440） + 人像库（1,499 位） = 7,162 条参考数据 / 14,022 张本地高清图，另有 1,760 张来源站点参考图**，支持 **中文 / English / ไทย / 한국어** 四语界面，内置 **零安装 Remote MCP 服务（`/mcp`）**、**角色卡创作台（`/character-studio`）**、**双模式 AI 角色合成工作台** 与 **原生 ComfyUI 自定义节点插件（`custom_nodes`）**。

![画廊总览预览](docs/preview.jpg)

![原创角色卡库预览（1,000 张）](docs/characters.jpg)

![AI 角色合成台预览（角色卡模式）](docs/studio.jpg)

<details><summary>手机端预览</summary>

![手机端预览](docs/mobile.jpg)

</details>

**在线演示：** <https://ai-pose-gallery.anhao.app/>
**Remote MCP 端点（零安装直连）：** `https://ai-pose-gallery.anhao.app/mcp`（详见下方 [Remote MCP 接入指南](#remote-mcp-接入零安装连接图库数据) 或网页端 `/mcp-guide`）
**原始站点：**
- 姿势库（白模）：<https://ai-pose-gallery.pages.dev/>
- 姿势深度图库（Depth）：<https://ai-pose-depth-gallery.pages.dev/>
- 服装库：<https://ai-costume-gallery.pages.dev/>
- 人像库：<https://ai-portrait-gallery.pages.dev/>

**原有图库作者：** ギア（@giaaibusi）；二次元服装作者：たき AI（[@taki_auto](https://x.com/taki_auto) · [CharaDB](https://charadb-2fi.pages.dev/)）。
**中文版维护：** Anhao · [X @anhao_ai](https://x.com/anhao_ai)
**GitHub：** <https://github.com/anhao/ai-pose-gallery-zh>

> ⚠️ **免责声明（必读）**：
> 1. **学习与创作限定**：本项目及配套插件/工作流**仅供个人学习、人体动态研究、合法艺术创作与技术交流使用**，严禁用于任何违反法律法规、生成违法违规/淫秽色情内容或侵害他人合法权益（如未经授权的真人肖像换脸）的用途。
> 2. **NSFW 敏感内容提示**：图库包含部分 18+ 成人向人体素体姿势与内衣/性感穿搭参考，系统默认开启「安全模式 (SFW)」隐藏，**未成年人严禁解锁或访问**。
> 3. **来源与版权声明**：原有姿势、现实服装、人像参考图源自原作者 **ギア（@giaaibusi）** 公开站点；440 套二次元服装源自 **たき AI（@taki_auto）** 的 [CharaDB](https://charadb-2fi.pages.dev/)（详见其 [LICENSE](https://github.com/taki-ttt/charadb/blob/main/LICENSE)），版权归各自原作者所有；本仓库仅为中文翻译整理与工程学习存档，禁止将图库图片打包倒卖。使用者因违规使用产生的一切法律责任由使用者本人独立承担。

---

## 这是什么

原站是ギア（@giaaibusi）发布的三大 AI 绘画参考图库（姿势、服装、人像），元数据全部为日文，且分散在三个独立站点。本仓库（v2.0）完成了**三站合一、全量中文化、AI 角色合成工作台与 ComfyUI 原生插件升级**：

1. **四大参考图库全量本地高清图（14,022 张）** —— 除完整镜像姿势库（素体白模 2,878 张 + 深度图 Depth 2,878 张）、服装库（写实 2,814 张 + Shisei 历代 454 张）、人像库（2,998 张）外，新增 **1,000 张纯原创角色设定卡**（2,000 张 `1536×1024` 高清原图 + 缩略图 WebP），支持纯离线浏览与静态托管。
2. **全量中英泰韩四语元数据** —— 角色卡设定、动作体系、姿势分类、服装款式、穿搭标签、人像分区、发长与 51 种细分发型均提供完整中文与英文/泰文/韩文显示层，同时自动组装的生图提示词始终保持纯净中文。
3. **双模式 AI 角色合成工作台（Web Studio）** —— 基于 **React 19 + Tailwind CSS 4 + TypeScript 7 + shadcn/ui + TanStack Router** 构建的响应式多页面应用（兼容 PC / 平板 / 手机）：
   - 支持 **`自由组合（人像 + 服装 + 姿势）`** 与 **`角色卡模式（角色设定卡 + 姿势，支持可选叠加换装）`** 双模式一键切换，自带角色卡专属一致性提示词；
   - 支持吸底悬浮生成栏、桌面端结果区吸顶跟随，以及拖拽、剪贴板粘贴（`Cmd+V` / `Ctrl+V`）或 URL 添加多张自定义附加参考图；
   - 内置 **5 大 AI 图像协议直连**（Google Gemini、OpenAI GPT Image、阿里云百炼 Qwen、字节火山方舟 Doubao、**本地 ComfyUI**），生成记录通过 **IndexedDB** 本地持久化保存。
4. **原生 ComfyUI 自定义节点插件（`custom_nodes`）** —— 本仓库同时是一个即插即用的 ComfyUI 插件！直接 `git clone` 到 `ComfyUI/custom_nodes/` 即可在 ComfyUI 画布内使用 **姿势 / 服装 / 人像 / 三合一角色配方** 4 个自定义节点（姿势与配方节点内置 `use_depth` 深度图切换，可直接接入 ControlNet Depth）与内置的 **6,162 条中文可视化弹窗选图器**。
5. **零安装 Remote MCP 服务（`/mcp`）** —— 基于 Cloudflare Workers 暴露标准 **Streamable HTTP MCP** 接口，外部 AI Agent（Codex / Claude Code / Antigravity / WorkBuddy / Cursor 等）无需克隆 6.8 GB 图库、无需 API Key，填一行 URL 即可双语检索全站 7,162+ 参考资产、查看 WebP 缩略图并一键组装生图 Prompt。

---

## 核心功能

### 1. 四大参考图库（角色卡 / 姿势 / 服装 / 人像）
- **原创角色卡库（`/characters`）** `NEW`：**1,000 张** `3:2` 高清原创角色设定卡（`1536×1024` WebP，写实摄影 919 张 / 二次元 2.5D 立绘 81 张），统一采用「左侧正/侧/背完整三视图 + 右侧纯隐形人台服装拆解、材质特写与 5 色色卡」版式；覆盖 **13 个 4 字分类**（纯欲辣妹 / 泳装度假 / 甜美少女 / 礼服派对 / 国风雅韵 / 都市职场 / 街头潮酷 / 甜美哥特 / 幻想立绘 / 法式复古 / 日韩日常 / 学院制服 / 运动休闲），支持**画风/性别筛选、随机乱序、手气不错、中英泰韩四语检索**与一键加入角色配方。
- **姿势参考库（`/poses`）**：4 大体系（全身单人・标准系 / 全身单人・性感系 / 上半身单人 / 双人缠绵）、26 个动作分类、288 组姿势、5 种视角（正面 / 斜前 / 侧面 / 背面 / 俯视），支持**按姿势分组 / 逐张浏览**双模式、卡片内多角度切换，以及 **`[ 素体白模 | 深度图 (Depth) ]` 一键切换预览与下载**。
- **服装参考库（`/costumes`）**：8 大穿搭分类（春季 / 夏季 / 秋季 / 冬季 / 内衣・睡衣 / 性感穿搭 / 泳装・度假 / 派对・礼服）、86 个中文细节标签与英文 Prompt 关键词。
- **人像参考库（`/portraits`）**：2 大分区（正脸参考 893 / 造型氛围 606）、4 种发长（短发 / 中发 / 中长发 / 长发）、51 种细分发型，支持**精选题集**与**热门榜单**一键筛选。
- **统一交互体验**：中英泰韩四语关键词实时检索、灯箱高清原图缩放预览与下载、一键「加入角色配方」。

### 2. AI 角色合成台（`/studio`）
- **双模式参考图组合**：支持 **`自由组合（人像 + 服装 + 姿势）`** 与 **`角色卡模式（角色卡 + 姿势）`** 无缝切换（两种模式所选素材独立保留），角色卡模式下支持 3:2 宽幅主槽展示、随机换卡、上传自定义角色卡与可选叠加换装，并自动生成角色卡专属防网格/防拆解提示词；姿势槽位内置 `[ 白模 | 深度 ]` 实时切换；同时支持任意张自定义附加参考图（点击上传、拖拽文件、剪贴板粘贴、填写图片 URL）。
- **吸底悬浮生成栏 & 吸顶结果预览**：操作栏吸底悬浮，桌面端右侧「生成结果」面板吸顶跟随，调整参数或提示词后可随时一键生成并实时预览。
- **参考拼图预览与导出**：弹窗查看三合一高清参考拼图（`1800×1200` Canvas 实时合成），支持一键下载拼图 PNG。
- **12 种画风预设 & 纯中文结构化提示词**：内置「无预设（跟随参考图）」、写实人像写真、日韩杂志画报、复古胶片写真、2.5D 游戏原画立绘、日系二次元插画、新海诚感动画电影、日式黑白漫画网点、3D 次世代角色渲染、3D 潮玩手办质感、赛博朋克霓虹、角色设定集立绘（纯白底）共 12 种画风，根据已选素材自动组装提示词。
- **5 大 AI 图像协议与高级参数**：
  - **Google Gemini**：`gemini-3.1-flash-image-preview`、`gemini-3-pro-image-preview`、`gemini-2.5-flash-image`（支持宽高比 `aspectRatio`、分辨率 `1K/2K/4K`）
  - **OpenAI GPT Image**：`gpt-image-2.5`、`gpt-image-2`、`gpt-image-1.5`、`gpt-image-1`（支持 `/v1/images/edits` JSON URL 直传 / Multipart 上传、尺寸、质量、背景透明度）。在高级参数中，Images Edits 和 Responses 可按画幅选择 1K / 2K / 4K 预设，实际可用尺寸取决于模型和服务商。GPT Image 1 系列使用标准尺寸。
  - **阿里云百炼 Qwen**：`qwen-image-3.0-pro`、`qwen-image-2.1-pro`、`qwen-image-2.0-pro`、
