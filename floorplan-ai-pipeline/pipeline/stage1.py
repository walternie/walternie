"""Stage 1: floor plan image → 3D structure (Blueprint3D or JSON fallback)."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from . import paths
from .json_extrude import load_and_extrude


def blueprint3d_ready() -> bool:
    bp = paths.vendor("Blueprint3D")
    if not (bp / "ForgeFloor" / "extruder.py").exists():
        return False
    split_ck = bp / "SplitFloor" / "checkpoints"
    sema_ck = bp / "SemaFloor" / "checkpoints"
    return (
        split_ck.is_dir()
        and sema_ck.is_dir()
        and any(split_ck.iterdir())
        and any(sema_ck.iterdir())
    )


def run_blueprint3d(image: Path, output_dir: Path) -> dict:
    bp = paths.vendor("Blueprint3D")
    extruder = bp / "ForgeFloor" / "extruder.py"
    output_dir.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable,
        str(extruder),
        "--input",
        str(image.resolve()),
        "--auto",
        "--output_dir",
        str(output_dir.resolve()),
    ]
    print("Running Blueprint3D:", " ".join(cmd))
    result = subprocess.run(cmd, cwd=str(bp))
    if result.returncode != 0:
        raise RuntimeError(f"Blueprint3D exited with code {result.returncode}")

    # Collect likely OBJ outputs
    objs = list(output_dir.rglob("*.obj"))
    manifest = {
        "mode": "blueprint3d",
        "image": str(image),
        "output_dir": str(output_dir),
        "objs": [str(p) for p in objs],
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    return manifest


def run_fallback(json_path: Path, output_dir: Path) -> dict:
    print(f"Using JSON fallback extrude: {json_path}")
    return load_and_extrude(json_path, output_dir)


def publish_to_tour(stage1_dir: Path) -> Path:
    """Copy scene.obj/mtl/rooms.json into tour/models for the local viewer."""
    dest = paths.tour("models")
    dest.mkdir(parents=True, exist_ok=True)

    obj = stage1_dir / "scene.obj"
    if not obj.exists():
        # Blueprint3D may name files differently — take first OBJ
        found = list(stage1_dir.rglob("*.obj"))
        if not found:
            raise FileNotFoundError(f"No OBJ in {stage1_dir}")
        obj = found[0]
        shutil.copy2(obj, dest / "scene.obj")
    else:
        shutil.copy2(obj, dest / "scene.obj")

    mtl = stage1_dir / "scene.mtl"
    if mtl.exists():
        shutil.copy2(mtl, dest / "scene.mtl")

    rooms = stage1_dir / "rooms.json"
    if rooms.exists():
        shutil.copy2(rooms, dest / "rooms.json")
    else:
        # Minimal rooms file so tour still boots
        (dest / "rooms.json").write_text(
            json.dumps(
                {
                    "rooms": [
                        {
                            "id": "overview",
                            "label": "总览",
                            "position": [6, 4, 10],
                            "lookAt": [5, 1.2, 4],
                        }
                    ]
                },
                indent=2,
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

    print(f"Published model to {dest / 'scene.obj'}")
    return dest / "scene.obj"


def run(
    input_path: Path | None = None,
    force_fallback: bool = False,
    job_name: str = "latest",
) -> dict:
    out = paths.outputs(job_name, "stage1")
    out.mkdir(parents=True, exist_ok=True)

    if input_path is None:
        input_path = paths.samples("demo-apartment.json")

    input_path = Path(input_path)
    suffix = input_path.suffix.lower()

    if force_fallback or suffix == ".json" or not blueprint3d_ready():
        if suffix in {".jpg", ".jpeg", ".png", ".webp", ".bmp"} and not force_fallback:
            print(
                "Blueprint3D checkpoints missing — cannot auto-infer from image.\n"
                "Falling back to samples/demo-apartment.json. "
                "Place trained weights under vendor/Blueprint3D/*/checkpoints/ "
                "or pass --json for a custom floorplan spec."
            )
            input_path = paths.samples("demo-apartment.json")
        manifest = run_fallback(input_path, out)
    else:
        manifest = run_blueprint3d(input_path, out)

    publish_to_tour(out)
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Stage 1: floor plan → 3D OBJ")
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Floor plan image OR demo JSON (default: samples/demo-apartment.json)",
    )
    parser.add_argument(
        "--json",
        dest="json_path",
        type=Path,
        default=None,
        help="Force JSON fallback floorplan spec",
    )
    parser.add_argument("--job", default="latest", help="outputs/<job>/stage1")
    parser.add_argument(
        "--force-fallback",
        action="store_true",
        help="Skip Blueprint3D even if checkpoints exist",
    )
    args = parser.parse_args(argv)

    src = args.json_path or args.input
    force = args.force_fallback or args.json_path is not None
    run(input_path=src, force_fallback=force, job_name=args.job)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
