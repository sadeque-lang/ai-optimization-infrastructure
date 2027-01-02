#!/usr/bin/env python3
"""Disposable Linux smoke for the pinned Godot multiplayer starter.

Clones a pinned MIT-licensed candidate, instruments a temporary copy for
observable network events, and exercises two clients plus a UDP impairment
proxy. It never modifies or vendors the upstream project.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
import time
import zipfile
from pathlib import Path

CANDIDATE = "https://github.com/CodingQuests/godot-multiplayer-starter.git"
CANDIDATE_COMMIT = "ccde74b9490cdd8ff5856dc83eba4ff65dd7b380"
GODOT_URL = (
    "https://downloads.godotengine.org/?flavor=stable&platform=linux.64"
    "&slug=linux.x86_64.zip&version=4.8"
)


def run_checked(command: list[str], *, cwd: Path | None = None, timeout: int = 60) -> str:
    result = subprocess.run(
        command, cwd=cwd, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, timeout=timeout, check=False,
    )
    if result.returncode:
        raise RuntimeError(
            f"Command failed ({result.returncode}): {' '.join(command)}\n{result.stdout}"
        )
    return result.stdout


def instrument_copy(source: Path, destination: Path) -> None:
    shutil.copytree(
        source, destination,
        ignore=shutil.ignore_patterns(".git", ".godot", ".DS_Store"),
    )

    def replace(path: str, old: str, new: str) -> None:
        target = destination / path
        content = target.read_text(encoding="utf-8")
        if old not in content:
            raise RuntimeError(f"Expected instrumentation anchor missing: {path}: {old!r}")
        target.write_text(content.replace(old, new, 1), encoding="utf-8")

    replace(
        "autoload/Net.gd",
        "func _connected() -> void:\n\t_register.rpc_id(1, local_name, local_uid)",
        "func _connected() -> void:\n\tprint(\"[probe] client connected id=\", my_id())\n\t_register.rpc_id(1, local_name, local_uid)",
    )
    replace(
        "autoload/Net.gd",
        "func _register(display_name: String, uid: String) -> void:\n\tif not is_server():",
        "func _register(display_name: String, uid: String) -> void:\n\tprint(\"[probe] register rpc received sender=\", multiplayer.get_remote_sender_id(), \" server=\", is_server())\n\tif not is_server():",
    )
    replace(
        "autoload/Net.gd",
        "func _apply_ready(id: int, value: bool) -> void:\n\tif peers.has(id)",
        "func _apply_ready(id: int, value: bool) -> void:\n\tprint(\"[probe] ready state id=\", id, \" value=\", value)\n\tif peers.has(id)",
    )
    replace(
        "autoload/SessionFlow.gd",
        "func start_run() -> void:\n\tif not Net.can_start()",
        "func start_run() -> void:\n\tprint(\"[probe] round start requested peers=\", Net.peers.size(), \" can_start=\", Net.can_start())\n\tif not Net.can_start()",
    )
    replace(
        "autoload/SessionFlow.gd",
        "\tGameState.begin_run()",
        "\tGameState.begin_run()\n\tprint(\"[probe] round started phase=\", GameState.phase, \" world_ready=\", world_ready.size())",
    )
    replace(
        "scripts/player/BotClient.gd",
        "func _ready_up() -> void:\n\tif GameState.phase",
        "func _ready_up() -> void:\n\tif Net.peers.size() < 2:\n\t\treturn\n\tif GameState.phase",
    )


def stop_processes(processes: list[tuple[str, subprocess.Popen, object]]) -> None:
    for _name, process, stream in reversed(processes):
        if process.poll() is None:
            process.terminate()
        try:
            process.wait(timeout=4)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=4)
        stream.close()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--godot", type=Path, help="Use an existing Godot 4.8 binary")
    parser.add_argument("--duration", type=float, default=9.0)
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="godot-multiplayer-smoke-") as temp:
        root = Path(temp)
        godot = args.godot
        if godot is None:
            archive = root / "godot-4.8.zip"
            run_checked(
                ["curl", "-fL", "--retry", "3", "--retry-delay", "2", "-o", str(archive), GODOT_URL],
                timeout=120,
            )
            with zipfile.ZipFile(archive) as zipped:
                zipped.extractall(root)
            candidates = list(root.glob("Godot_v4.8-stable_linux.x86_64"))
            if not candidates:
                raise RuntimeError("Official Godot 4.8 Linux binary not found in archive")
            godot = candidates[0]
            godot.chmod(0o755)
        godot = godot.resolve()
        version = run_checked([str(godot), "--version"], timeout=15).strip()
        if not version.startswith("4.8."):
            raise RuntimeError(f"Expected Godot 4.8 stable, got {version}")

        source = root / "upstream"
        run_checked(["git", "init", str(source)], timeout=15)
        run_checked(["git", "remote", "add", "origin", CANDIDATE], cwd=source)
        run_checked(["git", "fetch", "--depth", "1", "origin", CANDIDATE_COMMIT], cwd=source, timeout=90)
        run_checked(["git", "checkout", "--detach", "FETCH_HEAD"], cwd=source)
        actual_commit = run_checked(["git", "rev-parse", "HEAD"], cwd=source).strip()
        if actual_commit != CANDIDATE_COMMIT:
            raise RuntimeError(f"Candidate commit mismatch: {actual_commit}")

        project = root / "instrumented"
        instrument_copy(source, project)
        import_log = run_checked(
            [str(godot), "--headless", "--editor", "--path", str(project), "--quit"],
            timeout=60,
        )
        if "SCRIPT ERROR" in import_log or "Parse Error" in import_log:
            raise RuntimeError(f"Godot import reported script errors:\n{import_log}")

        logs = root / "logs"
        logs.mkdir()
        processes: list[tuple[str, subprocess.Popen, object]] = []

        def start(name: str, command: list[str]) -> subprocess.Popen:
            stream = (logs / f"{name}.log").open("w", encoding="utf-8")
            process = subprocess.Popen(
                command, stdout=stream, stderr=subprocess.STDOUT, text=True,
            )
            processes.append((name, process, stream))
            return process

        godot_base = [str(godot), "--headless", "--path", str(project), "--"]
        try:
            server = start("server", godot_base + ["--server"])
            time.sleep(1)
            if server.poll() is not None:
                raise RuntimeError("Dedicated server exited before clients started")
            proxy = start(
                "udp-proxy",
                [
                    "python3", str(project / "tools" / "udp_proxy.py"),
                    "--listen", "7762", "--target", "7654",
                    "--delay", "80", "--jitter", "20", "--loss", "2", "--seed", "7",
                ],
            )
            time.sleep(0.3)
            direct = start("bot-direct", godot_base + ["--bot", "--name=BotDirect"])
            impaired = start(
                "bot-impaired",
                godot_base + ["--bot", "--name=BotImpaired", "--port=7762"],
            )
            time.sleep(args.duration)
            if server.poll() is not None or proxy.poll() is not None:
                raise RuntimeError("Server or UDP proxy exited during the smoke test")
        finally:
            stop_processes(processes)

        contents = {
            name: (logs / f"{name}.log").read_text(encoding="utf-8", errors="replace")
            for name in ("server", "bot-direct", "bot-impaired", "udp-proxy")
        }
        server_log = contents["server"]
        proxy_log = contents["udp-proxy"]
        assertions = {
            "dedicated server hosted": "[net] hosting UDP 7654" in server_log,
            "two client registrations": server_log.count("[probe] register rpc received") >= 2,
            "two ready clients": server_log.count("[probe] ready state") >= 2,
            "round started with two peers": "[probe] round started phase=1 world_ready=3" in server_log,
            "direct bot connected": "[probe] client connected" in contents["bot-direct"],
            "impaired bot connected": "[probe] client connected" in contents["bot-impaired"],
            "proxy relayed bidirectional traffic": (
                "client->server" in proxy_log and "server->client" in proxy_log
                and "dropped" in proxy_log
            ),
        }
        for name, log in contents.items():
            if "SCRIPT ERROR" in log or "ERROR:" in log or "Parse Error" in log:
                assertions[f"{name} has no engine/script errors"] = False
        print(f"Godot: {version}")
        print(f"Candidate commit: {actual_commit}")
        for name, passed in assertions.items():
            print(f"{'PASS' if passed else 'FAIL'}: {name}")
        for name, log in contents.items():
            print(f"--- {name} log ---\n{log[-5000:]}")
        if not all(assertions.values()):
            raise RuntimeError("Godot multiplayer smoke assertions failed")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
