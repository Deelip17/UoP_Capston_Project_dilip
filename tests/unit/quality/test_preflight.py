"""The pre-demo check reports problems instead of hiding them (NFR-05, NFR-20)."""

from __future__ import annotations

from pathlib import Path

import pytest

from aitaf.quality import preflight


@pytest.mark.blackbox
def test_an_old_python_fails_and_a_current_one_passes() -> None:
    assert preflight.check_python((3, 11)).status == "FAIL"
    assert preflight.check_python((3, 12)).status == "OK"


@pytest.mark.blackbox
def test_a_live_provider_is_a_warning_and_the_key_is_never_printed() -> None:
    assert preflight.check_provider({}).status == "OK"
    live = preflight.check_provider({"LLM_PROVIDER": "openai", "OPENAI_API_KEY": "sk-secret-123"})
    assert live.status == "WARN" and "sk-secret-123" not in live.detail


@pytest.mark.whitebox
def test_missing_demo_files_are_reported_by_name(tmp_path: Path) -> None:
    (tmp_path / "a.txt").write_text("x", encoding="utf-8")
    found = preflight.check_files(tmp_path, ("a.txt", "b.txt"))
    assert [c.status for c in found] == ["OK", "FAIL"] and "b.txt is missing" in found[1].detail


@pytest.mark.whitebox
def test_the_real_demo_files_exist_in_the_repository() -> None:
    assert all(c.status == "OK" for c in preflight.check_files())


@pytest.mark.blackbox
def test_the_command_exits_one_on_a_failure_and_zero_when_ready(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    ok = [preflight.Check("OK", "Python", "3.12")]
    monkeypatch.setattr(preflight, "run_checks", lambda env=None: ok)
    assert preflight.main([]) == 0 and "ready to record" in capsys.readouterr().out
    bad = ok + [preflight.Check("FAIL", "Chromium", "does not start")]
    monkeypatch.setattr(preflight, "run_checks", lambda env=None: bad)
    assert preflight.main([]) == 1 and "fix the lines above" in capsys.readouterr().out
