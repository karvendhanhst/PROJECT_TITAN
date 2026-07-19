"""
===========================================================
Project Titan - Configuration
===========================================================

Author  : Project Titan

Purpose
-------
Centralized application configuration.

This module provides immutable project settings and
directory paths used throughout Titan.

Responsibilities
----------------
- Project metadata
- Directory paths
- Global configuration

This module must NOT contain business logic.
===========================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


# ==========================================================
# Project Paths
# ==========================================================


@dataclass(frozen=True, slots=True)
class ProjectPaths:
    """
    Centralized project directory structure.
    """

    root: Path
    data: Path
    raw_data: Path
    processed_data: Path
    cache: Path
    reports: Path
    logs: Path
    docs: Path
    templates: Path
    tests: Path


# ==========================================================
# Settings
# ==========================================================


@dataclass(frozen=True, slots=True)
class Settings:
    """
    Global application settings.
    """

    app_name: str
    version: str
    debug: bool
    default_currency: str
    paths: ProjectPaths


# ==========================================================
# Build Configuration
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

PATHS = ProjectPaths(
    root=PROJECT_ROOT,
    data=PROJECT_ROOT / "data",
    raw_data=PROJECT_ROOT / "data" / "raw",
    processed_data=PROJECT_ROOT / "data" / "processed",
    cache=PROJECT_ROOT / "data" / "cache",
    reports=PROJECT_ROOT / "reports",
    logs=PROJECT_ROOT / "logs",
    docs=PROJECT_ROOT / "docs",
    templates=PROJECT_ROOT / "templates",
    tests=PROJECT_ROOT / "tests",
)

settings = Settings(
    app_name="Project Titan",
    version="1.0.0",
    debug=False,
    default_currency="INR",
    paths=PATHS,
)