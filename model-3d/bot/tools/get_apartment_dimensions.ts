import { defineTool } from "@grok/agent-sdk/tools";
import * as z from "zod/v4";

// Measured metres from apartment 14-2-902. X is east, Z is south, north is up.
// Rectangles use the bounding box. 次卧 is one L polygon; area is the shoelace
// of those vertices, then rounded to 2 decimal places like the plan labels.
type Vertex = readonly [number, number];

type MeasuredRoom = {
  id: string;
  name: string;
  kind: string;
  x: number;
  z: number;
  width: number;
  depth: number;
  height: number;
  polygon?: readonly Vertex[];
};

type ExportedRoom = {
  id: string;
  name: string;
  kind: string;
  height: number;
  x: number;
  z: number;
  width: number;
  depth: number;
  areaM2: number;
  polygon?: Vertex[];
};

type DimensionExport = {
  apartment: "14-2-902";
  units: "m";
  axes: { x: "east"; z: "south"; north: "up" };
  note: string;
  rooms: ExportedRoom[];
};

const ROOMS: readonly MeasuredRoom[] = [
  {
    id: "kitchen",
    name: "厨房",
    kind: "empty",
    x: 3.253,
    z: 0,
    width: 3.523,
    depth: 1.703,
    height: 2.4,
  },
  {
    id: "bath",
    name: "卫生间",
    kind: "empty",
    x: 0,
    z: 1.163,
    width: 3.253,
    depth: 1.876,
    height: 2.4,
  },
  {
    id: "entry",
    name: "入户",
    kind: "empty",
    x: 6.776,
    z: 1.703,
    width: 1.79,
    depth: 1.418,
    height: 2.4,
  },
  {
    id: "master",
    name: "主卧",
    kind: "sleep",
    x: 0,
    z: 3.039,
    width: 3.253,
    depth: 4.212,
    height: 2.4,
  },
  {
    id: "living",
    name: "客餐厅",
    kind: "lounge",
    x: 3.253,
    z: 1.703,
    width: 3.523,
    depth: 5.548,
    height: 2.4,
  },
  {
    id: "bed",
    name: "次卧",
    kind: "sleep",
    x: 6.776,
    z: 3.121,
    width: 2.902,
    depth: 4.13,
    height: 2.4,
    polygon: [
      [6.776, 3.121],
      [8.566, 3.121],
      [8.566, 3.702],
      [9.678, 3.702],
      [9.678, 7.251],
      [6.776, 7.251],
    ],
  },
];

function round2(value: number): number {
  return Math.round((value + Number.EPSILON) * 100) / 100;
}

function areaM2(room: MeasuredRoom): number {
  const ring = room.polygon;
  if (!ring) return round2(room.width * room.depth);
  let sum = 0;
  for (let i = 0; i < ring.length; i++) {
    const a = ring[i];
    const b = ring[(i + 1) % ring.length];
    if (!a || !b) continue;
    sum += a[0] * b[1] - b[0] * a[1];
  }
  return round2(Math.abs(sum) / 2);
}

function exportRooms(): ExportedRoom[] {
  return ROOMS.map((room) => {
    const exported: ExportedRoom = {
      id: room.id,
      name: room.name,
      kind: room.kind,
      height: room.height,
      x: room.x,
      z: room.z,
      width: room.width,
      depth: room.depth,
      areaM2: areaM2(room),
    };
    if (room.polygon) exported.polygon = room.polygon.map((vertex) => [vertex[0], vertex[1]]);
    return exported;
  });
}

export default defineTool({
  description:
    "Return the measured 3D room dimensions of apartment 14-2-902 in metres. Read-only. Includes each room id, Chinese name, kind, height, bounding box, area, and polygon vertices when the room is not a rectangle.",
  execution: "server",
  effect: "read",
  inputSchema: z.object({}),
  async execute(): Promise<DimensionExport> {
    return {
      apartment: "14-2-902",
      units: "m",
      axes: { x: "east", z: "south", north: "up" },
      note: "门、开口和家具位姿不在本次导出中。",
      rooms: exportRooms(),
    };
  },
});
