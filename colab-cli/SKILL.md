---
name: colab-cli
description: Run code on Google Colab CPU, GPU (T4, L4, A100, H100), and TPU (v5e1, v6e1) runtimes via `colab`.
---

# Colab CLI Delegation

Remote execution via `colab` (`google-colab-cli`). Non-interactive only (`exec`, `run`, `install`). Never run `repl`, `console`, or `drivemount` without a human TTY.

## 1. Hardware Tiers (Verified Availability)

> **Verified (2026-12-02, `google-colab-cli` 0.7.5):** **`--gpu T4`** is the primary working GPU tier. `--gpu L4` also provisioned in live checks, whereas **`--gpu H100`**, **`--gpu A100`**, and **`--gpu G4`** all fail with `Service Unavailable` (503). Always default to `--gpu T4`.

| Tier | Hardware | Flag | Status | Use |
|---|---|---|---|---|
| **CPU** | 2 vCPU, 13 GB RAM | *(default)* | Working | Fast scripts, data parsing, testing |
| **GPU Entry** | Nvidia T4 (16 GB) | `--gpu T4` | **Working (Default)** | Inference, light fine-tuning, PyTorch |
| **GPU Mid** | Nvidia L4 (24 GB) | `--gpu L4` | Working *(capacity-dependent)* | Diffusion, medium LLMs, fast inference |
| **GPU Ultra** | Nvidia A100 / H100 / G4 | `--gpu A100` / `--gpu H100` / `--gpu G4` | **Unavailable (503)** | Currently returns `Service Unavailable` |
| **TPU** | TPU v5e1 / v6e1 | `--tpu v5e1` / `--tpu v6e1` | Unverified | JAX / PyTorch-XLA workloads |
| **High-RAM** | High memory shape | `--high-mem` | Pro/Pro+ | Large dataset processing |

## 2. Large File Upload Rule (> 10 MB via S3)

**Do NOT use `colab upload` for files larger than 10 MB** (including `.glb` assets, model weights, datasets, or archives > 50 MB). Direct `colab upload` is slow and prone to timeouts/failures on large payloads.

1. **≤ 10 MB:** Upload directly:
   ```bash
   colab upload -s job ./small_file.csv /content/small_file.csv
   ```
2. **> 10 MB (and > 50 MB `.glb` / weights / archives):** Upload to an S3 bucket (public or presigned URL) and have Colab download it directly:
   ```bash
   # 1. Upload to S3 (public bucket or generate a presigned URL)
   aws s3 cp ./asset.glb s3://<bucket>/tmp/asset.glb
   URL=$(aws s3 presign s3://<bucket>/tmp/asset.glb --expires-in 3600)
   # Or use the public HTTPS URL if the bucket is public:
   # URL="https://<bucket>.s3.amazonaws.com/tmp/asset.glb"

   # 2. Download inside the Colab runtime
   colab exec -s job "curl -fSL '$URL' -o /content/asset.glb && ls -lh /content/asset.glb"
   ```
   *(If `aws` CLI credentials are missing or invalid, ask the user for a valid S3 bucket/credentials or a public/presigned download URL instead of attempting a direct `colab upload`.)*

## 3. Recipes

```bash
# One-shot ephemeral job (spins up VM, executes, tears down VM)
colab run --gpu T4 train.py --epochs 10 | tee run.log

# Ephemeral with keep-alive (inspect after finish)
colab run --gpu T4 --keep -s worker script.py

# Persistent session lifecycle (state persists between exec calls)
colab new -s job --gpu T4
colab install -s job torch transformers
colab upload -s job ./small_config.json /content/small_config.json   # <= 10 MB only
colab exec -s job -f train.py | tee train.log
colab download -s job /content/model.pt ./model.pt
colab stop -s job

# Piped stdin / inline execution
echo 'import torch; print(torch.cuda.get_device_name(0))' | colab exec -s job

# Notebook execution (writes output to <name>_output.ipynb)
colab exec -s job -f notebook.ipynb

# Save plots directly to local file
colab exec -s job -f plot.py --output-image plot.png

# Parallel T4/L4 workers for slow rendering / sharded jobs (3-4 instances)
for i in 1 2 3 4; do
  colab run --gpu T4 -s "render-$i" render.py --shard "$i" --total 4 | tee "render-$i.log" &
done
wait
```

## 4. Rules & Gotchas

- **Default to `--gpu T4`:** `H100`, `A100`, and `G4` currently fail with `ColabRequestError ... Service Unavailable`. Use `--gpu T4` (or `--gpu L4` only if needed and available).
- **Parallel T4/L4 instances:** For slow rendering or embarrassingly parallel jobs, you can run 3–4 parallel `--gpu T4` or `--gpu L4` instances with distinct session names (`-s render-1`..`render-4`). Watch for `TooManyAssignmentsError` (concurrent VM quota) and ensure every worker cleans up (`colab run` or `colab stop -s <name>`).
- **10 MB upload cap:** Never directly `colab upload` files > 10 MB (or `.glb`/weights > 50 MB). Stage on S3 (public or presigned URL) and fetch inside Colab with `curl -fSL`.
- **Always name sessions:** Pass `-s <name>` on `new`/`exec`/`stop`. Omitted names generate random hex IDs.
- **State persists:** Variables and imports survive between `colab exec` calls within the same session. Reset with `colab restart-kernel -s <name>`.
- **Always clean up:** Idle VMs burn units. Always call `colab stop -s <name>`. Prefer `colab run` for self-cleaning jobs.
- **Unbuffered logging:** Always pipe through `| tee output.txt` for long runs to prevent stdout block-buffering.
- **Paths:** Remote working directory is `/content`. Use absolute `/content/...` paths for file operations.
- **Quota/503 errors:** Accelerator unavailable or out of quota → fallback to `--gpu T4` or default CPU. Unrecognized `--gpu` values silently default to A100.
