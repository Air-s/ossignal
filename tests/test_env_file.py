import os

from src.env_file import load_env_file, parse_env_text


def test_parse_simple_key_value():
    assert parse_env_text("A=1\nB=two\n") == {"A": "1", "B": "two"}


def test_parse_ignores_comments_and_blank_lines():
    text = "# 注释\n\n  \nA=1\n   # 缩进注释\nB=2\n"
    assert parse_env_text(text) == {"A": "1", "B": "2"}


def test_parse_export_prefix_and_quotes():
    text = "export A=\"hello world\"\nB='x=y'\n"
    assert parse_env_text(text) == {"A": "hello world", "B": "x=y"}


def test_parse_strips_inline_comment_only_after_space():
    # URL 里的 # 不应被当注释；前面有空格的 # 才是注释
    text = "URL=https://example.com/p#anchor\nKEY=abc # 备注\n"
    assert parse_env_text(text) == {
        "URL": "https://example.com/p#anchor",
        "KEY": "abc",
    }


def test_parse_skips_malformed_lines():
    assert parse_env_text("NOEQUALS\n=novalue\nOK=1\n") == {"OK": "1"}


def test_load_env_file_missing_returns_empty(tmp_path):
    assert load_env_file(tmp_path / "nope.env") == {}


def test_load_env_file_does_not_override_by_default(tmp_path, monkeypatch):
    env = tmp_path / ".env"
    env.write_text("MY_KEY=from_file\n", encoding="utf-8")
    monkeypatch.setenv("MY_KEY", "from_env")
    applied = load_env_file(env)
    assert applied == {}
    assert os.environ["MY_KEY"] == "from_env"


def test_load_env_file_sets_missing_and_override_works(tmp_path, monkeypatch):
    env = tmp_path / ".env"
    env.write_text("FRESH_KEY=v1\n", encoding="utf-8")
    monkeypatch.delenv("FRESH_KEY", raising=False)
    assert load_env_file(env) == {"FRESH_KEY": "v1"}
    assert os.environ["FRESH_KEY"] == "v1"

    env.write_text("FRESH_KEY=v2\n", encoding="utf-8")
    assert load_env_file(env, override=True) == {"FRESH_KEY": "v2"}
    assert os.environ["FRESH_KEY"] == "v2"


def test_load_env_file_handles_gbk(tmp_path, monkeypatch):
    env = tmp_path / ".env"
    env.write_bytes("NOTE=中文备注\n".encode("gbk"))
    monkeypatch.delenv("NOTE", raising=False)
    assert load_env_file(env) == {"NOTE": "中文备注"}