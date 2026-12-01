# Samples

| File | Use |
| --- | --- |
| `demo-apartment.json` | Fallback floorplan (metres). Edit walls / rooms / furniture, then `python -m pipeline stage1 --json samples/demo-apartment.json`. |
| *(your)* `floorplan.jpg` | When Blueprint3D checkpoints exist: `python -m pipeline stage1 --input samples/floorplan.jpg`. |

## Add a desk/chair in the fallback path

Append an object under `furniture`:

```json
{ "kind": "desk", "x": 3.0, "z": 2.0, "w": 1.2, "d": 0.6, "h": 0.75 }
```

Re-run stage1 and open the tour — the new box appears in 3D. For real catalog furniture and natural-language placement, use **Stage 2 (Pascal MCP)** with `prompts/02_place_furniture.md`.
