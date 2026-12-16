#!/usr/bin/env python3
"""One-shot Kaggle batch runner (colab-run equivalent for kaggle CLI).

Wraps a local Python script into a private Kaggle notebook, pushes it with the
selected accelerator, polls status safely with circuit breakers, prints parsed
logs on completion, downloads /kaggle/working outputs, and optionally deletes
the ephemeral kernel.
"""

import argparse
import json
import re
import signal
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path

TERMINAL_OK = {"COMPLETE"}
TERMINAL_FAIL = {"ERROR", "CANCEL_ACKNOWLEDGED"}
NON_TERMINAL = {"QUEUED", "RUNNING", "CANCEL_REQUESTED", "NEW_SCRIPT"}


def run_cli(args, check=True, capture=True):
    return subprocess.run(
        args,
        check=check,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.STDOUT if capture else None,
    )


def get_kaggle_username():
    p = run_cli(["kaggle", "config", "view"], check=True)
    for line in (p.stdout or "").splitlines():
        m = re.match(r"^\s*-\s*username:\s*(\S+)\s*$", line)
        if m and m.group(1) != "None":
            return m.group(1)
    raise RuntimeError(
        "Could not determine Kaggle username from `kaggle config view`. "
        "Ensure ~/.kaggle/access_token (chmod 600) or KAGGLE_API_TOKEN is configured."
    )


def slugify(text):
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    if len(s) < 5:
        s = f"job-{s or 'run'}-{uuid.uuid4().hex[:6]}"
    return s


def slug_to_title(slug):
    parts = [p for p in slug.split("-") if p]
    title = " ".join(parts)
    if len(title) < 5:
        title = f"Kaggle Job {title}".strip()
    return title


def parse_status(output):
    m = re.search(r'KernelWorkerStatus\.([A-Z_]+)', output or "")
    if m:
        return m.group(1)
    for st in (*TERMINAL_OK, *TERMINAL_FAIL, *NON_TERMINAL):
        if st in (output or "").upper():
            return st
    return None


def fetch_parsed_logs(kernel_ref):
    p = run_cli(["kaggle", "kernels", "logs", kernel_ref], check=False)
    raw = (p.stdout or "").strip()
    if not raw:
        return ""
    try:
        events = json.loads(raw)
        if isinstance(events, list):
            return "".join(e.get("data", "") for e in events if isinstance(e, dict))
    except json.JSONDecodeError:
        pass
    return raw


def build_notebook(script_text):
    return {
        "cells": [
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [script_text],
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3.11.0"},
        },
        "nbformat": 4,
        "nbformat_minor": 4,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Run a local Python script on Kaggle GPU/TPU/CPU as a private batch kernel."
    )
    parser.add_argument("script", help="Path to local .py (or .ipynb) file to run on Kaggle")
    accel = parser.add_mutually_exclusive_group()
    accel.add_argument("--gpu", default=None, help="GPU accelerator (default: T4 -> NvidiaTeslaT4)")
    accel.add_argument("--cpu", action="store_true", help="Run on CPU only (4 vCPU, 31 GiB RAM)")
    accel.add_argument("--tpu", default=None, help="TPU accelerator (e.g. v5e-8 -> TpuV5E8)")
    parser.add_argument("--slug", default=None, help="Kernel slug or owner/slug (default: auto-generated)")
    parser.add_argument("--title", default=None, help="Kernel title (default: derived from slug)")
    parser.add_argument("--dataset", action="append", default=[], help="Attach dataset_source (owner/slug); repeatable")
    parser.add_argument("--kernel-source", action="append", default=[], help="Attach kernel_source (owner/slug); repeatable")
    parser.add_argument("--model-source", action="append", default=[], help="Attach model_source; repeatable")
    parser.add_argument("--no-internet", action="store_true", help="Disable outbound internet access")
    parser.add_argument("--timeout", type=int, default=None, help="Kaggle session timeout in seconds (-t)")
    parser.add_argument("--max-wall", type=int, default=7200, help="Local poll wall-clock cap in seconds (default: 7200)")
    parser.add_argument("--poll", type=int, default=20, help="Status poll interval in seconds (default: 20)")
    parser.add_argument("--out", default=None, help="Local directory to download /kaggle/working outputs into")
    parser.add_argument("--log-file", default=None, help="Write parsed execution logs to this file")
    parser.add_argument("--no-wait", action="store_true", help="Push kernel and exit immediately without polling")
    parser.add_argument("--cleanup", action="store_true", help="Delete the Kaggle kernel after downloading outputs")
    parser.add_argument("--dry-run", action="store_true", help="Print metadata and push command without executing")
    args = parser.parse_args()

    script_path = Path(args.script).expanduser().resolve()
    if not script_path.is_file():
        print(f"ERROR: Script not found: {script_path}", file=sys.stderr)
        sys.exit(2)

    username = get_kaggle_username()
    if args.slug:
        if "/" in args.slug:
            owner, raw_slug = args.slug.split("/", 1)
            kernel_slug = slugify(raw_slug)
        else:
            owner = username
            kernel_slug = slugify(args.slug)
    else:
        owner = username
        kernel_slug = slugify(f"{script_path.stem}-{uuid.uuid4().hex[:6]}")

    kernel_ref = f"{owner}/{kernel_slug}"
    title = args.title or slug_to_title(kernel_slug)

    enable_gpu = False
    enable_tpu = False
    machine_shape = None
    if args.cpu:
        pass
    elif args.tpu:
        enable_tpu = True
        tpu_map = {"v5e-8": "TpuV5E8", "v5e8": "TpuV5E8", "tpuv5e8": "TpuV5E8"}
        machine_shape = tpu_map.get(args.tpu.lower(), args.tpu)
    else:
        enable_gpu = True
        gpu_arg = (args.gpu or "T4").lower()
        gpu_map = {"t4": "NvidiaTeslaT4", "t4x2": "NvidiaTeslaT4", "nvidiateslat4": "NvidiaTeslaT4"}
        machine_shape = gpu_map.get(gpu_arg, args.gpu or "NvidiaTeslaT4")

    with tempfile.TemporaryDirectory(prefix="kaggle_run_") as tmpdir:
        tmp = Path(tmpdir)
        nb_name = "job.ipynb"
        if script_path.suffix == ".ipynb":
            (tmp / nb_name).write_text(script_path.read_text(encoding="utf-8"), encoding="utf-8")
        else:
            nb = build_notebook(script_path.read_text(encoding="utf-8"))
            (tmp / nb_name).write_text(json.dumps(nb, indent=2), encoding="utf-8")

        meta = {
            "id": kernel_ref,
            "title": title,
            "code_file": nb_name,
            "language": "python",
            "kernel_type": "notebook",
            "is_private": True,
            "enable_gpu": enable_gpu,
            "enable_tpu": enable_tpu,
            "enable_internet": not args.no_internet,
            "dataset_sources": args.dataset,
            "competition_sources": [],
            "kernel_sources": args.kernel_source,
            "model_sources": args.model_source,
        }
        if machine_shape:
            meta["machine_shape"] = machine_shape
        (tmp / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

        push_cmd = ["kaggle", "kernels", "push", "-p", str(tmp)]
        if machine_shape:
            push_cmd += ["--accelerator", machine_shape]
        if args.timeout:
            push_cmd += ["-t", str(args.timeout)]

        if args.dry_run:
            print("=== DRY RUN ===")
            print("Metadata:", json.dumps(meta, indent=2))
            print("Command:", " ".join(push_cmd))
            return

        print(f"[kaggle_run] Pushing {kernel_ref} (accelerator={machine_shape or 'CPU'})...", flush=True)
        p_push = run_cli(push_cmd, check=False)
        print((p_push.stdout or "").strip(), flush=True)
        if p_push.returncode != 0:
            sys.exit(p_push.returncode)

    if args.no_wait:
        print(f"[kaggle_run] Pushed (--no-wait). Check with: kaggle kernels status {kernel_ref}")
        return

    def handle_sig(signum, _frame):
        print(
            f"\n[kaggle_run] Interrupted (signal {signum}). Remote kernel {kernel_ref} may still be running.\n"
            f"  Status: kaggle kernels status {kernel_ref}\n"
            f"  Delete: kaggle kernels delete -y {kernel_ref}",
            file=sys.stderr,
            flush=True,
        )
        sys.exit(130)

    signal.signal(signal.SIGINT, handle_sig)
    signal.signal(signal.SIGTERM, handle_sig)

    t0 = time.time()
    empty_polls = 0
    max_empty = 5
    final_status = None

    while True:
        elapsed = time.time() - t0
        if elapsed > args.max_wall:
            print(f"[kaggle_run] FAIL: wall timeout ({args.max_wall}s) waiting for {kernel_ref}", file=sys.stderr)
            sys.exit(1)

        p_st = run_cli(["kaggle", "kernels", "status", kernel_ref], check=False)
        st = parse_status(p_st.stdout)
        if p_st.returncode != 0 or not st:
            empty_polls += 1
            print(
                f"[kaggle_run] WARN status poll failed ({empty_polls}/{max_empty}): {(p_st.stdout or '').strip()}",
                file=sys.stderr,
                flush=True,
            )
            if empty_polls >= max_empty:
                print("[kaggle_run] FAIL: too many consecutive status poll failures", file=sys.stderr)
                sys.exit(1)
            time.sleep(args.poll)
            continue

        empty_polls = 0
        print(f"[kaggle_run] {int(elapsed)}s status={st}", flush=True)
        if st in TERMINAL_OK or st in TERMINAL_FAIL:
            final_status = st
            break
        time.sleep(args.poll)

    logs = fetch_parsed_logs(kernel_ref)
    if args.log_file:
        lp = Path(args.log_file).expanduser().resolve()
        lp.parent.mkdir(parents=True, exist_ok=True)
        lp.write_text(logs, encoding="utf-8")
        print(f"[kaggle_run] Saved logs to {lp}", flush=True)

    print("\n=== KAGGLE EXECUTION LOGS ===", flush=True)
    if len(logs) > 12000:
        print(logs[:4000] + "\n...<truncated>...\n" + logs[-8000:], flush=True)
    else:
        print(logs, flush=True)

    if final_status in TERMINAL_OK and args.out:
        out_dir = Path(args.out).expanduser().resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        print(f"\n[kaggle_run] Downloading outputs to {out_dir}...", flush=True)
        p_out = run_cli(["kaggle", "kernels", "output", kernel_ref, "-p", str(out_dir)], check=False)
        print((p_out.stdout or "").strip(), flush=True)

    if args.cleanup:
        print(f"[kaggle_run] Cleaning up ephemeral kernel {kernel_ref}...", flush=True)
        p_del = run_cli(["kaggle", "kernels", "delete", "-y", kernel_ref], check=False)
        print((p_del.stdout or "").strip(), flush=True)

    if final_status not in TERMINAL_OK:
        print(f"[kaggle_run] FAIL: kernel exited with status {final_status}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
