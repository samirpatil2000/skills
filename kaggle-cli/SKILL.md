---
name: kaggle-cli
description: Run batch GPU (T4 x2), TPU (v5e-8), and CPU jobs, manage private datasets, and execute headless Blender EEVEE/Cycles renders on Kaggle via `kaggle`.
---

# Kaggle CLI Delegation

Remote batch execution via `kaggle` (`kaggle` CLI 2.2.5+, authenticated via `~/.kaggle/access_token` or `KAGGLE_API_TOKEN`). Unlike `colab-cli`, Kaggle kernels are **batch push-and-poll jobs** — there is no interactive shell, no idle-timeout keepalive needed, and every run gets **31 GiB RAM** and **2.5 TB `/tmp`**.

Check auth and remaining weekly quota before heavy batches:

```bash
kaggle config view
kaggle quota
```

## 1. Hardware Tiers (Verified Availability)

> **Verified (2026-12-16, `kaggle` 2.2.5, user `samirpatil10`):** **`--accelerator NvidiaTeslaT4`** (`GPU T4 ×2`) is verified working with outbound internet, 31 GiB RAM, and full NVIDIA graphics/CUDA/OptiX libraries in `/usr/local/nvidia/lib64` (driver `580.178.04`, CUDA `13.0`). **Account must be phone-verified** at `https://www.kaggle.com/settings` or Kaggle silently downgrades runs to CPU + offline.

| Tier | Hardware | Metadata / Flag | Quota & Limits | Use |
|---|---|---|---|---|
| **CPU** | 4 vCPU, 31 GiB RAM | `enable_gpu: false` | Unlimited, 12h/run | Data prep, encoding, CPU batch jobs |
| **GPU T4 ×2** *(Default)* | **2× Nvidia T4 (16 GB VRAM each)**, 4 vCPU, 31 GiB RAM | `enable_gpu: true` + `machine_shape: "NvidiaTeslaT4"` + `--accelerator NvidiaTeslaT4` | **30h/week**, 12h/run | Blender EEVEE/Cycles (large `.blend` scenes), inference, fine-tuning |
| **TPU v5e-8** | TPU v5e-8 | `enable_tpu: true` + `machine_shape: "TpuV5E8"` + `--accelerator TpuV5E8` | **20h/week**, 9h/run | JAX / PyTorch-XLA large-scale inference/training |
| **P100** | *(Retired)* | `NvidiaTeslaP100` | Auto-replaced with warning | Do not use — always target `NvidiaTeslaT4` |

## 2. Input & Output Staging Rules (S3 / Private Datasets & 20 GB Output Cap)

Kaggle kernels cannot directly `upload` loose files into a running container. Stage inputs and outputs by size and reuse:

1. **Inline scripts & tiny configs:** Bundle directly in the pushed notebook (`.ipynb`).
2. **Large ephemeral inputs (> 10 MB — `.blend`, `.glb`, weights, archives):** Upload to S3 and download into **`/tmp/`** inside the kernel:
   ```bash
   aws s3 cp ./scene.blend s3://<bucket>/tmp/scene.blend
   URL=$(aws s3 presign s3://<bucket>/tmp/scene.blend --expires-in 14400)
   # Inside kernel: curl -fSL "$URL" -o /tmp/scene.blend
   ```
3. **Reusable large inputs (multi-run assets / datasets):** Upload once as a **private Kaggle Dataset** (private by default) and mount read-only at `/kaggle/input/<slug>/`:
   ```bash
   kaggle datasets init -p ./asset_dir
   # Edit dataset-metadata.json: set "id": "<username>/<dataset-slug>" and "title"
   kaggle datasets create -p ./asset_dir -r tar
   # Update existing dataset:
   kaggle datasets version -p ./asset_dir -m "update assets" -r tar
   ```
   Attach in `kernel-metadata.json`: `"dataset_sources": ["<username>/<dataset-slug>"]`.
4. **Storage split (`/tmp` vs `/kaggle/working`):**
   - **`/tmp/` (~2.5 TB overlay):** Always put downloaded binaries (e.g., Blender), extracted assets, and raw intermediate frames here.
   - **`/kaggle/working/` (strict 20 GB cap):** Saved as kernel output downloadable via `kaggle kernels output`. Put ONLY compressed final outputs (`.mp4`, `.tar.gz`, final metrics/weights) here — or upload large outputs directly to S3 from inside the kernel.

## 3. Recipes

### A. One-Shot Runner (`colab run` equivalent)

Use the bundled zero-dependency wrapper [scripts/kaggle_run.py](./scripts/kaggle_run.py) to wrap any local `.py` script into a private notebook, push to Kaggle, poll safely with circuit breakers, print parsed logs, download `/kaggle/working` outputs, and optionally delete the ephemeral kernel:

```bash
KRUN="$HOME/.gemini/config/skills/kaggle-cli/scripts/kaggle_run.py"

# Run a Python script on GPU T4 x2, download outputs to ./out, and delete temporary kernel
python3 "$KRUN" --gpu T4 --slug my-render-job --out ./out ./render.py --cleanup

# Keep kernel for inspection / attach a private dataset / set 4h timeout
python3 "$KRUN" --gpu T4 --slug my-job --dataset samirpatil10/my-assets --timeout 14400 --out ./out ./job.py

# CPU-only or TPU v5e-8 job
python3 "$KRUN" --cpu --slug prep-job --out ./out ./prep.py --cleanup
python3 "$KRUN" --tpu v5e-8 --slug jax-job --out ./out ./train_tpu.py

# Dry run (inspect generated kernel-metadata.json and command without pushing)
python3 "$KRUN" --gpu T4 --slug test-job --dry-run ./script.py
```

### B. Direct Kaggle CLI Lifecycle

```bash
# 1. Create kernel-metadata.json next to job.ipynb
cat <<'EOF' > ./job_dir/kernel-metadata.json
{
  "id": "samirpatil10/my-job-slug",
  "title": "My Job Slug",
  "code_file": "job.ipynb",
  "language": "python",
  "kernel_type": "notebook",
  "is_private": true,
  "enable_gpu": true,
  "enable_tpu": false,
  "enable_internet": true,
  "machine_shape": "NvidiaTeslaT4",
  "dataset_sources": [],
  "competition_sources": [],
  "kernel_sources": [],
  "model_sources": []
}
EOF

# 2. Push and execute (optional -t <seconds> caps session runtime)
kaggle kernels push -p ./job_dir --accelerator NvidiaTeslaT4 -t 7200

# 3. Poll status
kaggle kernels status samirpatil10/my-job-slug

# 4. Print readable stdout/stderr once COMPLETE or ERROR (logs are JSON events)
kaggle kernels logs samirpatil10/my-job-slug | python3 -c 'import sys,json; print("".join(e.get("data","") for e in json.load(sys.stdin)))'

# 5. List & download /kaggle/working outputs
kaggle kernels files samirpatil10/my-job-slug
kaggle kernels output samirpatil10/my-job-slug -p ./outputs

# 6. Delete ephemeral kernel when done
kaggle kernels delete -y samirpatil10/my-job-slug
```

### C. Blender 3D Rendering (EEVEE & Cycles)

Kaggle T4 ×2 runs **headless Blender 5.1+ EEVEE (Vulkan & OpenGL/EGL)** AND **Cycles (OptiX / CUDA)** at full hardware GPU speed once NVIDIA ICD manifests are wired to `/usr/local/nvidia/lib64`. See **[references/blender.md](./references/blender.md)** for the verified ICD setup, benchmarks (`16.8s` cold / `3.44s` warm 1080p EEVEE Vulkan), dual-T4 Cycles snippet, and `ffmpeg` packaging workflow.

## 4. Rules & Gotchas

- **Phone verification mandatory:** If `nvidia-smi: not found`, `KAGGLE_DOCKER_IMAGE` is `gcr.io/kaggle-images/python` (missing `-gpu-`), and `curl` fails DNS despite `enable_gpu: true` and `enable_internet: true`, the account lacks phone verification (`https://www.kaggle.com/settings`).
- **Always specify `machine_shape` + `--accelerator`:** Set `"machine_shape": "NvidiaTeslaT4"` in `kernel-metadata.json` AND pass `--accelerator NvidiaTeslaT4` on push to avoid legacy/CPU fallbacks.
- **Always use `"kernel_type": "notebook"`:** Wrap `.py` scripts as a single-cell `.ipynb` (`scripts/kaggle_run.py` does this automatically). Kaggle forbids changing `kernel_type` after a slug is created.
- **Slug must match title:** Make `"title"` slugify cleanly to the `"id"` suffix (e.g., `"My Job"` -> `samirpatil10/my-job`) to prevent unexpected slug rewrites.
- **Logs appear on completion:** `kaggle kernels logs` returns empty while `RUNNING` and outputs a JSON array once finished. For multi-hour jobs needing live telemetry, emit periodic progress updates to S3 or Slack from inside the kernel.
- **`kaggle==2.2.5` missing `six`:** If installing/reinstalling via `uv`, always run `uv tool install --with six kaggle`.
- **Auth file permissions:** Keep token in `~/.kaggle/access_token` (`chmod 600`), never commit or print `KGAT_` tokens in logs.
- **Concurrency & quota:** Limit parallel GPU batch kernels (Kaggle throttles/queues excess concurrent GPU runs). Always check `kaggle quota` before launching sharded batches.
- **Clean up temporary kernels:** Delete throwaway probes/jobs with `kaggle kernels delete -y <owner>/<slug>` (and temporary private datasets with `kaggle datasets delete -y <owner>/<slug>`).

## 5. Safe Batch Polling & Circuit Breakers (Mandatory for Long Jobs)

Kaggle batch runs execute asynchronously until completion (no keepalive ping is needed), so poll cleanly with explicit exit conditions — **never an unbounded loop that swallows CLI errors**:

1. **Terminal states (`KernelWorkerStatus`):**
   - Stop & succeed on `COMPLETE`.
   - Stop & fail loudly on `ERROR` or `CANCEL_ACKNOWLEDGED` (always fetch and print the parsed `kaggle kernels logs` tail).
   - Continue waiting on `QUEUED`, `RUNNING`, `CANCEL_REQUESTED`, `NEW_SCRIPT`.
2. **Circuit Breakers (Built into `scripts/kaggle_run.py`):**
   - `MAX_EMPTY_POLLS=5`: Count consecutive empty/non-zero `kaggle kernels status` calls; exit `1` loudly at 5.
   - `MAX_WALL_SEC`: Hard wall-clock cap (e.g., `2.5×` expected runtime, max `43200`s).
   - **Poll cadence:** `20–45s` between `status` checks (never tight 1s polling).
3. **Pre-Done Audit:** Before declaring any Kaggle task finished, verify:
   - Kernel reached `COMPLETE` (not `ERROR` or still `RUNNING`).
   - Parsed logs show no hidden errors and expected outputs downloaded locally (or verified on S3).
   - Ephemeral test/one-shot kernels deleted (`kaggle kernels list --mine`) and remaining quota noted (`kaggle quota`).
