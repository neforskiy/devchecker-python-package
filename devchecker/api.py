"""Programmatic API — the `from devchecker import check, install` surface.

Deliberately independent of the CLI layer (no Typer/Rich import here) so
`import devchecker` stays lightweight for library use.

    from devchecker import check, install

    check()                    # -> {"Installed": [...], "Not_installed": [...]}
    check("git")                # -> same shape, checks only git
    check("all", True)          # -> versions appended to installed tool names

    install()                   # check(), then install everything missing
    install("git")               # only installs git if it's missing
"""

from __future__ import annotations

from devchecker.autoinstall import install_tools
from devchecker.categories import TOOLS, Tool
from devchecker.checker import check_tools


def _resolve_tools(tool: str | None) -> list[Tool]:
    if tool is None or tool.lower() == "all":
        return list(TOOLS)

    key = tool.strip().lower()
    matched = [t for t in TOOLS if t.key == key]
    if not matched:
        available = ", ".join(t.key for t in TOOLS)
        raise ValueError(f"Unknown tool '{tool}'. Available keys: {available}")
    return matched


def check(tool: str | None = "all", with_versions: bool = False) -> dict:
    """Check one tool (by key, e.g. 'git') or all of them ('all' / None).

    Returns a plain dict — JSON-shaped and json.dumps()-ready:
        {"Installed": ["git", "php", "nodejs"],
         "Not_installed": ["composer", "docker", "python"]}

    With with_versions=True, installed entries get the version appended
    directly to the key, e.g. "composer1.2.3".
    """
    tools = _resolve_tools(tool)
    results = check_tools(tools)

    installed: list[str] = []
    not_installed: list[str] = []
    for result in results:
        if result.installed:
            if with_versions and result.version:
                installed.append(f"{result.key}{result.version}")
            else:
                installed.append(result.key)
        else:
            not_installed.append(result.key)

    return {"Installed": installed, "Not_installed": not_installed}


def install(tool: str | None = "all") -> dict:
    """Check `tool` (or everything), then install whatever is missing.

    Returns:
        {"installed": [...],          # newly installed this run
         "already_installed": [...],  # nothing to do
         "failed": {key: error, ...},        # install command ran but failed
         "manual_only": {key: hint, ...}}     # no unattended installer available
    """
    tools = _resolve_tools(tool)
    outcomes = install_tools(tools)

    return {
        "installed": [o.key for o in outcomes if o.status == "installed"],
        "already_installed": [o.key for o in outcomes if o.status == "already_installed"],
        "failed": {o.key: o.detail for o in outcomes if o.status == "failed"},
        "manual_only": {o.key: o.detail for o in outcomes if o.status == "manual_only"},
    }
