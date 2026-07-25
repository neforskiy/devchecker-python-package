"""OS-specific install-hint suggestions for missing tools."""

from __future__ import annotations

from devchecker.detector import Platform

# key -> { platform -> install command }
# Not every tool has a hint for every platform; fall back to a generic message.
INSTALL_HINTS: dict[str, dict[Platform, str]] = {
    "git": {
        Platform.TERMUX: "pkg install git",
        Platform.LINUX: "sudo apt install git  (or: sudo dnf install git)",
        Platform.MACOS: "brew install git",
        Platform.WINDOWS: "winget install --id Git.Git",
    },
    "gh": {
        Platform.TERMUX: "pkg install gh",
        Platform.LINUX: "sudo apt install gh",
        Platform.MACOS: "brew install gh",
        Platform.WINDOWS: "winget install --id GitHub.cli",
    },
    "python": {
        Platform.TERMUX: "pkg install python",
        Platform.LINUX: "sudo apt install python3",
        Platform.MACOS: "brew install python",
        Platform.WINDOWS: "winget install --id Python.Python.3.12",
    },
    "nodejs": {
        Platform.TERMUX: "pkg install nodejs",
        Platform.LINUX: "sudo apt install nodejs  (or use nvm/fnm for version control)",
        Platform.MACOS: "brew install node",
        Platform.WINDOWS: "winget install --id OpenJS.NodeJS",
    },
    "npm": {
        Platform.TERMUX: "pkg install nodejs (npm is bundled)",
        Platform.LINUX: "sudo apt install npm",
        Platform.MACOS: "brew install node (npm is bundled)",
        Platform.WINDOWS: "npm ships with the Node.js installer",
    },
    "yarn": {
        Platform.TERMUX: "npm install -g yarn",
        Platform.LINUX: "npm install -g yarn",
        Platform.MACOS: "brew install yarn",
        Platform.WINDOWS: "winget install --id Yarn.Yarn",
    },
    "pnpm": {
        Platform.TERMUX: "npm install -g pnpm",
        Platform.LINUX: "npm install -g pnpm",
        Platform.MACOS: "brew install pnpm",
        Platform.WINDOWS: "winget install --id pnpm.pnpm",
    },
    "pip": {
        Platform.TERMUX: "pkg install python-pip",
        Platform.LINUX: "sudo apt install python3-pip",
        Platform.MACOS: "python3 -m ensurepip --upgrade",
        Platform.WINDOWS: "python -m ensurepip --upgrade",
    },
    "php": {
        Platform.TERMUX: "pkg install php",
        Platform.LINUX: "sudo apt install php",
        Platform.MACOS: "brew install php",
        Platform.WINDOWS: "winget install --id PHP.PHP",
    },
    "composer": {
        Platform.TERMUX: "pkg install composer",
        Platform.LINUX: "sudo apt install composer  (or use the official installer script)",
        Platform.MACOS: "brew install composer",
        Platform.WINDOWS: "winget install --id Composer.Composer",
    },
    "ruby": {
        Platform.TERMUX: "pkg install ruby",
        Platform.LINUX: "sudo apt install ruby-full",
        Platform.MACOS: "brew install ruby",
        Platform.WINDOWS: "winget install --id RubyInstallerTeam.Ruby",
    },
    "gem": {
        Platform.TERMUX: "pkg install ruby (gem is bundled)",
        Platform.LINUX: "sudo apt install ruby-full (gem is bundled)",
        Platform.MACOS: "brew install ruby (gem is bundled)",
        Platform.WINDOWS: "gem ships with the Ruby installer",
    },
    "go": {
        Platform.TERMUX: "pkg install golang",
        Platform.LINUX: "sudo apt install golang-go",
        Platform.MACOS: "brew install go",
        Platform.WINDOWS: "winget install --id GoLang.Go",
    },
    "rust": {
        Platform.TERMUX: "pkg install rust",
        Platform.LINUX: "curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh",
        Platform.MACOS: "brew install rust",
        Platform.WINDOWS: "winget install --id Rustlang.Rustup",
    },
    "cargo": {
        Platform.TERMUX: "pkg install rust (cargo is bundled)",
        Platform.LINUX: "install rustup (cargo is bundled)",
        Platform.MACOS: "brew install rust (cargo is bundled)",
        Platform.WINDOWS: "cargo ships with the Rust installer",
    },
    "java": {
        Platform.TERMUX: "pkg install openjdk-17",
        Platform.LINUX: "sudo apt install default-jdk",
        Platform.MACOS: "brew install openjdk",
        Platform.WINDOWS: "winget install --id Microsoft.OpenJDK.17",
    },
    "docker": {
        Platform.TERMUX: "Docker requires a rooted device or a remote host; not natively supported",
        Platform.LINUX: "curl -fsSL https://get.docker.com | sh",
        Platform.MACOS: "brew install --cask docker",
        Platform.WINDOWS: "winget install --id Docker.DockerDesktop",
    },
    "docker-compose": {
        Platform.LINUX: "sudo apt install docker-compose-plugin",
        Platform.MACOS: "included with Docker Desktop",
        Platform.WINDOWS: "included with Docker Desktop",
    },
    "podman": {
        Platform.LINUX: "sudo apt install podman",
        Platform.MACOS: "brew install podman",
        Platform.WINDOWS: "winget install --id RedHat.Podman",
    },
    "kubectl": {
        Platform.LINUX: "sudo apt install kubectl  (or: curl -LO https://dl.k8s.io/release/stable.txt)",
        Platform.MACOS: "brew install kubectl",
        Platform.WINDOWS: "winget install --id Kubernetes.kubectl",
    },
    "mysql": {
        Platform.TERMUX: "pkg install mariadb",
        Platform.LINUX: "sudo apt install mysql-client",
        Platform.MACOS: "brew install mysql-client",
        Platform.WINDOWS: "winget install --id Oracle.MySQL",
    },
    "psql": {
        Platform.TERMUX: "pkg install postgresql",
        Platform.LINUX: "sudo apt install postgresql-client",
        Platform.MACOS: "brew install postgresql",
        Platform.WINDOWS: "winget install --id PostgreSQL.PostgreSQL",
    },
    "redis-cli": {
        Platform.TERMUX: "pkg install redis",
        Platform.LINUX: "sudo apt install redis-tools",
        Platform.MACOS: "brew install redis",
        Platform.WINDOWS: "winget install --id Redis.Redis",
    },
    "sqlite3": {
        Platform.TERMUX: "pkg install sqlite",
        Platform.LINUX: "sudo apt install sqlite3",
        Platform.MACOS: "brew install sqlite",
        Platform.WINDOWS: "winget install --id SQLite.SQLite",
    },
    "mongosh": {
        Platform.LINUX: "sudo apt install mongodb-mongosh",
        Platform.MACOS: "brew install mongosh",
        Platform.WINDOWS: "winget install --id MongoDB.Shell",
    },
    "make": {
        Platform.TERMUX: "pkg install make",
        Platform.LINUX: "sudo apt install make",
        Platform.MACOS: "xcode-select --install",
        Platform.WINDOWS: "winget install --id GnuWin32.Make",
    },
    "cmake": {
        Platform.TERMUX: "pkg install cmake",
        Platform.LINUX: "sudo apt install cmake",
        Platform.MACOS: "brew install cmake",
        Platform.WINDOWS: "winget install --id Kitware.CMake",
    },
    "gcc": {
        Platform.TERMUX: "pkg install clang  (Termux ships clang as the C toolchain)",
        Platform.LINUX: "sudo apt install build-essential",
        Platform.MACOS: "xcode-select --install",
        Platform.WINDOWS: "winget install --id MSYS2.MSYS2  (then: pacman -S gcc)",
    },
    "clang": {
        Platform.TERMUX: "pkg install clang",
        Platform.LINUX: "sudo apt install clang",
        Platform.MACOS: "xcode-select --install",
        Platform.WINDOWS: "winget install --id LLVM.LLVM",
    },
    "curl": {
        Platform.TERMUX: "pkg install curl",
        Platform.LINUX: "sudo apt install curl",
        Platform.MACOS: "brew install curl",
        Platform.WINDOWS: "winget install --id cURL.cURL",
    },
    "wget": {
        Platform.TERMUX: "pkg install wget",
        Platform.LINUX: "sudo apt install wget",
        Platform.MACOS: "brew install wget",
        Platform.WINDOWS: "winget install --id GNU.Wget2",
    },
    "ssh": {
        Platform.TERMUX: "pkg install openssh",
        Platform.LINUX: "sudo apt install openssh-client",
        Platform.MACOS: "included with macOS",
        Platform.WINDOWS: "winget install --id Microsoft.OpenSSH.Beta",
    },
    "ffmpeg": {
        Platform.TERMUX: "pkg install ffmpeg",
        Platform.LINUX: "sudo apt install ffmpeg",
        Platform.MACOS: "brew install ffmpeg",
        Platform.WINDOWS: "winget install --id Gyan.FFmpeg",
    },
    "jq": {
        Platform.TERMUX: "pkg install jq",
        Platform.LINUX: "sudo apt install jq",
        Platform.MACOS: "brew install jq",
        Platform.WINDOWS: "winget install --id jqlang.jq",
    },
}


def get_install_hint(tool_key: str, platform: Platform) -> str | None:
    tool_hints = INSTALL_HINTS.get(tool_key)
    if not tool_hints:
        return None
    return tool_hints.get(platform)


# ---------------------------------------------------------------------------
# Machine-runnable install commands, used by --autoinstall / install().
# Only the subset below can be run unattended; anything not listed here
# (or mapped to None for a given platform) is "manual only" — devchecker will
# report it and point at the human-readable hint above instead of guessing.
# Commands that need a shell pipeline are given as a single string and run
# with shell=True; everything else is a plain argv list (no shell).
# ---------------------------------------------------------------------------
AUTO_INSTALL_COMMANDS: dict[str, dict[Platform, list[str] | str | None]] = {
    "git": {
        Platform.TERMUX: ["pkg", "install", "-y", "git"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "git"],
        Platform.MACOS: ["brew", "install", "git"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Git.Git"],
    },
    "gh": {
        Platform.TERMUX: ["pkg", "install", "-y", "gh"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "gh"],
        Platform.MACOS: ["brew", "install", "gh"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "GitHub.cli"],
    },
    "python": {
        Platform.TERMUX: ["pkg", "install", "-y", "python"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "python3"],
        Platform.MACOS: ["brew", "install", "python"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Python.Python.3.12"],
    },
    "nodejs": {
        Platform.TERMUX: ["pkg", "install", "-y", "nodejs"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "nodejs"],
        Platform.MACOS: ["brew", "install", "node"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "OpenJS.NodeJS"],
    },
    "php": {
        Platform.TERMUX: ["pkg", "install", "-y", "php"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "php"],
        Platform.MACOS: ["brew", "install", "php"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "PHP.PHP"],
    },
    "composer": {
        Platform.TERMUX: ["pkg", "install", "-y", "composer"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "composer"],
        Platform.MACOS: ["brew", "install", "composer"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Composer.Composer"],
    },
    "ruby": {
        Platform.TERMUX: ["pkg", "install", "-y", "ruby"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "ruby-full"],
        Platform.MACOS: ["brew", "install", "ruby"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "RubyInstallerTeam.Ruby"],
    },
    "go": {
        Platform.TERMUX: ["pkg", "install", "-y", "golang"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "golang-go"],
        Platform.MACOS: ["brew", "install", "go"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "GoLang.Go"],
    },
    "rust": {
        Platform.TERMUX: ["pkg", "install", "-y", "rust"],
        Platform.LINUX: "curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y",
        Platform.MACOS: ["brew", "install", "rust"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Rustlang.Rustup"],
    },
    "java": {
        Platform.TERMUX: ["pkg", "install", "-y", "openjdk-17"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "default-jdk"],
        Platform.MACOS: ["brew", "install", "openjdk"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Microsoft.OpenJDK.17"],
    },
    "perl": {
        Platform.TERMUX: ["pkg", "install", "-y", "perl"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "perl"],
    },
    "yarn": {
        Platform.TERMUX: ["npm", "install", "-g", "yarn"],
        Platform.LINUX: ["npm", "install", "-g", "yarn"],
        Platform.MACOS: ["brew", "install", "yarn"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Yarn.Yarn"],
    },
    "pnpm": {
        Platform.TERMUX: ["npm", "install", "-g", "pnpm"],
        Platform.LINUX: ["npm", "install", "-g", "pnpm"],
        Platform.MACOS: ["brew", "install", "pnpm"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "pnpm.pnpm"],
    },
    "docker": {
        Platform.LINUX: "curl -fsSL https://get.docker.com | sh",
        Platform.MACOS: ["brew", "install", "--cask", "docker"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Docker.DockerDesktop"],
    },
    "docker-compose": {
        Platform.LINUX: ["sudo", "apt", "install", "-y", "docker-compose-plugin"],
    },
    "podman": {
        Platform.LINUX: ["sudo", "apt", "install", "-y", "podman"],
        Platform.MACOS: ["brew", "install", "podman"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "RedHat.Podman"],
    },
    "kubectl": {
        Platform.LINUX: ["sudo", "apt", "install", "-y", "kubectl"],
        Platform.MACOS: ["brew", "install", "kubectl"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Kubernetes.kubectl"],
    },
    "mysql": {
        Platform.TERMUX: ["pkg", "install", "-y", "mariadb"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "mysql-client"],
        Platform.MACOS: ["brew", "install", "mysql-client"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Oracle.MySQL"],
    },
    "psql": {
        Platform.TERMUX: ["pkg", "install", "-y", "postgresql"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "postgresql-client"],
        Platform.MACOS: ["brew", "install", "postgresql"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "PostgreSQL.PostgreSQL"],
    },
    "redis-cli": {
        Platform.TERMUX: ["pkg", "install", "-y", "redis"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "redis-tools"],
        Platform.MACOS: ["brew", "install", "redis"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Redis.Redis"],
    },
    "sqlite3": {
        Platform.TERMUX: ["pkg", "install", "-y", "sqlite"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "sqlite3"],
        Platform.MACOS: ["brew", "install", "sqlite"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "SQLite.SQLite"],
    },
    "mongosh": {
        Platform.LINUX: ["sudo", "apt", "install", "-y", "mongodb-mongosh"],
        Platform.MACOS: ["brew", "install", "mongosh"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "MongoDB.Shell"],
    },
    "make": {
        Platform.TERMUX: ["pkg", "install", "-y", "make"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "make"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "GnuWin32.Make"],
    },
    "cmake": {
        Platform.TERMUX: ["pkg", "install", "-y", "cmake"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "cmake"],
        Platform.MACOS: ["brew", "install", "cmake"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Kitware.CMake"],
    },
    "gcc": {
        Platform.TERMUX: ["pkg", "install", "-y", "clang"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "build-essential"],
    },
    "clang": {
        Platform.TERMUX: ["pkg", "install", "-y", "clang"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "clang"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "LLVM.LLVM"],
    },
    "curl": {
        Platform.TERMUX: ["pkg", "install", "-y", "curl"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "curl"],
        Platform.MACOS: ["brew", "install", "curl"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "cURL.cURL"],
    },
    "wget": {
        Platform.TERMUX: ["pkg", "install", "-y", "wget"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "wget"],
        Platform.MACOS: ["brew", "install", "wget"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "GNU.Wget2"],
    },
    "ssh": {
        Platform.TERMUX: ["pkg", "install", "-y", "openssh"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "openssh-client"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Microsoft.OpenSSH.Beta"],
    },
    "ffmpeg": {
        Platform.TERMUX: ["pkg", "install", "-y", "ffmpeg"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "ffmpeg"],
        Platform.MACOS: ["brew", "install", "ffmpeg"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "Gyan.FFmpeg"],
    },
    "jq": {
        Platform.TERMUX: ["pkg", "install", "-y", "jq"],
        Platform.LINUX: ["sudo", "apt", "install", "-y", "jq"],
        Platform.MACOS: ["brew", "install", "jq"],
        Platform.WINDOWS: ["winget", "install", "-e", "--id", "jqlang.jq"],
    },
    # Bundled with a parent runtime — installing the parent is the right fix,
    # so these are intentionally left out of AUTO_INSTALL_COMMANDS entirely:
    # npm (-> nodejs), pip (-> python), gem (-> ruby), cargo (-> rust).
}


def get_install_command(tool_key: str, platform: Platform) -> list[str] | str | None:
    """Returns an argv list (run without a shell) or a shell-pipeline string
    (run with shell=True), or None if there's no unattended install path —
    in which case callers should fall back to get_install_hint()."""
    per_platform = AUTO_INSTALL_COMMANDS.get(tool_key)
    if not per_platform:
        return None
    return per_platform.get(platform)
