# 设计：数据源配置化（interval 声明）+ fast 频率 2h

## 背景

- 用户希望借鉴 newsnow 的「数据源配置化」：每个信号源声明更新频率（interval），调度按频率分组。
- fast 快报从每 6 小时提到每 2 小时（折中方案，平衡时效与 GitHub Actions 免费额度）。

## 决策记录

| 项 | 决策 |
|---|---|
| fast 频率 | 每 2 小时（cron `23 */2 * * *`） |
| 快报文件 | 保持 `-fast-HHMM` 堆积，不合并、不清理 |
| 配置化深度 | 给快/慢信号加 `interval_hours` 字段，频率语义收口到 yaml |
| fast 测试 | 保留 Run tests 步 |

## 架构边界（关键认知）

newsnow 的「每个源自适应间隔」依赖**常驻进程**（Cloudflare Worker / Docker 常驻），
内部有定时器循环。而 ossignal 用 **GitHub Actions cron**，是「到点触发、跑完退出」的
无状态模型，**无法在运行时读 yaml 动态改 cron 频率**。

因此本项目的「配置化」上限是：
1. 频率语义收口到 `settings.yaml` 的 `signals.*.interval_hours`
2. workflow cron 注释明确标注「由 settings.yaml 决定」，两处保持一致

真正的自适应调度若需要，需迁移到常驻服务（超出本轮范围，YAGNI）。

## 改动清单

### 1. config_loader.py
- `Settings` 新增 `fast_interval_hours: int`、`slow_interval_hours: int`（默认 6 / 24）
- `load_settings` 解析 `signals.fast.interval_hours` / `signals.slow.interval_hours`

### 2. config/settings.yaml
- 新增 `signals` 块

### 3. .github/workflows/fast.yml
- cron `37 */6 * * *` → `23 */2 * * *`
- 注释更新：频率语义指向 settings.yaml

### 4. .github/workflows/daily.yml
- 注释更新：慢信号 daily 语义指向 settings.yaml signals.slow

## 不改动的部分（YAGNI）

- 不做「每个具体仓库/组织一个 interval」——当前快/慢两档足够
- 不做运行时动态读 yaml 改 cron——GitHub Actions 架构不支持
- 不改快报文件命名/清理逻辑——用户确认保持 -fast-HHMM 堆积
