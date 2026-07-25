"""Platform detection: Linux, Windows, macOS, and Termux (Android)."""

from __future__ import annotations

import os
import platform
import shutil
from dataclasses import dataclass
from enum import Enum


class Platform(str, Enum):
    TERMUX = "termux"
    LINUX = "linux"
    WINDOWS = "windows"
    MACOS = "macos"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class SystemInfo:
    platform: Platform
    os_name: str
    os_version: str
    python_version: str
    architecture: str
    shell: str | None


def _is_termux() -> bool:
    """Termux sets $PREFIX to a path containing com.termux and $TERMUX_VERSION."""
    if os.environ.get("TERMUX_VERSION"):
        return True
    prefix = os.environ.get("PREFIX", "")
    return "com.termux" in prefix


def detect_platform() -> Platform:
    if _is_termux():
        return Platform.TERMUX

    system = platform.system().lower()
    if system == "linux":
        return Platform.LINUX
    if system == "windows":
        return Platform.WINDOWS
    if system == "darwin":
        return Platform.MACOS
    return Platform.UNKNOWN


def get_system_info() -> SystemInfo:
    return SystemInfo(
        platform=detect_platform(),
        os_name=platform.system(),
        os_version=platform.release(),
        python_version=platform.python_version(),
        architecture=platform.machine(),
        shell=os.environ.get("SHELL") or os.environ.get("COMSPEC"),
    )


def which(executable: str) -> str | None:
    """Thin wrapper around shutil.which kept here so checker/installers
    only depend on this module for OS interaction."""
    return shutil.which(executable)
