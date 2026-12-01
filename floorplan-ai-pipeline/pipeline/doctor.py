"""Environment checks for the floorplan pipeline."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

from . import paths


def _ok(msg: str) -> None:
    print(f"  ✓ {msg}")


def _warn(msg: str) -> None:
    print(f"  ! {msg}")


def _fail(msg: str) -> None:
    print(f"  ✗ {msg}")


def check() -> int:
    print("floorplan-ai-pipeline doctor")
    print(f"root: {paths.root()}")
    errors = 0

    # Python
    print("\n[Python]")
    _ok(f"{sys.version.split()[0]} ({sys.executable})")

    # Node
    print("\n[Node]")
    node = shutil.which("node")
    npm = shutil.which("npm")
    npx = shutil.which("npx")
    if node:
        ver = subprocess.check_output([node, "-v"], text=True).strip()
        _ok(f"node {ver}")
    else:
        _fail("node not found (needed for Pascal CLI / tour tooling)")
        errors += 1
    if npm:
        _ok(f"npm at {npm}")
    else:
        _warn("npm not found")
    if npx:
        _ok(f"npx at {npx}")
    else:
        _warn("npx not found")

    # Blueprint3D vendor
    print("\n[Blueprint3D]")
    bp = paths.vendor("Blueprint3D")
    if (bp / "ForgeFloor" / "extruder.py").exists():
        _ok(f"cloned at {bp}")
        split_ck = bp / "SplitFloor" / "checkpoints"
        sema_ck = bp / "SemaFloor" / "checkpoints"
        if split_ck.exists() and sema_ck.exists() and any(split_ck.iterdir()) and any(
            sema_ck.iterdir()
        ):
            _ok("neural checkpoints present — auto inference available")
        else:
            _warn(
                "checkpoints missing — stage1 will use JSON fallback "
                "(upstream Blueprint3D does not publish weights yet)"
            )
    else:
        _warn("not cloned — run: scripts/setup.sh (or setup.ps1 on Windows)")

    # MengTo skills
    print("\n[MengTo 3d-virtual-tour]")
    skill = paths.vendor(
        "Skills", "agent-skills", "3d", "3d-virtual-tour", "SKILL.md"
    )
    if skill.exists():
        _ok(f"skill at {skill}")
    else:
        _warn("not cloned — run setup; tour scaffold still works without it")

    # Sample / fallback
    print("\n[Samples]")
    demo = paths.samples("demo-apartment.json")
    if demo.exists():
        _ok(f"demo floorplan JSON: {demo.name}")
    else:
        _fail("samples/demo-apartment.json missing")
        errors += 1

    # Tour
    print("\n[Tour]")
    if (paths.tour("index.html")).exists():
        _ok("tour/index.html present")
    else:
        _fail("tour/index.html missing")
        errors += 1

    # Outputs
    print("\n[Outputs]")
    out = paths.outputs()
    out.mkdir(parents=True, exist_ok=True)
    _ok(f"outputs dir: {out}")

    # Optional CUDA
    print("\n[GPU]")
    try:
        import torch  # type: ignore

        if torch.cuda.is_available():
            _ok(f"CUDA available: {torch.cuda.get_device_name(0)}")
        else:
            _warn("PyTorch present but CUDA not available (CPU inference OK, slower)")
    except ImportError:
        _warn("torch not installed (only needed for Blueprint3D neural path)")

    print("\n[Windows local path]")
    print("  Intended after pull: D:\\workspace\\floorplan-ai-pipeline")
    print("  (Cloud agent writes to this git repo; sync locally via git pull.)")

    print()
    if errors:
        print(f"doctor finished with {errors} error(s)")
        return 1
    print("doctor finished — ready for stage1 fallback / tour demo")
    return 0


if __name__ == "__main__":
    raise SystemExit(check())
