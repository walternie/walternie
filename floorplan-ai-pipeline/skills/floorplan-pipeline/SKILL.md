---
name: floorplan-pipeline
description: Run the article-style floorplan → 3D structure → Pascal furniture edit → Three.js virtual tour pipeline in floorplan-ai-pipeline. Use when the user asks to convert a floor plan, place furniture with Pascal MCP, or open the local tour.
---

# Floorplan AI Pipeline

Project root: `floorplan-ai-pipeline/` (local Windows: `D:\workspace\floorplan-ai-pipeline`).

Related memory (whole-home / 14-2-902 cloud clone): `house-renovation-agent/` — read `AGENTS.md` and `memory/profile.md` before changing renovation decisions. Day-to-day greybox visualization is **room-canvas**, not this tour.

## Stages

1. **Structure** — `python -m pipeline stage1`
   - With Blueprint3D checkpoints: pass a floorplan image.
   - Without checkpoints (default today): JSON fallback `samples/demo-apartment.json`.
2. **Edit** — start Pascal (`npx @pascal-app/cli editor`), connect MCP, use `prompts/01_rebuild_walls.md` and `prompts/02_place_furniture.md`. Prefer `furniture-fit` for clearance.
3. **Tour** — `python -m pipeline tour`, or regenerate from `vendor/Skills/.../3d-virtual-tour/SKILL.md` using `prompts/03_generate_tour.md`.

## Commands

```bash
cd floorplan-ai-pipeline
python -m pipeline doctor
bash scripts/setup.sh          # or scripts/setup.ps1 on Windows
python -m pipeline run
python -m pipeline tour
```

## Adding a desk/chair

- **Fallback demo:** edit `samples/demo-apartment.json` → `furniture` → re-run stage1 → tour.
- **Article path:** Pascal MCP natural language (see prompts/02). Not primarily drag-from-catalog.
