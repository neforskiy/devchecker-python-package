"""Registry of tools devchecker knows how to detect, grouped by category."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Tool:
    key: str  # stable identifier, e.g. "nodejs"
    name: str  # display name, e.g. "Node.js"
    category: str
    # Candidate executables to try, in order, e.g. ["node"] or ["python3", "python"]
    executables: list[str]
    # Args appended to the found executable to print a version string
    version_args: list[str] = field(default_factory=lambda: ["--version"])
    # Regex to pull the version number out of the command output
    version_pattern: str = r"(\d+\.\d+(?:\.\d+)?)"
    required: bool = False  # part of the "core" set used by --summary


TOOLS: list[Tool] = [
    # --- Version control -----------------------------------------------
    Tool("git", "Git", "Version Control", ["git"], required=True),
    Tool("gh", "GitHub CLI", "Version Control", ["gh"]),
    # --- Languages / runtimes -------------------------------------------
    Tool("python", "Python", "Languages", ["python3", "python"], required=True),
    Tool("nodejs", "Node.js", "Languages", ["node"], required=True),
    Tool("php", "PHP", "Languages", ["php"]),
    Tool("ruby", "Ruby", "Languages", ["ruby"]),
    Tool("go", "Go", "Languages", ["go"]),
    Tool("rust", "Rust", "Languages", ["rustc"]),
    Tool("java", "Java", "Languages", ["java"], version_args=["-version"]),
    Tool("perl", "Perl", "Languages", ["perl"]),
    # --- Package managers -------------------------------------------------
    Tool("npm", "npm", "Package Managers", ["npm"], required=True),
    Tool("yarn", "Yarn", "Package Managers", ["yarn"]),
    Tool("pnpm", "pnpm", "Package Managers", ["pnpm"]),
    Tool("pip", "pip", "Package Managers", ["pip3", "pip"]),
    Tool("composer", "Composer", "Package Managers", ["composer"]),
    Tool("cargo", "Cargo", "Package Managers", ["cargo"]),
    Tool("gem", "RubyGems", "Package Managers", ["gem"]),
    # --- Containers & virtualization --------------------------------------
    Tool("docker", "Docker", "Containers", ["docker"], required=True),
    Tool("docker-compose", "Docker Compose", "Containers", ["docker-compose"], version_args=["version"]),
    Tool("podman", "Podman", "Containers", ["podman"]),
    Tool("kubectl", "kubectl", "Containers", ["kubectl"], version_args=["version", "--client"]),
    # --- Databases ----------------------------------------------------------
    Tool("mysql", "MySQL client", "Databases", ["mysql"]),
    Tool("psql", "PostgreSQL client", "Databases", ["psql"]),
    Tool("redis-cli", "Redis CLI", "Databases", ["redis-cli"]),
    Tool("sqlite3", "SQLite", "Databases", ["sqlite3"]),
    Tool("mongosh", "MongoDB Shell", "Databases", ["mongosh"]),
    # --- Build tools & compilers ---------------------------------------------
    Tool("make", "Make", "Build Tools", ["make"]),
    Tool("cmake", "CMake", "Build Tools", ["cmake"]),
    Tool("gcc", "GCC", "Build Tools", ["gcc"]),
    Tool("clang", "Clang", "Build Tools", ["clang"]),
    # --- Networking / misc utilities ----------------------------------------
    Tool("curl", "curl", "Utilities", ["curl"]),
    Tool("wget", "wget", "Utilities", ["wget"]),
    Tool("ssh", "OpenSSH", "Utilities", ["ssh"], version_args=["-V"]),
    Tool("ffmpeg", "FFmpeg", "Utilities", ["ffmpeg"]),
    Tool("jq", "jq", "Utilities", ["jq"]),
]


def all_categories() -> list[str]:
    seen: list[str] = []
    for tool in TOOLS:
        if tool.category not in seen:
            seen.append(tool.category)
    return seen


def tools_by_category(category: str | None = None) -> list[Tool]:
    if category is None:
        return list(TOOLS)
    category_lower = category.lower()
    return [t for t in TOOLS if t.category.lower() == category_lower]


def search_tools(query: str) -> list[Tool]:
    query_lower = query.lower()
    return [
        t
        for t in TOOLS
        if query_lower in t.key.lower() or query_lower in t.name.lower()
    ]
