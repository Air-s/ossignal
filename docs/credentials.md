# 凭据清单（oss-radar）

> 用途：本地 dry-run、换机器、或把项目交给其他 AI 工具/协作者时，对照本表配置。
> 本文件只记录**变量名、用途、存放位置**，不含任何真实密钥值。请勿把真实值写进来。

## 一览

| # | 凭据 | 变量名 | 存放位置 | 本地必需 | CI 必需 |
|---|---|---|---|---|---|
| 1 | GitHub API Token（读仓库数据） | `GITHUB_TOKEN` | 本地 `.env` / CI Secrets | ✅ 强烈建议 | ✅ 自动注入 |
| 2 | LLM 主 provider（智谱 GLM） | `OPENAI_API_KEY`<br>`OPENAI_BASE_URL`<br>`OPENAI_MODEL` | 本地 `.env` / CI Secrets | 建议 | 建议 |
| 3 | LLM 备用 provider | `BACKUP_API_KEY`<br>`BACKUP_BASE_URL`<br>`BACKUP_MODEL` | 本地 `.env` / CI Secrets | 可选 | 可选 |
| 4 | Gemini | `GEMINI_API_KEY` | 本地 `.env` / CI Secrets | 可选 | 可选 |
| 5 | 通知 webhook | `WEBHOOK_URL`<br>`WEBHOOK_SECRET` | 本地 `.env` / CI Secrets | 可选 | 可选 |
| 6 | git pull / push（推报告） | — | Windows 凭据管理器 | ✅ | 由 Actions 处理 |
| 7 | 触发 GitHub Actions | 同 #6 的 PAT | Windows 凭据管理器 | ✅ 手动触发时 | — |

## 1. GITHUB_TOKEN —— 采集用

**作用**：`src/collector.py` 的 `GitHubClient` 用它认证 GitHub REST API。不填也能跑，但未认证限流 **60 次/小时**，本项目一次全量要发几十上百个请求（trending + 组织 + 32 个精选仓库），几乎必然 403。填了是 **5000 次/小时**。

**类型**：Personal Access Token (classic)。只读场景勾 `public_repo` 即可（本项目只读公开仓库）。

**本地怎么填**：

```bash
# 方式 A：写 .env（推荐，一次配好长期有效）
cp .env.example .env
# 编辑 .env，填 GITHUB_TOKEN=ghp_xxx

# 方式 B：临时环境变量（仅当前终端会话）
export GITHUB_TOKEN=ghp_xxx        # Git Bash
$env:GITHUB_TOKEN="ghp_xxx"        # PowerShell
```

**已有的 PAT 在哪**：本地 `git pull/push` 用的那个 40 位 token 就存在 **Windows 凭据管理器** 里（条目 `git:https://github.com`，用户名 `Air-s`），可直接复用：

```bash
# 从凭据管理器取出（Git Bash）
printf "protocol=https\nhost=github.com\n\n" | git credential fill
# 输出里 password= 后面那串就是 PAT
```

> 注意：这个 token 之前验证过可以登录 GitHub API 并触发 workflow_dispatch，说明它带 `repo` + `workflow` 权限，做采集绰绰有余。

## 2-4. LLM 凭据 —— 分析用

**作用**：`src/analyzer.py` 的 `create_analyzer` 按 `settings.yaml` 的 `llm.provider` 选择：

- `auto`（默认）：主 = `OPENAI_*`，备 = `BACKUP_*`
- `gemini`：用 `GEMINI_API_KEY`
- `none`：不调 LLM，降级成原始信息罗列

**必填组合（智谱 GLM-4-Flash，长期免费）**：

```dotenv
OPENAI_API_KEY=<智谱 API Key>
OPENAI_BASE_URL=https://open.bigmodel.cn/api/paas/v4
OPENAI_MODEL=glm-4-flash
```

**关键点**：`OPENAI_BASE_URL` 是**必填**的。缺少它时 `analyzer.py` 判定为未配置主 provider，直接降级 —— 这是最容易漏的一项。

**GitHub Models 已退役**（2026-07-30 全面下线），不要再配 `github-models` provider。

## 5. webhook —— 通知

`WEBHOOK_URL` 填飞书自定义机器人地址或 Server酱 SendKey；`WEBHOOK_SECRET` 是飞书的签名校验密钥（可选）。
**注意**：只填 URL 不会生效，必须同时把 `config/settings.yaml` 的 `notifier.enabled` 改成 `true`。

## 6. git pull / push 凭据

不在项目文件里，在 **Windows 凭据管理器 → Windows 凭据**，条目名 `git:https://github.com`。
git 的 `credential.helper=manager-core` 会自动读写它，`git pull` / `git push` 无需再输密码。

查看/修改：控制面板 → 用户账户 → 凭据管理器 → Windows 凭据。

## 7. 触发 GitHub Actions 的凭据

没有单独的凭据 —— 复用 #6 的 PAT 调 REST API：

```bash
TOKEN=$(printf "protocol=https\nhost=github.com\n\n" | git credential fill | grep "^password=" | sed 's/^password=//')
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/repos/Air-s/ossignal/actions/workflows/daily.yml/dispatches \
  -d '{"ref":"main"}'
```

## CI 侧：GitHub Actions Secrets

仓库 Settings → Secrets and variables → Actions，需配置：

`OPENAI_API_KEY` `OPENAI_BASE_URL` `OPENAI_MODEL`
`GEMINI_API_KEY`
`BACKUP_API_KEY` `BACKUP_BASE_URL` `BACKUP_MODEL`
`WEBHOOK_URL` `WEBHOOK_SECRET`

`GITHUB_TOKEN` 不用配，Actions 每次运行自动注入（`secrets.GITHUB_TOKEN`）；`GITHUB_REPOSITORY` 也是自动注入。

> GitHub 的 Secret 是**只写不读**的加密存储：在网页上只能覆盖、不能查看原值。换机器/换工具时只能重新去各家平台（智谱、飞书等）取 key，或从你自己的密码管理器里找。

## 本地开发流程

```bash
cp .env.example .env          # 填好凭据
.venv/Scripts/python.exe -m src.main --dry-run          # 全量干跑，打印不落盘
.venv/Scripts/python.exe -m src.main --dry-run --signal fast   # 只跑快信号
```

`src/main.py` 启动时会自动加载项目根的 `.env`（`src/env_file.py`），**不覆盖**已存在的环境变量 ——
所以 CI 里 secrets 注入的值优先，本地 `.env` 只在变量缺失时补位。

## 安全约定

- `.env` 已在 `.gitignore` 中，**不要**提交。
- 不要把真实 key 写进 `.env.example`、`docs/`、issue、聊天记录。
- 怀疑泄露时立即到对应平台吊销重建（GitHub Settings → Developer settings → Tokens）。