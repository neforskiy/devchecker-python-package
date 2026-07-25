"""Runs the actual detection: finds executables on PATH and parses versions."""

from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass

from devchecker.categories import Tool
from devchecker.detector import which


@dataclass
class ToolResult:
    key: str
    name: str
    category: str
    installed: bool
    version: str | None
    path: str | None
    required: bool
    error: str | None = None


def _run_version_command(executable_path: str, version_args: list[str]) -> str | None:
    try:
        proc = subprocess.run(
            [executable_path, *version_args],
            capture_output=True,
            text=True,
            timeout=5,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None

    # Some tools (notably `java -version`) print to stderr instead of stdout.
    output = proc.stdout.strip() or proc.stderr.strip()
    return output or None


def _extract_version(raw_output: str, pattern: str) -> str | None:
    match = re.search(pattern, raw_output)
    if match:
        return match.group(1)
    return None


def check_tool(tool: Tool) -> ToolResult:
    for executable in tool.executables:
        path = which(executable)
        if not path:
            continue

        raw_output = _run_version_command(path, tool.version_args)
        if raw_output is None:
            return ToolResult(
                key=tool.key,
                name=tool.name,
                category=tool.category,
                installed=True,
                version=None,
                path=path,
                required=tool.required,
                error="found on PATH but version command failed",
            )

        version = _extract_version(raw_output, tool.version_pattern)
        return ToolResult(
            key=tool.key,
            name=tool.name,
            category=tool.category,
            installed=True,
            version=version or raw_output.splitlines()[0][:60],
            path=path,
            required=tool.required,
        )

    return ToolResult(
        key=tool.key,
        name=tool.name,
        category=tool.category,
        installed=False,
        version=None,
        path=None,
        required=tool.required,
    )


def check_tools(tools: list[Tool]) -> list[ToolResult]:
    return [check_tool(t) for t in tools]
