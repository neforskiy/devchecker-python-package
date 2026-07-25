"""devchecker CLI — audits your dev environment across Termux, Linux, macOS, Windows."""

from __future__ import annotations

import typer
from rich.console import Console

from devchecker import __version__
from devchecker.autoinstall import install_tool
from devchecker.categories import all_categories, search_tools, tools_by_category
from devchecker.checker import check_tools
from devchecker.detector import get_system_info
from devchecker.doctor import run_doctor
from devchecker.formatter import print_summary, print_table, print_with_versions, to_json, to_yaml
from devchecker.installers import get_install_hint

app = typer.Typer(
    name="devchecker",
    help="Audit your development environment: which tools are installed, "
    "which are missing, and how to install them.",
    add_completion=True,
)
console = Console()


def _version_callback(value: bool) -> None:
    if value:
        console.print(f"devchecker {__version__}")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False, "--version", callback=_version_callback, is_eager=True,
        help="Show the devchecker version and exit.",
    ),
) -> None:
    """devchecker: know what's installed before you start coding."""


@app.command()
def check(
    category: str = typer.Option(
        None, "--category", "-c",
        help=f"Only check one category. One of: {', '.join(all_categories())}",
    ),
    search: str = typer.Option(
        None, "--search", "-s", help="Only check tools whose name matches this text."
    ),
    as_json: bool = typer.Option(False, "--json", "-j", help="Output as JSON."),
    as_yaml: bool = typer.Option(False, "--yaml", "-y", help="Output as YAML."),
    summary: bool = typer.Option(
        False, "--summary", help="Print a one-line summary instead of the full table."
    ),
    missing_only: bool = typer.Option(
        False, "--missing-only", help="Only show tools that are not installed."
    ),
    with_versions: bool = typer.Option(
        False, "-wv", "--with-versions",
        help="Compact per-line output with versions, e.g. 'Git установлен, v.2.43.0'.",
    ),
    no_color: bool = typer.Option(False, "--no-color", help="Disable colored output."),
) -> None:
    """Check which development tools are installed (default command)."""
    if search:
        tools = search_tools(search)
    else:
        tools = tools_by_category(category)

    if not tools:
        console.print(f"[red]No tools matched category={category!r} search={search!r}[/red]")
        raise typer.Exit(code=1)

    results = check_tools(tools)

    if missing_only:
        results = [r for r in results if not r.installed]

    if as_json:
        console.print(to_json(results))
        return
    if as_yaml:
        console.print(to_yaml(results))
        return
    if summary:
        print_summary(results, no_color=no_color)
        return
    if with_versions:
        print_with_versions(results, no_color=no_color)
        return

    print_table(results, no_color=no_color)


@app.command()
def doctor(
    no_color: bool = typer.Option(False, "--no-color", help="Disable colored output."),
) -> None:
    """Analyze the environment for broken tool combos and give a health score."""
    from devchecker.categories import TOOLS

    results = check_tools(TOOLS)
    score, findings = run_doctor(results)

    local_console = Console(no_color=no_color)
    color = "green" if score >= 80 else "yellow" if score >= 50 else "red"
    local_console.print(f"[bold]Environment health score:[/bold] [{color}]{score}/100[/{color}]")
    local_console.print()
    for finding in findings:
        icon = "⚠" if finding.severity == "warning" else "ℹ"
        style = "yellow" if finding.severity == "warning" else "cyan"
        local_console.print(f"[{style}]{icon}  {finding.message}[/{style}]")


@app.command()
def install(
    tool: str = typer.Argument(..., help="Tool key, e.g. 'nodejs', 'docker', 'composer'."),
) -> None:
    """Show the install command for a specific tool on your current platform."""
    info = get_system_info()
    hint = get_install_hint(tool, info.platform)
    if hint is None:
        console.print(
            f"[yellow]No install hint available for '{tool}' on {info.platform.value}.[/yellow]"
        )
        raise typer.Exit(code=1)
    console.print(f"[bold]{tool}[/bold] on [cyan]{info.platform.value}[/cyan]:")
    console.print(f"  {hint}")


@app.command()
def autoinstall(
    category: str = typer.Option(
        None, "--category", "-c", help="Only install missing tools from this category."
    ),
    search: str = typer.Option(
        None, "--search", "-s", help="Only install missing tools matching this text."
    ),
    yes: bool = typer.Option(
        False, "--yes", "-y", help="Don't ask for confirmation before installing."
    ),
    no_color: bool = typer.Option(False, "--no-color", help="Disable colored output."),
) -> None:
    """Automatically install every missing (checkable) tool.

    Runs each tool's package-manager command for your detected platform
    (apt/pkg/brew/winget, or a documented special-case like rustup). Tools
    with no unattended install path are reported, not guessed at.
    """
    local_console = Console(no_color=no_color)

    if search:
        tools = search_tools(search)
    else:
        tools = tools_by_category(category)

    if not tools:
        local_console.print(f"[red]No tools matched category={category!r} search={search!r}[/red]")
        raise typer.Exit(code=1)

    missing = [t for t in tools if not check_tools([t])[0].installed]
    if not missing:
        local_console.print("[green]Nothing to install — everything checked is already present.[/green]")
        return

    local_console.print(f"[bold]About to attempt install for:[/bold] {', '.join(t.name for t in missing)}")
    if not yes:
        confirmed = typer.confirm("Proceed?")
        if not confirmed:
            local_console.print("Aborted.")
            raise typer.Exit()

    outcomes = []
    for tool in missing:
        with local_console.status(f"[cyan]Устанавливаю {tool.name}...[/cyan]", spinner="dots"):
            def _on_line(line: str) -> None:
                if line.strip():
                    local_console.print(f"  [dim]{line}[/dim]")

            outcome = install_tool(tool, on_output=_on_line)
        outcomes.append(outcome)

        if outcome.status == "installed":
            local_console.print(f"[green]✓ {outcome.name} installed[/green]")
        elif outcome.status == "already_installed":
            local_console.print(f"[cyan]• {outcome.name} was already installed[/cyan]")
        elif outcome.status == "manual_only":
            local_console.print(f"[yellow]! {outcome.name}: manual install needed — {outcome.detail}[/yellow]")
        else:
            local_console.print(f"[bold red]✗ {outcome.name} failed:[/bold red] {outcome.detail}")


@app.command()
def info() -> None:
    """Show detected platform and Python details."""
    sys_info = get_system_info()
    console.print(f"[bold]Platform:[/bold] {sys_info.platform.value}")
    console.print(f"[bold]OS:[/bold] {sys_info.os_name} {sys_info.os_version}")
    console.print(f"[bold]Architecture:[/bold] {sys_info.architecture}")
    console.print(f"[bold]Python:[/bold] {sys_info.python_version}")
    console.print(f"[bold]Shell:[/bold] {sys_info.shell or 'unknown'}")


if __name__ == "__main__":
    app()
