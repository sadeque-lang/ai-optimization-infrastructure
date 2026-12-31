# Roblox Starter Template

Minimal Rojo-first scaffold for Roblox Studio + Luau. It intentionally contains no game-specific mechanics or secrets.

## Toolchain
Install Rokit using the official instructions, then run:

```sh
rokit install
stylua --check src tests
selene src tests
lune run tests/round_state.spec.luau
rojo build -o build/RobloxStarter.rbxl
rojo serve
```

Open the resulting place in Studio and connect the Rojo plugin to the running server. The versions in rokit.toml are explicit pins, including StyLua and Selene. CI checks formatting, lint, a pure round-state transition test, and the Rojo build. Update tool versions intentionally and test before merging.

## Recommended workflow
1. Keep source scripts/configuration in Git; keep large place assets in Studio/Team Create until the project needs fully managed Rojo.
2. Use a development place and create a Git checkpoint before AI/MCP edits.
3. Ask agents to inspect before editing; keep patches small and run a Studio playtest.
4. Export/sync to Git, inspect diffs, run tests and have a human verify multiplayer behavior.
5. Publish only from a protected release process with approval.

## Security
Server owns currency, inventory, rewards, damage and progression. Validate every remote payload's schema, bounds, ownership, distance, cooldown and legal state transition. Do not put Roblox cookies or Open Cloud secrets in source files.


## Reproducible lint definitions

Selene uses the committed `selene.toml` and `roblox.yml` with `roblox-std-source = "pinned"`. The pinned standard library is deliberately a minimal, reviewed subset of the generated Roblox definitions: it exposes the `game` global used by this starter and inherits Luau built-ins. Expand the local YAML as the template adopts additional Roblox APIs; do not fall back to a floating, auto-refreshed API definition in CI.
