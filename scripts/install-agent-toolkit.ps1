$ErrorActionPreference = "Stop"

function Require-Command([string]$Name) {
    if (-not (Get-Command $Name -ErrorAction SilentlyContinue)) {
        throw "Required command '$Name' was not found on PATH. Install it, open a new terminal, and retry."
    }
}

Require-Command "node"
Require-Command "npm"
Require-Command "uv"

$nodeVersion = (& node -p "process.versions.node").Trim()
$nodeParts = $nodeVersion.Split(".")
$major = [int]$nodeParts[0]
$minor = [int]$nodeParts[1]
$patch = [int]$nodeParts[2]
$nodeSupported = (($major -eq 22 -and ($minor -gt 22 -or ($minor -eq 22 -and $patch -ge 2))) -or ($major -ge 24 -and $major -lt 27))
if (-not $nodeSupported) {
    throw "OmniRoute 3.8.57 requires Node >=22.22.2 <23 or >=24 <27; found $nodeVersion."
}

Write-Host "Installing OmniRoute 3.8.57 (npm lifecycle scripts disabled)..."
npm install --global --ignore-scripts --include=optional "omniroute@3.8.57"
if ($LASTEXITCODE -ne 0) { throw "OmniRoute npm install failed." }

Write-Host "Installing Graphify 0.9.140..."
uv tool install "graphifyy==0.9.140"
if ($LASTEXITCODE -ne 0) { throw "Graphify uv tool install failed." }

Write-Host "Running help-only smoke checks..."
omniroute --help
if ($LASTEXITCODE -ne 0) { throw "OmniRoute CLI smoke check failed." }
graphify --help
if ($LASTEXITCODE -ne 0) { throw "Graphify CLI smoke check failed." }

Write-Host "Installed CLI tools: OmniRoute 3.8.57 and Graphify 0.9.140."
Write-Host "No provider credentials were configured; OmniRoute was not started and no graph was generated."
