# Clone article dependencies into vendor/ (Windows PowerShell)
# Intended location: D:\workspace\floorplan-ai-pipeline
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
New-Item -ItemType Directory -Force -Path "vendor" | Out-Null

function Clone-OrUpdate([string]$Url, [string]$Dir) {
  if (Test-Path (Join-Path $Dir ".git")) {
    Write-Host "Updating $Dir ..."
    git -C $Dir pull --ff-only
  } else {
    Write-Host "Cloning $Url -> $Dir ..."
    git clone --depth 1 $Url $Dir
  }
}

Clone-OrUpdate "https://github.com/ashnomad/Blueprint3D.git" "vendor\Blueprint3D"
Clone-OrUpdate "https://github.com/MengTo/Skills.git" "vendor\Skills"

Write-Host ""
Write-Host "Optional Blueprint3D Python deps:"
Write-Host "  pip install torch torchvision numpy matplotlib opencv-python pillow pyvista scikit-image tqdm pandas albumentations scipy scikit-learn"
Write-Host ""
Write-Host "Pascal Editor (Stage 2):"
Write-Host "  npx --yes @pascal-app/cli editor"
Write-Host ""
Write-Host "Next:"
Write-Host "  cd $Root"
Write-Host "  python -m pipeline doctor"
Write-Host "  python -m pipeline run"
Write-Host ""
Write-Host "This folder should live at: D:\workspace\floorplan-ai-pipeline"
