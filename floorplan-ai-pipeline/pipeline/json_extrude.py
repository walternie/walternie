"""Fallback: extrude a JSON floor-plan spec into a simple OBJ + rooms manifest.

Use when Blueprint3D neural checkpoints are unavailable. Coordinates are metres
on the floor plane (x, z); y is up.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class Wall:
    x0: float
    z0: float
    x1: float
    z1: float
    height: float
    thickness: float


def _wall_mesh(wall: Wall, start_vid: int) -> tuple[list[str], list[str], int]:
    """Build a box along the wall segment. Returns (v lines, f lines, next vid)."""
    import math

    dx = wall.x1 - wall.x0
    dz = wall.z1 - wall.z0
    length = math.hypot(dx, dz)
    if length < 1e-6:
        return [], [], start_vid

    ux, uz = dx / length, dz / length
    # perpendicular in XZ
    px, pz = -uz, ux
    half = wall.thickness * 0.5
    h = wall.height

    # 8 corners: bottom 0-3, top 4-7
    corners = []
    for y in (0.0, h):
        for sx, sz in (
            (wall.x0 + px * half, wall.z0 + pz * half),
            (wall.x0 - px * half, wall.z0 - pz * half),
            (wall.x1 - px * half, wall.z1 - pz * half),
            (wall.x1 + px * half, wall.z1 + pz * half),
        ):
            corners.append((sx, y, sz))

    v_lines = [f"v {x:.4f} {y:.4f} {z:.4f}" for x, y, z in corners]
    # Faces (1-based OBJ indices)
    b = start_vid
    faces = [
        (b, b + 1, b + 2, b + 3),  # bottom
        (b + 4, b + 7, b + 6, b + 5),  # top
        (b, b + 3, b + 7, b + 4),  # side
        (b + 1, b + 5, b + 6, b + 2),  # side
        (b, b + 4, b + 5, b + 1),  # end
        (b + 3, b + 2, b + 6, b + 7),  # end
    ]
    f_lines = [f"f {a} {b_} {c} {d}" for a, b_, c, d in faces]
    return v_lines, f_lines, start_vid + 8


def _slab_mesh(
    x0: float, z0: float, x1: float, z1: float, y: float, start_vid: int
) -> tuple[list[str], list[str], int]:
    corners = [
        (x0, y, z0),
        (x1, y, z0),
        (x1, y, z1),
        (x0, y, z1),
    ]
    v_lines = [f"v {x:.4f} {y:.4f} {z:.4f}" for x, y, z in corners]
    b = start_vid
    f_lines = [f"f {b} {b + 1} {b + 2} {b + 3}"]
    return v_lines, f_lines, start_vid + 4


def _furniture_box(
    cx: float,
    cz: float,
    w: float,
    d: float,
    h: float,
    start_vid: int,
    y0: float = 0.0,
) -> tuple[list[str], list[str], int]:
    x0, x1 = cx - w / 2, cx + w / 2
    z0, z1 = cz - d / 2, cz + d / 2
    corners = []
    for y in (y0, y0 + h):
        for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1)):
            corners.append((x, y, z))
    v_lines = [f"v {x:.4f} {y:.4f} {z:.4f}" for x, y, z in corners]
    b = start_vid
    faces = [
        (b, b + 1, b + 2, b + 3),
        (b + 4, b + 7, b + 6, b + 5),
        (b, b + 3, b + 7, b + 4),
        (b + 1, b + 5, b + 6, b + 2),
        (b, b + 4, b + 5, b + 1),
        (b + 3, b + 2, b + 6, b + 7),
    ]
    f_lines = [f"f {a} {b_} {c} {d}" for a, b_, c, d in faces]
    return v_lines, f_lines, start_vid + 8


def extrude_floorplan(
    spec: dict[str, Any],
    output_dir: Path,
    wall_height: float | None = None,
    wall_thickness: float | None = None,
) -> dict[str, Any]:
    """Write scene.obj, scene.mtl, rooms.json under output_dir."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    meta = spec.get("meta", {})
    height = float(wall_height or meta.get("wall_height_m", 2.8))
    thickness = float(wall_thickness or meta.get("wall_thickness_m", 0.12))

    v_all: list[str] = ["# floorplan-ai-pipeline fallback OBJ", "mtllib scene.mtl"]
    f_all: list[str] = []
    vid = 1

    # Floor slab from bounds
    bounds = spec.get("bounds", {})
    x0 = float(bounds.get("x0", 0))
    z0 = float(bounds.get("z0", 0))
    x1 = float(bounds.get("x1", 10))
    z1 = float(bounds.get("z1", 8))

    v_all.append("o Floor")
    v_all.append("usemtl Floor")
    vs, fs, vid = _slab_mesh(x0, z0, x1, z1, 0.0, vid)
    v_all.extend(vs)
    f_all.extend(fs)

    # Walls
    for i, w in enumerate(spec.get("walls", [])):
        wall = Wall(
            x0=float(w["x0"]),
            z0=float(w["z0"]),
            x1=float(w["x1"]),
            z1=float(w["z1"]),
            height=float(w.get("height", height)),
            thickness=float(w.get("thickness", thickness)),
        )
        v_all.append(f"o Wall_{i + 1}")
        v_all.append("usemtl Wall")
        vs, fs, vid = _wall_mesh(wall, vid)
        v_all.extend(vs)
        f_all.extend(fs)

    # Simple furniture placeholders (desk/chair boxes) — proves "add item & see it"
    for i, item in enumerate(spec.get("furniture", [])):
        kind = item.get("kind", "box")
        cx, cz = float(item["x"]), float(item["z"])
        w, d, h = float(item["w"]), float(item["d"]), float(item["h"])
        v_all.append(f"o {kind}_{i + 1}")
        v_all.append(f"usemtl Furniture_{kind}")
        vs, fs, vid = _furniture_box(cx, cz, w, d, h, vid)
        v_all.extend(vs)
        f_all.extend(fs)

    obj_path = output_dir / "scene.obj"
    obj_path.write_text("\n".join(v_all + [""] + f_all) + "\n", encoding="utf-8")

    mtl_path = output_dir / "scene.mtl"
    mtl_path.write_text(
        "\n".join(
            [
                "newmtl Floor",
                "Kd 0.85 0.84 0.80",
                "",
                "newmtl Wall",
                "Kd 0.92 0.91 0.88",
                "",
                "newmtl Furniture_desk",
                "Kd 0.55 0.40 0.28",
                "",
                "newmtl Furniture_chair",
                "Kd 0.25 0.28 0.32",
                "",
                "newmtl Furniture_sofa",
                "Kd 0.35 0.42 0.48",
                "",
                "newmtl Furniture_table",
                "Kd 0.60 0.45 0.30",
                "",
                "newmtl Furniture_box",
                "Kd 0.50 0.50 0.50",
                "",
                "newmtl Furniture_bed",
                "Kd 0.72 0.68 0.62",
                "",
            ]
        ),
        encoding="utf-8",
    )

    rooms = []
    for room in spec.get("rooms", []):
        rooms.append(
            {
                "id": room["id"],
                "label": room.get("label", room["id"]),
                "position": room.get("position", [0, 1.6, 0]),
                "lookAt": room.get("lookAt", [0, 1.2, 0]),
            }
        )

    rooms_path = output_dir / "rooms.json"
    meta_out = {
        "rooms": rooms,
        "bounds": bounds,
        "source": "json_extrude",
        "banner": meta.get("banner"),
        "name": meta.get("name"),
    }
    rooms_path.write_text(
        json.dumps(meta_out, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    # Copy sidecar for tour
    manifest = {
        "obj": str(obj_path),
        "mtl": str(mtl_path),
        "rooms": str(rooms_path),
        "mode": "json_extrude",
        "wall_height_m": height,
        "wall_thickness_m": thickness,
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    return manifest


def load_and_extrude(json_path: Path, output_dir: Path, **kwargs: Any) -> dict[str, Any]:
    spec = json.loads(Path(json_path).read_text(encoding="utf-8"))
    return extrude_floorplan(spec, output_dir, **kwargs)
