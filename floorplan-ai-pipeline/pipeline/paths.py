"""Resolve project-relative paths."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def root() -> Path:
    return ROOT


def vendor(*parts: str) -> Path:
    return ROOT.joinpath("vendor", *parts)


def outputs(*parts: str) -> Path:
    return ROOT.joinpath("outputs", *parts)


def samples(*parts: str) -> Path:
    return ROOT.joinpath("samples", *parts)


def tour(*parts: str) -> Path:
    return ROOT.joinpath("tour", *parts)


def prompts(*parts: str) -> Path:
    return ROOT.joinpath("prompts", *parts)


def config_file() -> Path:
    return ROOT / "config" / "pipeline.yaml"
