---
name: modal-cli
description: Run serverless CPU/GPU (T4, L4, A10G, L40S, A100, RTX-PRO-6000, H100, H200, B200, B300) jobs, parallel fan-outs, sandboxes, and endpoints on Modal via `modal`.
---

# Modal CLI Delegation

Serverless compute via `modal` (v1.6.3+, auth in `~/.modal.toml` or `MODAL_TOKEN_ID` / `MODAL_TOKEN_SECRET`). Per-second billing while containers run; zero idle burn once ephemeral jobs exit or deployed apps scale to zero. Non-interactive only — never attach a PTY (`--no-pty` in `modal shell`).

**Preflight before every heavy run:**
```bash
modal profile list && modal billing summary && modal container list
```

## 1. Hardware Tiers (`modal billing rates`, v1.6.3)

Syntax: `gpu="L4"` (single), `gpu="A100-80GB:4"` (multi-GPU), `gpu=["L4", "A10G", "T4"]` (ordered fallback, Python only), or `--gpu <SPEC>` (`modal shell`).

| Tier | Hardware | Spec | Rate | Best For |
|---|---|---|---|---|
| **CPU** | `cpu=4.0`, `memory=16384` (MiB) | *(omit `gpu`)* | `$0.0473/core/hr` + `$0.008/GiB/hr` | Prep, ffmpeg, downloads, CPU fan-out |
| **Entry** | T4 (16 GB) | `"T4"` | `$0.54/hr` | Smoke tests, cheap inference |
| **Default** | **L4 (24 GB)** | `"L4"` | **`$0.74/hr`** | **Default GPU** — diffusion, Blender, mid LLMs |
| **Mid** | A10G (24 GB) | `"A10G"` | `$0.99/hr` | Higher FP16 throughput within 24 GB |
| **48 GB** | L40S (48 GB) | `"L40S"` | `$1.99/hr` | Large diffusion/video, 48 GB CUDA/graphics |
| **Compute** | A100 (40 / 80 GB) | `"A100-40GB"` / `"A100-80GB"` | `$2.19` / `$2.69/hr` | Training, fine-tuning, heavy inference |
| **Workstation** | RTX PRO 6000 (96 GB) | `"RTX-PRO-6000"` | `$3.39/hr` | Heavy 3D/rendering + 96 GB VRAM |
| **Flagship** | H100 (80 GB) / H200 (141 GB) | `"H100"` / `"H200"` | `$4.29` / `$4.99/hr` | FP8 inference, multi-GPU training |
| **Ultra** | B200 (192 GB) / B300 (288 GB) | `"B200"` / `"B300"` | `$7.49` / `$8.99/hr` | Frontier models, max batch throughput |

**Limits & overhead:** Starter = `$30/mo` free credits, 1 TiB/mo free egress (`$0.04/GiB` over), 10 concurrent GPUs, Volumes `$0.09/GiB/mo`. Sandboxes bill `3×` CPU/RAM (`$0.1419/core/hr`, `$0.024/GiB/hr`) + normal GPU — prefer `@app.function` over `Sandbox` for compute.

## 2. File Staging & S3 Routing

| Payload | Method | When to Use |
|---|---|---|
| `<= 10 MB` code/config | `image.add_local_file()` / `add_local_dir()` *(last in chain unless `copy=True`)* or `modal shell --add-local` (`/mnt/<name>`) | Scripts, small configs |
| Reusable multi-GB assets/weights | `modal.Volume` (`modal volume put/get`) | Multi-run model caches, `.blend`/`.glb`, datasets |
| Cross-platform large files (`> 50 MB`) | **S3 Pattern A:** `aws s3 cp` + presigned URL / `boto3` | Shared Local ↔ Colab ↔ Kaggle ↔ Modal pipelines |
| Direct S3/R2/GCS folder access | **S3 Pattern B:** `modal.CloudBucketMount` | Large sequential reads or direct writes without `curl`/`boto3` |

```bash
# Volume lifecycle (inside container: call vol.commit() after writes, vol.reload() before reading sibling writes)
modal volume create my-assets
modal volume put my-assets ./scene.blend /inputs/scene.blend
modal volume get my-assets /outputs/render.mp4 ./render.mp4

# S3 Pattern A (presigned GET + AWS secret for private S3 writes)
aws s3 cp ./asset.glb s3://<bucket>/modal-in/asset.glb
IN_URL=$(aws s3 presign s3://<bucket>/modal-in/asset.glb --expires-in 14400)
modal secret create aws-s3 AWS_ACCESS_KEY_ID=... AWS_SECRET_ACCESS_KEY=... AWS_DEFAULT_REGION=us-east-1
modal run job.py --in-url "$IN_URL" --out-key "modal-out/result.mp4"
```

```python
# S3 Pattern B: Native FUSE mount (AWS Mountpoint; pass bucket_endpoint_url for R2/GCS)
s3 = modal.CloudBucketMount(
    bucket_name="<bucket>", key_prefix="modal-jobs/",  # key_prefix must end with "/"
    secret=modal.Secret.from_name("aws-s3"), read_only=False,
)
# Attach via volumes={"/s3": s3} -> read /s3/in.glb, write /s3/out.mp4 directly
```

## 3. Recipes

### A. One-Shot GPU Probe / Script (`modal shell --no-pty`)
```bash
modal shell --gpu T4 --no-pty -c "nvidia-smi"
modal shell --gpu L4 --cpu 4 --memory 16384 --volume my-assets --secret aws-s3 \
  --add-local ./test.py --no-pty -c "python /mnt/test.py"
```

### B. Ephemeral GPU Job (`modal run` — Default)
Auto-builds/caches image, streams logs, auto-terminates on exit:
```python
import subprocess, modal

app = modal.App("my-gpu-job")
image = modal.Image.debian_slim(python_version="3.12").apt_install("curl", "ffmpeg").pip_install("torch", "boto3")
vol = modal.Volume.from_name("my-assets", create_if_missing=True)

@app.function(
    image=image, gpu=["L4", "A10G"], cpu=4.0, memory=16384, timeout=3600,
    volumes={"/vol": vol}, secrets=[modal.Secret.from_name("aws-s3")],
)
def run_task(in_url: str, out_key: str) -> str:
    import boto3, torch
    print("GPU:", torch.cuda.get_device_name(0))
    subprocess.run(["curl", "-fSL", in_url, "-o", "/tmp/in.bin"], check=True)
    # Process -> /tmp/out.bin (if writing to /vol/..., call vol.commit())
    boto3.client("s3").upload_file("/tmp/out.bin", "<bucket>", out_key)
    return f"s3://<bucket>/{out_key}"

@app.local_entrypoint()
def main(in_url: str, out_key: str = "modal-out/result.bin"):
    print("DONE:", run_task.remote(in_url, out_key))
```
```bash
modal run --profile <profile> gpu_job.py --in-url "$IN_URL" --out-key "modal-out/result.bin" | tee modal_run.log
```

### C. Parallel GPU Fan-Out (`starmap` / `map`)
```python
@app.function(image=image, gpu="L4", timeout=1800, max_containers=8)
def render_shard(i: int, total: int) -> str: ...

@app.local_entrypoint()
def main(shards: int = 4):
    print(list(render_shard.starmap([(i, shards) for i in range(shards)])))
```

### D. Persistent Endpoint (`modal deploy`, scale-to-zero)
```python
@app.cls(image=image, gpu="L4", scaledown_window=120, min_containers=0)
class Worker:
    @modal.enter()
    def load(self): self.model = ...
    @modal.fastapi_endpoint(method="POST")
    def infer(self, payload: dict): return {"ok": True}
```
```bash
modal deploy service.py && modal app logs my-gpu-job -f
modal app stop my-gpu-job -y   # always tear down unused deployments
```

### E. Detached Multi-Hour Job (`--detach`)
```bash
modal run --detach gpu_job.py --in-url "$IN_URL"
modal app list
modal app logs <app_id> -f --timestamps
modal app stop <app_id> -y
```

## 4. Profiles, Credits & Guardrails

- **Pin profile explicitly:** Always pass `--profile <name>` or `MODAL_PROFILE=<name>` when multiple profiles exist in `~/.modal.toml`.
- **Track spend:** `modal billing summary` (cycle spend & credits used) and `modal billing report --for today --show-resources` (per-app/GPU breakdown). CLI/API only shows credits *used*, not remaining grant/promo balance — verify exact pool at `https://modal.com/settings/<workspace>/billing` (`modal dashboard`).
- **Cap blast radius:** Default `timeout` is `300s` — set `timeout` to `~2×` expected duration (max `86400s`), cap `max_containers` on fan-outs, keep `min_containers=0` unless 24/7 warm serving is required, and smoke-test 1 shard on `"T4"`/`"L4"` before scaling to `"A100-80GB"`/`"H100"`/`"B200"`.

## 5. Rules, Gotchas & Pre-Done Audit

- **No PTY:** Use `--no-pty` in `modal shell` and avoid TTY allocation so logs stay plain text.
- **Volume sync:** Call `vol.commit()` after container writes (otherwise hidden from sibling containers / `modal volume get`) and `vol.reload()` before reading updates from sibling containers.
- **Image build order:** Put slow installs (`apt_install`, `pip_install`) early for cache hits; put `add_local_*` **last** (defaults to `copy=False`; cannot precede `run_commands` unless `copy=True`).
- **Lazy GPU imports:** Import `torch`/`bpy`/CUDA packages inside the function body or `with image.imports():` so local macOS parsing doesn't fail.
- **Memory units = MiB:** Pass `memory=16384` (16 GiB), not `16`. Default CPU RAM is tiny (`128–256 MiB`).
- **Secrets:** Never pass raw keys in CLI args or print `ak-`/`as-` tokens. Use `modal secret create` + `modal.Secret.from_name(...)`.
- **Safe detached polling:** Poll `modal app info <app_id> --json` / `modal container list --app-id <app_id> --json` every `30–60s` with hard `MAX_WALL_SEC` and `MAX_EMPTY_POLLS=5` circuit breakers; on error/timeout, dump `modal app logs <app_id> --tail 100`, run `modal app stop <app_id> -y`, and exit non-zero.
- **Pre-Done Audit (Mandatory):**
  1. Artifacts verified on local disk, S3 (`aws s3 ls`), or Volume (`modal volume ls`).
  2. Zero stray containers running (`modal container list`).
  3. Temporary detached/deployed apps stopped (`modal app list` → `modal app stop <app_id> -y`).
  4. Spend delta checked (`modal billing summary`).
