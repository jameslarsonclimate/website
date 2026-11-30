import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


@pytest.fixture(autouse=True)
def _isolated_cache(tmp_path, monkeypatch):
    """Never read or write the real model-result cache during tests."""
    import wxc_cache
    monkeypatch.setattr(wxc_cache, "CACHE_DIR", tmp_path / "cache")


@pytest.fixture(autouse=True)
def _no_nbm_network(monkeypatch):
    """NBM text comes from AWS (wxc_nbm_text): a test that reaches it without a fake fails."""
    import wxc_nbm_text

    class NoNetwork:
        @staticmethod
        def get(url, *a, **k):
            pytest.fail(f"network call in an offline test: {url}")
    monkeypatch.setattr(wxc_nbm_text, "_session", lambda: NoNetwork)
    wxc_nbm_text.station_block.cache_clear()


@pytest.fixture(autouse=True)
def _no_wxc_results_network(tmp_path, monkeypatch):
    """wxchallenge.com results (wxc_team): never fetched, and never the real team files, in tests."""
    import wxc_team
    fail = lambda *a, **k: pytest.fail("network call in an offline test: results.php")  # noqa: E731
    monkeypatch.setattr(wxc_team, "_post", fail)
    monkeypatch.setattr(wxc_team, "RAW", tmp_path / "team_raw.json")
    monkeypatch.setattr(wxc_team, "OUT", tmp_path / "team.json")
    monkeypatch.setattr(wxc_team, "_city_start", lambda station: None)   # never the real verification.json


@pytest.fixture(autouse=True)
def _isolated_claude(tmp_path, monkeypatch):
    """The Claude forecaster (wxc_claude): never the real records, never the CLI, never IEM."""
    import wxc_claude
    home = tmp_path / "claude_forecaster"
    for k, v in {"HOME_DIR": home, "RUNS": home / "runs.jsonl", "NOTES_DIR": home / "notes",
                 "INPUTS_DIR": home / "inputs", "LOG": home / "log.jsonl",
                 "TOKEN_FILE": home / ".oauth_token"}.items():
        monkeypatch.setattr(wxc_claude, k, v)
    monkeypatch.setattr(wxc_claude, "call_claude",
                        lambda *a, **k: pytest.fail("claude CLI called in an offline test"))
    monkeypatch.setattr(wxc_claude, "_get", lambda *a, **k: pytest.fail(f"network call in an offline test: {a[:1]}"))
    # a saved live/late forecast kicks the pipeline: recorded here, never run
    kicks = []
    monkeypatch.setattr(wxc_claude, "_kick_pipeline", lambda: kicks.append(1))
    monkeypatch.setattr(wxc_claude, "_test_kicks", kicks, raising=False)


def pytest_configure(config):
    config.addinivalue_line("markers", "real_network_check: keep wxc_carryover.network_up (no stub)")


@pytest.fixture(autouse=True)
def _assume_online(request, monkeypatch):
    """main()'s start-up connectivity check would open real sockets; tests fake every source."""
    import wxc_carryover
    if request.node.get_closest_marker("real_network_check"):
        return
    monkeypatch.setattr(wxc_carryover, "network_up", lambda *a, **k: True)


@pytest.fixture(autouse=True)
def _isolated_brief_archive(tmp_path, monkeypatch):
    """Never add test briefs to the real brief archive (briefs/)."""
    import wxc_brief_archive
    monkeypatch.setattr(wxc_brief_archive, "ARCHIVE", tmp_path / "briefs")
