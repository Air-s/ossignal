"""极简 .env 加载器（无第三方依赖）。

用途：本地 dry-run 时，把项目根目录 `.env` 里的凭据注入环境变量，
避免每次手动 export / 在 PowerShell 里粘贴长 token。

设计约束：
- **不覆盖**已存在的环境变量（GitHub Actions 注入的 secrets 优先级更高）；
- 支持 `KEY=VALUE`、`export KEY=VALUE`、`#` 注释、空行、单双引号包裹；
- 值里的 `#` 只有出现在引号外**且前面有空格**时才当注释起点，
  以支持 API Key / URL 里出现的 `#`（例如 webhook 片段标识）；
- 文件不存在时静默返回 {}，不报错。
"""

from __future__ import annotations

import os
from pathlib import Path

DEFAULT_ENV_PATH = Path(__file__).resolve().parent.parent / ".env"


def parse_env_text(text: str) -> dict[str, str]:
    """把 .env 文本解析成 dict（纯函数，便于单测）。"""
    result: dict[str, str] = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].strip()
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if not key:
            continue
        value = value.strip()
        if value[:1] in ("'", '"'):
            quote = value[0]
            end = value.find(quote, 1)
            value = value[1:end] if end != -1 else value[1:]
        else:
            # 未加引号：仅当 # 前有空白时才截断为注释
            for i, ch in enumerate(value):
                if ch == "#" and i > 0 and value[i - 1] in " \t":
                    value = value[:i]
                    break
            value = value.strip()
        result[key] = value
    return result


def load_env_file(path: str | Path | None = None, override: bool = False) -> dict[str, str]:
    """加载 .env 到 os.environ，返回本次实际生效的键值对。"""
    env_path = Path(path) if path is not None else DEFAULT_ENV_PATH
    if not env_path.is_file():
        return {}
    try:
        text = env_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        text = env_path.read_text(encoding="gbk", errors="replace")

    applied: dict[str, str] = {}
    for key, value in parse_env_text(text).items():
        if not override and key in os.environ and os.environ[key] != "":
            continue
        os.environ[key] = value
        applied[key] = value
    return applied