"""CLI entry: python -m pipeline <command>"""

from __future__ import annotations

import argparse
import http.server
import socketserver
import sys
import webbrowser
from functools import partial
from pathlib import Path

from . import doctor, paths, stage1


def cmd_doctor(_: argparse.Namespace) -> int:
    return doctor.check()


def cmd_stage1(args: argparse.Namespace) -> int:
    return stage1.main(
        [
            *(["--input", str(args.input)] if args.input else []),
            *(["--json", str(args.json)] if args.json else []),
            "--job",
            args.job,
            *(["--force-fallback"] if args.force_fallback else []),
        ]
    )


def cmd_tour(args: argparse.Namespace) -> int:
    # Ensure a model exists
    model = paths.tour("models", "scene.obj")
    if not model.exists():
        print("No tour/models/scene.obj — running stage1 fallback first…")
        stage1.run(force_fallback=True, job_name=args.job)

    tour_root = paths.tour()
    port = args.port
    handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(tour_root))
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", port), handler) as httpd:
        url = f"http://127.0.0.1:{port}/index.html"
        print(f"Tour server: {url}")
        print("Ctrl+C to stop")
        if not args.no_open:
            try:
                webbrowser.open(url)
            except Exception:
                pass
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped")
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    """Run stage1 then print stage2/3 next steps (Pascal is agent-interactive)."""
    rc = stage1.main(
        [
            *(["--input", str(args.input)] if args.input else []),
            *(["--json", str(args.json)] if args.json else []),
            "--job",
            args.job,
            *(["--force-fallback"] if args.force_fallback else []),
        ]
    )
    if rc != 0:
        return rc

    print(
        """
═══════════════════════════════════════════════════
 Stage 1 done. Next (article pipeline stages 2–3):
───────────────────────────────────────────────────
 2) Pascal Editor + MCP (talk to place desk/chair):
    npx --yes @pascal-app/cli editor
    # then in Cursor/Claude Code, open prompts/01_rebuild_walls.md
    # and prompts/02_place_furniture.md

 3) Virtual tour (local Three.js scaffold):
    python -m pipeline tour
    # Or ask an agent to rebuild from:
    # vendor/Skills/agent-skills/3d/3d-virtual-tour/SKILL.md
═══════════════════════════════════════════════════
"""
    )
    if args.serve_tour:
        return cmd_tour(args)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="pipeline",
        description="Floorplan → 3D → Pascal → virtual tour (article pipeline)",
    )
    sub = p.add_subparsers(dest="command", required=True)

    d = sub.add_parser("doctor", help="Check local environment")
    d.set_defaults(func=cmd_doctor)

    s1 = sub.add_parser("stage1", help="Floor plan → OBJ")
    s1.add_argument("--input", type=Path, default=None)
    s1.add_argument("--json", type=Path, default=None)
    s1.add_argument("--job", default="latest")
    s1.add_argument("--force-fallback", action="store_true")
    s1.set_defaults(func=cmd_stage1)

    t = sub.add_parser("tour", help="Serve tour/index.html")
    t.add_argument("--port", type=int, default=5180)
    t.add_argument("--job", default="latest")
    t.add_argument("--no-open", action="store_true")
    t.set_defaults(func=cmd_tour)

    r = sub.add_parser("run", help="Stage1 + print Pascal/tour next steps")
    r.add_argument("--input", type=Path, default=None)
    r.add_argument("--json", type=Path, default=None)
    r.add_argument("--job", default="latest")
    r.add_argument("--force-fallback", action="store_true")
    r.add_argument("--serve-tour", action="store_true")
    r.add_argument("--port", type=int, default=5180)
    r.add_argument("--no-open", action="store_true")
    r.set_defaults(func=cmd_run)

    return p


def main(argv: list[str] | None = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
