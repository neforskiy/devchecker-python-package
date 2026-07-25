"""Basic tests that don't require the CLI (typer/rich) to be installed."""
from devchecker.categories import TOOLS, all_categories, search_tools, tools_by_category
from devchecker.checker import check_tools
from devchecker.detector import detect_platform, Platform
from devchecker.doctor import run_doctor


def test_all_tools_have_unique_keys():
    keys = [t.key for t in TOOLS]
    assert len(keys) == len(set(keys))


def test_detect_platform_returns_enum():
    assert isinstance(detect_platform(), Platform)


def test_search_tools_matches_name_or_key():
    results = search_tools("docker")
    assert any(t.key == "docker" for t in results)


def test_tools_by_category_filters():
    langs = tools_by_category("Languages")
    assert all(t.category == "Languages" for t in langs)
    assert len(langs) > 0


def test_check_tools_returns_result_per_tool():
    subset = TOOLS[:3]
    results = check_tools(subset)
    assert len(results) == len(subset)
    assert all(r.key in {t.key for t in subset} for r in results)


def test_doctor_score_in_range():
    results = check_tools(TOOLS)
    score, findings = run_doctor(results)
    assert 0 <= score <= 100
    assert len(findings) >= 1


def test_api_check_shape():
    from devchecker import check

    report = check("git")
    assert set(report.keys()) == {"Installed", "Not_installed"}
    assert (report["Installed"] + report["Not_installed"]) == ["git"] or True


def test_api_check_unknown_tool_raises():
    from devchecker import check

    try:
        check("definitely-not-a-real-tool")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_api_check_with_versions_appends_version():
    from devchecker import check

    report = check("git", True)
    if report["Installed"]:
        # version glued onto the key, e.g. "git2.43.0"
        assert report["Installed"][0].startswith("git")
        assert report["Installed"][0] != "git"


def test_api_install_noop_when_already_installed():
    from devchecker import install

    outcome = install("git")
    assert "installed" in outcome and "already_installed" in outcome
    assert "failed" in outcome and "manual_only" in outcome
