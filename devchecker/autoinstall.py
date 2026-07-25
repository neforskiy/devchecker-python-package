"""Runs the install commands from installers.py against the real system.

This is the module `--autoinstall` (CLI) and `install()` (Python API) both
call into. It never runs anything the user didn't ask for: it only acts on
tools that `checker.check_tool()` reports as missing.

Output is streamed line-by-line as it's produced (not buffered until the
process exits) so a slow `apt`/`pkg`/`npm install` shows real progress
instead of looking like it's hung.
"""

from __future__ import annotations

import subprocess
from collections.abc import Callable
from dataclasses import dataclass

from devchecker.categories import Tool
from devchecker.checker import ToolResult, check_tool
from devchecker.detector import Platform, detect_platform
from devchecker.installers import get_install_command, get_install_hint

OnOutput = Callable[[str], None]


@dataclass
class InstallOutcome:
    key: str
    name: str
    status: str  # "already_installed" | "installed" | "failed" | "manual_only"
    detail: str | None = None  # captured output/error, or the manual hint


def _run_command(command: list[str] | str, on_output: OnOutput | None = None) -> tuple[bool, str]:
    """Runs `command`, streaming each output line to `on_output` as it
    arrives (if given), and always returns the full captured text too."""
    try:
        if isinstance(command, str):
            proc = subprocess.Popen(
                command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, bufsize=1,
            )
        else:
            proc = subprocess.Popen(
                command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, bufsize=1,
            )
    except OSError as exc:
        return False, str(exc)

    lines: list[str] = []
    assert proc.stdout is not None
    try:
        for raw_line in proc.stdout:
            line = raw_line.rstrip("\n")
            lines.append(line)
            if on_output:
                on_output(line)
        proc.wait(timeout=1800)
    except subprocess.TimeoutExpired:
        proc.kill()
        return False, "timed out after 30 minutes"

    output = "\n".join(lines).strip()
    if proc.returncode == 0:
        return True, output
    return False, output or f"exit code {proc.returncode}"


def install_tool(
    tool: Tool,
    platform: Platform | None = None,
    on_output: OnOutput | None = None,
) -> InstallOutcome:
    """Checks one tool, and installs it if (and only if) it's missing.

    Pass on_output to get each line of the install command's output as it's
    produced — e.g. to print live progress instead of waiting in silence."""
    platform = platform or detect_platform()

    result: ToolResult = check_tool(tool)
    if result.installed:
        return InstallOutcome(tool.key, tool.name, "already_installed", result.version)

    command = get_install_command(tool.key, platform)
    if command is None:
        hint = get_install_hint(tool.key, platform)
        return InstallOutcome(
            tool.key, tool.name, "manual_only",
            hint or "no install command known for this platform",
        )

    success, output = _run_command(command, on_output=on_output)
    if success:
        return InstallOutcome(tool.key, tool.name, "installed", output[-200:] or None)
    return InstallOutcome(tool.key, tool.name, "failed", output[-400:])


def install_tools(
    tools: list[Tool],
    platform: Platform | None = None,
    on_output: OnOutput | None = None,
) -> list[InstallOutcome]:
    platform = platform or detect_platform()
    return [install_tool(t, platform, on_output=on_output) for t in tools]
