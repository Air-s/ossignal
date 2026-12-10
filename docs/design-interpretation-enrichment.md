# 技术解读富化与诚实化设计

日期：2026-12-10
状态：待评审

## 背景与问题

日报的「技术解读」（interpretation）与架构图（diagram）内容空泛。典型案例：对 trending 新仓库，LLM 输出「模型的具体实现细节未知，但预计将包括……」这类模板化空话。

根因（链路见 src/collector.py → src/analyzer.py）：

1. **LLM 输入材料极度贫瘠**。`_events_payload` 只传 repo / kind / title / detail / stars。而 detail 按事件类型信息量差异巨大：
   - `trending` / `new_repo`：仅 GitHub 仓库 description（≤500 字符，一句话简介）
   - `star_spike`：仅 `"Stars: X -> Y"`（十几个字符，最贫瘠，且是精选仓库）
   - `new_release` / `readme_update`：release notes / README 全文（≤3000 字符，尚可）
2. **prompt 鼓励推测**。`PROMPT` 第 83 行「信息不足时基于领域常识合理推断」，叠加 500~800 字硬要求，逼 LLM 注水。
3. **架构图无真实架构信息**，只能画「输入→模型→输出」万能模板。
4. **language/license 由 LLM 猜测**，常输出「未知」，而 GitHub API 本就有真实值。
5. **既有 bug：分析缓存指纹撞车**。`Event.fingerprint = repo|kind`，同一仓库第二次 star_spike / 第二个 release 指纹相同，命中旧缓存解读，新事件用旧分析。该 bug 会稀释本次富化效果，一并修复。

## 目标

- 技术解读基于真实材料：README 全文 + topics + 真实 language/license。
- 诚实优先：README 未披露的实现细节不推测，明示「README 未披露」；字数弹性，宁短勿水。
- 架构图必须基于 README 中真实出现的模块/数据流；信息不足返回空，禁止万能模板。
- language/license 改用 GitHub API 真实值，从 LLM 输出中移除。

## 非目标

- `max_items_per_run` 截断保护（settings 预留字段仍未生效，另行处理）。
- HTML 报告结构变更。
- new_release 的 release notes 与 README 交叉分析。

## 设计

### 1. 配置项

`config/settings.yaml` 的 `analysis` 段新增：

```yaml
analysis:
  readme_max_chars: 5000   # 富化 README 截断长度；TPM 吃紧/超时降到 3000
```

`Settings` 新增 `readme_max_chars: int`（默认 5000），main.py 传入采集层（与 `trending_days` 同一传递路径）。

### 2. Event 富化（src/collector.py）

`Event` 新增 4 个字段（均有默认值，现有测试构造不受影响）：

```python
readme: str = ""                            # README 全文截断
topics: list[str] = field(default_factory=list)  # GitHub topics
language: str = ""                          # 真实主要语言（API 值）
license: str = ""                           # 真实许可证 SPDX ID（API 值）
```

**就地填零成本字段**（各事件生成处）：

| 事件来源 | topics | language | license |
|---|---|---|---|
| `_repo_events`（star_spike/new_release/readme_update） | `meta["topics"]`（meta 已调 get_repo，零成本） | `meta["language"]` | `meta["license"]["spdx_id"]` |
| `_new_repo_events` / `search_trending` | `item["topics"]`（API item 自带） | `item["language"]` | `item["license"]["spdx_id"]` |
| Trending HTML（`fetch_github_trending`） | 无（HTML 里没有） | 已解析有 | 无 |

**统一富化函数**（新增，在 `collect_events` / `collect_fast_signals` / `collect_slow_signals` 收尾调用）：

```python
def _enrich_events(client: GitHubClient, events: list[Event], readme_max_chars: int) -> None:
    """按 repo 去重批量富化：抓 README；topics 缺失的仓库补调 get_repo。失败静默降级。"""
```

- 按 repo 去重：同一仓库一天多事件（star_spike + new_release + readme_update 三连）只抓一次，结果填回各事件。API 调用从「每事件 2 次」降为「每仓库 ≤2 次」。
- 每仓库：`get_readme` → `readme[:readme_max_chars]`；404/网络异常 → 空串，不阻塞、不进 failures。
- topics 为空的仓库（Trending HTML 来源）：补调一次 `get_repo` 拿 topics/language/license；失败留空。

**成本**：30 事件去重后约 25 仓库 ≈ 25 次 README + ≤20 次 get_repo，对认证 5000 次/小时配额无感。

### 3. LLM payload（src/analyzer.py `_events_payload`）

每个 item 新增 `readme` / `topics` / `language` / `license` 字段，与 detail 并列，LLM 可明确区分「一句话简介」与「完整 README」。

### 4. Prompt 诚实化重写（src/analyzer.py `PROMPT`）

- **删除输出字段**：`language`、`license`（改由 Event 直填，见第 5 节）。
- **删除**「信息不足时基于领域常识合理推断」。
- interpretation 新增约束：
  - 【背景与趋势】【核心机制】只能基于给定的 readme/detail/topics 写作；
  - README 未披露的实现细节，写「README 未披露具体实现」并转向可确认信息，**禁止推测**；
  - 字数弹性：材料充实 500~800 字，贫瘠可缩至 200~300 字，宁缺毋滥。
- diagram 新增约束：
  - 必须基于 README 中实际出现的模块名、数据流、依赖关系绘制；
  - README 未披露架构信息时 diagram 返回空字符串，**禁止万能模板**。
- `related`（竞品）保留 LLM 输出——该字段价值即领域知识，prompt 中明确「related 允许基于领域知识」。

### 5. language/license 落 Analysis（真实化）

- `_parse_analyses` 不再从 LLM 输出解析 language/license，改从 `event.language` / `event.license` 直填。
- `_noop_analysis` 同样填 event 值——降级条目也能展示真实语言/许可证。
- LLM 输出 token 减少，prompt 更聚焦解读本身。

### 6. 缓存指纹修复（src/collector.py `Event.fingerprint`）

```python
def fingerprint(self) -> str:
    h = hashlib.md5(self.detail[:200].encode("utf-8")).hexdigest()[:8]
    return f"{self.repo}|{self.kind}|{h}"
```

- 第二次 star_spike（stars 数变）/ 新 release（notes 变）→ 指纹变 → 重新分析 ✓
- trending/new_repo（description 一般不变）→ 指纹稳定，不重复分析 ✓

### 7. 缓存版本

`ANALYSIS_SCHEMA_VERSION` 5 → 6：prompt 结构、Analysis 字段来源、指纹规则均变，旧缓存自动失效重算。

### 8. 归档带 README（src/reporter.py `archive_docs`）

`event.readme` 非空时追加到归档文件（`## README 摘录` 小节），便于追溯「LLM 当时看到了什么」。

### 9. 测试

- test_collector：fingerprint 含 detail hash（同 repo 同 kind 不同 detail → 不同指纹）；`_enrich_events` 去重与失败静默降级。
- test_analyzer：payload 含新字段；prompt 含「README 未披露」约束、不再含 language/license 输出要求；解析结果 language/license 来自 event。
- test_reporter：archive 含 README 摘录。

## 风险与对策

| 风险 | 对策 |
|---|---|
| 5000 字符 × 6 仓库/批，GLM-4-Flash 生成 10K 输出约 150~240s，可能超 REQUEST_TIMEOUT=180s | readme_max_chars 配置化，首跑观测；超时降 3000 或 BATCH_SIZE 6→4 |
| prompt 大改导致 GLM 输出格式漂移 | `_parse_analyses` 已有健壮解析 + 单条/单批降级 + FallbackAnalyzer 兜底 |
| 指纹规则变更使旧缓存条目成死数据 | state.json 缓慢膨胀，量级小，暂不清理 |
