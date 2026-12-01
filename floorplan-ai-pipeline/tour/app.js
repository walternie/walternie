import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { OBJLoader } from "three/addons/loaders/OBJLoader.js";
import { MTLLoader } from "three/addons/loaders/MTLLoader.js";

const canvas = document.getElementById("c");
const statusEl = document.getElementById("status");
const roomList = document.getElementById("room-list");
const modeLabel = document.getElementById("mode-label");
const btnReturn = document.getElementById("btn-return");
const btnOverview = document.getElementById("btn-overview");

const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setClearColor(0x2c3136, 1);

const scene = new THREE.Scene();
scene.fog = new THREE.Fog(0x2c3136, 28, 60);

const camera = new THREE.PerspectiveCamera(55, 1, 0.05, 200);
// Start outside looking in — avoid first paint inside a dark corner.
camera.position.set(12, 8, 14);

const controls = new OrbitControls(camera, canvas);
controls.enableDamping = true;
controls.maxPolarAngle = Math.PI * 0.49;
controls.target.set(5, 1.2, 3.5);

scene.add(new THREE.AmbientLight(0xffffff, 0.55));
const sun = new THREE.DirectionalLight(0xfff2dd, 1.05);
sun.position.set(6, 12, 4);
scene.add(sun);
const fill = new THREE.DirectionalLight(0xa8c4d8, 0.35);
fill.position.set(-4, 6, -6);
scene.add(fill);

const grid = new THREE.GridHelper(20, 20, 0x3a4046, 0x2a2e33);
grid.position.y = -0.01;
scene.add(grid);

let rooms = [];
let mode = "tour"; // tour | inspect
let saved = null;
let activeRoomId = null;

function setStatus(text) {
  statusEl.textContent = text;
}

function resize() {
  const { clientWidth: w, clientHeight: h } = canvas.parentElement;
  renderer.setSize(w, h, false);
  camera.aspect = w / Math.max(h, 1);
  camera.updateProjectionMatrix();
}

function goToPose(position, lookAt, duration = 0.9) {
  const fromPos = camera.position.clone();
  const fromTarget = controls.target.clone();
  const toPos = new THREE.Vector3(...position);
  const toTarget = new THREE.Vector3(...lookAt);
  const t0 = performance.now();

  function step(now) {
    const u = Math.min(1, (now - t0) / (duration * 1000));
    const e = u * u * (3 - 2 * u);
    camera.position.lerpVectors(fromPos, toPos, e);
    controls.target.lerpVectors(fromTarget, toTarget, e);
    controls.update();
    if (u < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}

function enterInspect() {
  if (mode === "inspect") return;
  saved = {
    position: camera.position.clone(),
    target: controls.target.clone(),
    roomId: activeRoomId,
  };
  mode = "inspect";
  modeLabel.textContent = "环绕检视";
  btnReturn.hidden = false;
}

function exitInspect() {
  if (mode !== "inspect" || !saved) return;
  mode = "tour";
  modeLabel.textContent = "导览";
  btnReturn.hidden = true;
  goToPose(saved.position.toArray(), saved.target.toArray(), 0.7);
  saved = null;
}

function selectRoom(room) {
  activeRoomId = room.id;
  [...roomList.querySelectorAll("button")].forEach((b) => {
    b.classList.toggle("active", b.dataset.id === room.id);
  });
  mode = "tour";
  modeLabel.textContent = "导览";
  btnReturn.hidden = true;
  saved = null;
  goToPose(room.position, room.lookAt);
  setStatus(`当前位置：${room.label}`);
}

function renderRoomList() {
  roomList.innerHTML = "";
  for (const room of rooms) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = room.label;
    btn.dataset.id = room.id;
    btn.addEventListener("click", () => selectRoom(room));
    roomList.appendChild(btn);
  }
}

async function loadRooms() {
  try {
    const res = await fetch("./models/rooms.json", { cache: "no-store" });
    if (!res.ok) throw new Error(String(res.status));
    const data = await res.json();
    rooms = data.rooms || [];
    const banner = document.getElementById("demo-banner");
    if (banner && data.banner) banner.textContent = data.banner;
  } catch {
    rooms = [
      {
        id: "overview",
        label: "总览",
        position: [8, 5, 12],
        lookAt: [5, 1.2, 3.5],
      },
    ];
  }
  renderRoomList();
}

async function loadModel() {
  setStatus("加载 OBJ…");
  const objUrl = "./models/scene.obj";
  const mtlUrl = "./models/scene.mtl";

  try {
    let materials = null;
    try {
      const mtl = await new MTLLoader().loadAsync(mtlUrl);
      mtl.preload();
      materials = mtl;
    } catch {
      /* mtl optional */
    }

    const loader = new OBJLoader();
    if (materials) loader.setMaterials(materials);
    const root = await loader.loadAsync(objUrl);
    root.traverse((child) => {
      if (child.isMesh) {
        child.castShadow = true;
        child.receiveShadow = true;
        if (!child.material || !child.material.color) {
          child.material = new THREE.MeshStandardMaterial({
            color: 0xcfc8bb,
            roughness: 0.85,
          });
        } else if (child.material.isMeshPhongMaterial || child.material.isMeshLambertMaterial) {
          child.material = new THREE.MeshStandardMaterial({
            color: child.material.color,
            roughness: 0.8,
            metalness: 0.05,
          });
        }
      }
    });
    scene.add(root);

    const box = new THREE.Box3().setFromObject(root);
    const center = box.getCenter(new THREE.Vector3());
    const size = box.getSize(new THREE.Vector3());
    controls.target.copy(center);
    camera.position.set(
      center.x + size.x * 0.7,
      center.y + Math.max(size.y * 1.2, 3.5),
      center.z + size.z * 1.1
    );
    controls.update();
    setStatus(`已加载 · 包围盒 ${size.x.toFixed(1)}×${size.y.toFixed(1)}×${size.z.toFixed(1)} m`);
  } catch (err) {
    console.error(err);
    setStatus("未找到 models/scene.obj — 先运行: python -m pipeline stage1");
    const stub = new THREE.Mesh(
      new THREE.BoxGeometry(2, 1, 1),
      new THREE.MeshStandardMaterial({ color: 0x666666 })
    );
    stub.position.set(0, 0.5, 0);
    scene.add(stub);
  }
}

canvas.addEventListener("pointerdown", () => {
  if (mode === "tour") enterInspect();
});

window.addEventListener("keydown", (e) => {
  if (e.key === "Escape") exitInspect();
});

btnReturn.addEventListener("click", exitInspect);
btnOverview.addEventListener("click", () => {
  if (rooms[0]) selectRoom(rooms[0]);
  else goToPose([8, 5, 12], [5, 1.2, 3.5]);
});

window.addEventListener("resize", resize);
resize();

function frame() {
  controls.update();
  renderer.render(scene, camera);
  requestAnimationFrame(frame);
}
frame();

await loadRooms();
await loadModel();
// Prefer 总览 / overview, not the first interior stop (can look like a black wall).
const overview =
  rooms.find((r) => r.id === "overview" || r.label.includes("总览")) || null;
if (overview) {
  selectRoom(overview);
} else if (rooms[0]) {
  // Keep exterior camera; only jump interior on explicit room click.
  setStatus(`演示样例已加载 · 点左侧房间进入（非您的户型）`);
}
