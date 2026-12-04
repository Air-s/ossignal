from src.state import DAILY_STATE_PATH, FAST_STATE_PATH, State


def _load_dict(path):
    import json
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def test_load_missing_file_returns_empty_state(tmp_path):
    s = State.load(tmp_path / "nope.json")
    assert s.repos == {}
    assert s.seen_new_repos == set()


def test_save_and_load_roundtrip(tmp_path):
    path = tmp_path / "state.json"
    s = State()
    s.update_repo("a/b", stars=100, release="v1", readme_sha="abc")
    s.seen_new_repos.add("org/new")
    s.save(path)

    loaded = State.load(path)
    assert loaded.repo_snapshot("a/b") == {"stars": 100, "last_release": "v1", "readme_sha": "abc"}
    assert "org/new" in loaded.seen_new_repos


def test_repo_snapshot_unknown_repo_returns_empty_dict(tmp_path):
    s = State()
    assert s.repo_snapshot("x/y") == {}


def test_http_cache_roundtrip(tmp_path):
    path = tmp_path / "state.json"
    s = State()
    s.http_cache['/repos/a/b?'] = {"etag": 'W/"1"', "json": {"stargazers_count": 1}}
    s.save(path)

    loaded = State.load(path)
    assert loaded.http_cache['/repos/a/b?']["etag"] == 'W/"1"'
    assert loaded.http_cache['/repos/a/b?']["json"] == {"stargazers_count": 1}


def test_save_split_writes_repos_to_fast_file(tmp_path):
    """fast 信号写 fast 文件：repos + analysis_cache/http_cache；不含 seen。"""
    s = State()
    s.update_repo("a/b", stars=100, release="v1", readme_sha="abc")
    s.cache_analysis("a/b|new_release", {"summary": "s"})
    s.seen_new_repos.add("org/new")  # fast 不应写 seen
    fast_path = tmp_path / "fast.json"
    s.save_split("fast", fast_path)

    data = _load_dict(fast_path)
    assert "a/b" in data["repos"]
    assert "a/b|new_release" in data["analysis_cache"]
    # fast 文件不应包含 seen（避免与 daily 冲突）
    assert "seen_new_repos" not in data


def test_save_split_writes_seen_to_daily_file(tmp_path):
    """daily 信号写 daily 文件：seen + analysis_cache/http_cache；不含 repos。"""
    s = State()
    s.seen_new_repos.add("org/new")
    s.cache_analysis("x/y|trending", {"summary": "d"})
    s.update_repo("a/b", stars=100, release="v1", readme_sha="abc")  # daily 不应写 repos
    daily_path = tmp_path / "daily.json"
    s.save_split("slow", daily_path)

    data = _load_dict(daily_path)
    assert "org/new" in data["seen_new_repos"]
    assert "x/y|trending" in data["analysis_cache"]
    # daily 文件不应包含 repos（repos 归 fast 独占）
    assert "repos" not in data


def test_load_merged_combines_fast_and_daily(tmp_path):
    """合并读：repos 来自 fast 文件，seen 来自 daily 文件，analysis_cache 取并集。"""
    # 写 fast 文件
    fast = State()
    fast.update_repo("a/b", stars=100, release="v1", readme_sha="abc")
    fast.cache_analysis("a/b|new_release", {"summary": "fast-only"})
    fast.save_split("fast", tmp_path / "fast.json")

    # 写 daily 文件
    daily = State()
    daily.seen_new_repos.add("org/new")
    daily.cache_analysis("x/y|trending", {"summary": "daily-only"})
    daily.save_split("slow", tmp_path / "daily.json")

    # 合并读
    merged = State.load_merged(tmp_path / "fast.json", tmp_path / "daily.json")
    assert merged.repo_snapshot("a/b") == {"stars": 100, "last_release": "v1", "readme_sha": "abc"}
    assert "org/new" in merged.seen_new_repos
    # analysis_cache 并集：两个文件的缓存都在
    assert "a/b|new_release" in merged.analysis_cache
    assert "x/y|trending" in merged.analysis_cache


def test_load_merged_missing_files_returns_empty(tmp_path):
    """两个文件都不存在时，合并读返回空 state。"""
    merged = State.load_merged(tmp_path / "nope-fast.json", tmp_path / "nope-daily.json")
    assert merged.repos == {}
    assert merged.seen_new_repos == set()
    assert merged.analysis_cache == {}
