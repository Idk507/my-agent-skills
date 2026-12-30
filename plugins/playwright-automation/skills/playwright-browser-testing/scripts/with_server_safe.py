#!/usr/bin/env python3
"""Hardened multi-server lifecycle wrapper for Playwright testing.

Fixes command injection & orphan process risks noted in anthropics/skills#1021:
- Parses --server via shlex.split() (NO shell=True)
- Starts each server in its own process group (start_new_session=True)
- Cleanly terminates the entire process group on exit or Ctrl+C
"""
from __future__ import annotations

import argparse
import os
import shlex
import signal
import socket
import subprocess
import sys
import time


def wait_for_port(host: str, port: int, timeout: float) -> bool:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            with socket.create_connection((host, port), timeout=1.0):
                return True
        except OSError:
            time.sleep(0.25)
    return False


def stop_process_group(proc: subprocess.Popen) -> None:
    if proc.poll() is not None:
        return
    if os.name == "nt":
        try:
            subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
            proc.wait(timeout=5)
        except Exception:
            try:
                proc.kill()
            except Exception:
                pass
        return
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
        proc.wait(timeout=5)
    except Exception:
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
        except Exception:
            pass


def main() -> int:
    parser = argparse.ArgumentParser(description="Start server(s) safely, run test command, tear down cleanly.")
    parser.add_argument("--server", action="append", required=True, help="Server command (parsed safely without shell=True)")
    parser.add_argument("--port", action="append", type=int, required=True, help="Port corresponding to each --server")
    parser.add_argument("--cwd", default=None, help="Optional working directory for server commands")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--timeout", type=float, default=30.0)
    parser.add_argument("command", nargs=argparse.REMAINDER, help="Command after --")
    args = parser.parse_args()

    if len(args.server) != len(args.port):
        print("Error: number of --server and --port flags must match.", file=sys.stderr)
        return 2

    cmd = args.command[1:] if args.command and args.command[0] == "--" else args.command
    if not cmd:
        print("Error: provide a test command after --", file=sys.stderr)
        return 2

    procs: list[subprocess.Popen] = []
    try:
        for srv_cmd, port in zip(args.server, args.port):
            argv = shlex.split(srv_cmd, posix=(os.name != "nt"))
            popen_kwargs: dict = {"cwd": args.cwd}
            if os.name == "nt":
                popen_kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
            else:
                popen_kwargs["start_new_session"] = True
            proc = subprocess.Popen(argv, **popen_kwargs)
            procs.append(proc)
            if not wait_for_port(args.host, port, args.timeout):
                print(f"Error: server '{srv_cmd}' did not open {args.host}:{port} within {args.timeout}s", file=sys.stderr)
                return 1
        res = subprocess.run(cmd, check=False)
        return res.returncode
    finally:
        for p in reversed(procs):
            stop_process_group(p)


if __name__ == "__main__":
    raise SystemExit(main())
