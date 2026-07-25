"""Renders ToolResult lists as a rich table, JSON, YAML, or a one-line summary."""

from __future__ import annotations

import json
from dataclasses import asdict

import yaml
from rich.console import Console
from rich.table import Table

from devchecker.checker import ToolResult

console = Console()


def _group_by_category(results: list[ToolResult]) -> dict[str, list[ToolResult]]:
    grouped: dict[str, list[ToolResult]] = {}
    for result in results:
        grouped.setdefault(result.category, []).append(result)
    return grouped


def print_table(results: list[ToolResult], no_color: bool = False) -> None:
    local_console = Console(no_color=no_color)
    for category, items in _group_by_category(results).items():
        table = Table(title=category, header_style="bold cyan", show_lines=False)
        table.add_column("Tool")
        table.add_column("Status")
        table.add_column("Version")
        table.add_column("Path", overflow="fold")

        for item in items:
            if item.installed:
                status = "[green]✓ installed[/green]"
            elif item.required:
                status = "[bold red]✗ missing[/bold red]"
            else:
                status = "[yellow]✗ missing[/yellow]"
            table.add_row(
                item.name,
                status,
                item.version or "-",
                item.path or "-",
            )
        local_console.print(table)


def to_json(results: list[ToolResult]) -> str:
    return json.dumps([asdict(r) for r in results], indent=2, ensure_ascii=False)


def to_yaml(results: list[ToolResult]) -> str:
    return yaml.dump([asdict(r) for r in results], sort_keys=False, allow_unicode=True)


def print_with_versions(results: list[ToolResult], no_color: bool = False) -> None:
    """The -wv / --with-versions style: one line per tool, e.g.
    'Git установлен, v.2.43.0' / 'Docker не установлен'."""
    local_console = Console(no_color=no_color)
    for category, items in _group_by_category(results).items():
        local_console.print(f"[bold cyan]{category}[/bold cyan]")
        for item in items:
            if item.installed:
                version = f", v.{item.version}" if item.version else ""
                local_console.print(f"  [green]{item.name} установлен{version}[/green]")
            else:
                style = "bold red" if item.required else "yellow"
                local_console.print(f"  [{style}]{item.name} не установлен[/{style}]")


def print_summary(results: list[ToolResult], no_color: bool = False) -> None:
    local_console = Console(no_color=no_color)
    installed = [r for r in results if r.installed]
    missing = [r for r in results if not r.installed]
    missing_required = [r for r in missing if r.required]

    local_console.print(
        f"[bold]{len(installed)}/{len(results)}[/bold] tools installed"
    )
    if missing_required:
        names = ", ".join(r.name for r in missing_required)
        local_console.print(f"[bold red]Missing required:[/bold red] {names}")
    elif missing:
        names = ", ".join(r.name for r in missing)
        local_console.print(f"[yellow]Missing optional:[/yellow] {names}")
    else:
        local_console.print("[green]All checked tools are installed.[/green]")
