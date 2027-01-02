#!/usr/bin/env bash
set -euo pipefail

for command_name in node npm uv; do
  command -v "$command_name" >/dev/null 2>&1 || {
    echo "Required command '$command_name' not found on PATH." >&2
    exit 1
  }
done

node_version="$(node -p 'process.versions.node')"
NODE_VERSION="$node_version" node <<'NODE'
const [major, minor, patch] = process.env.NODE_VERSION.split(".").map(Number);
const supported = (major === 22 && (minor > 22 || (minor === 22 && patch >= 2))) || (major >= 24 && major < 27);
if (!supported) {
  console.error(`OmniRoute 3.8.57 requires Node >=22.22.2 <23 or >=24 <27; found ${process.env.NODE_VERSION}.`);
  process.exit(1);
}
NODE

echo "Installing OmniRoute 3.8.57 (npm lifecycle scripts disabled)..."
npm install --global --ignore-scripts --include=optional "omniroute@3.8.57"

echo "Installing Graphify 0.9.140..."
uv tool install "graphifyy==0.9.140"

echo "Running help-only smoke checks..."
omniroute --help
graphify --help

echo "Installed CLI tools: OmniRoute 3.8.57 and Graphify 0.9.140."
echo "No provider credentials were configured; OmniRoute was not started and no graph was generated."
