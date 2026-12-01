#!/usr/bin/env bash
# Clone article dependencies into vendor/ (Linux / macOS / Git Bash)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
mkdir -p vendor

clone_or_update() {
  local url="$1"
  local dir="$2"
  if [[ -d "$dir/.git" ]]; then
    echo "Updating $dir …"
    git -C "$dir" pull --ff-only || true
  else
    echo "Cloning $url → $dir …"
    git clone --depth 1 "$url" "$dir"
  fi
}

clone_or_update "https://github.com/ashnomad/Blueprint3D.git" "vendor/Blueprint3D"
clone_or_update "https://github.com/MengTo/Skills.git" "vendor/Skills"

echo
echo "Optional Python deps for Blueprint3D neural path:"
echo "  pip install torch torchvision numpy matplotlib opencv-python pillow pyvista scikit-image tqdm pandas albumentations scipy scikit-learn"
echo
echo "Pascal Editor (Stage 2):"
echo "  npx --yes @pascal-app/cli editor"
echo
echo "Next:"
echo "  cd \"$ROOT\""
echo "  python3 -m pipeline doctor"
echo "  python3 -m pipeline run"
echo
echo "Windows local path after git pull: D:\\workspace\\floorplan-ai-pipeline"
