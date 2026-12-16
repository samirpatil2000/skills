# Headless Blender on Kaggle CLI (T4 ×2)

Run headless Blender 3D rendering on Kaggle **GPU T4 ×2** (**2× NVIDIA Tesla T4 16 GB VRAM**, **4 vCPU**, **31 GiB RAM**, **2.5 TB `/tmp`**, **20 GB `/kaggle/working`**) for both **EEVEE (Vulkan / OpenGL EGL)** and **Cycles (OptiX / CUDA)**.

> **Why Kaggle over Colab T4 for heavy scenes:** Colab standard T4 only has 12 GB RAM and OOMs on large `.blend` files (~500 MB+). Kaggle T4 ×2 gives **31 GiB RAM**, **2× T4 GPUs**, faster 4-vCPU shader compilation, and **30h/week free GPU quota**.

---

## 1. Verified Live Benchmarks (2026-12-16, Blender 5.1.2, Kaggle T4 ×2)

1920×1080, 64 samples, EEVEE Raytracing ON, metallic + transmissive glass scene (driver `580.178.04`, CUDA `13.0`):

| Backend | Hardware Used | Frame 1 (Cold + Shader Compile) | Frame 2 (Warm) | Recommendation |
|---|---|---:|---:|---|
| **EEVEE Vulkan (`--gpu-backend vulkan`)** | **NVIDIA Tesla T4 (`580.178.04`)** | **16.80 s** | **3.44 s/frame** | **Default for EEVEE** (2.5× faster shader compile) |
| EEVEE OpenGL/EGL (`--gpu-backend opengl`) | NVIDIA Tesla T4 (`580.178.04`) | 42.01 s | 3.63 s/frame | Fallback if a scene hits a Vulkan shader quirk |
| Default (no ICD manifests) | Mesa CPU fallback (`EGL_BAD_MATCH`) | Broken / hangs | Unusable | Always write NVIDIA ICD JSONs first |

---

## 2. Headless EEVEE Setup (Mandatory NVIDIA ICD Fix)

Kaggle's GPU container (`gcr.io/kaggle-gpu-images/python`) mounts the full NVIDIA graphics stack (`libGLX_nvidia.so.0`, `libEGL_nvidia.so.0`, `libnvidia-glcore.so`, `libnvoptix.so.1`) under **`/usr/local/nvidia/lib64/`**, which is already on `LD_LIBRARY_PATH`. However, `/usr/share/glvnd/egl_vendor.d/` only ships `50_mesa.json` and `/usr/share/vulkan/icd.d/nvidia_icd.json` is missing.

Writing both ICD manifests with bare sonames (`libGLX_nvidia.so.0` / `libEGL_nvidia.so.0`) works across both **Kaggle** (`/usr/local/nvidia/lib64`) and **Colab** (`/usr/lib64-nvidia`):

```python
import json, os, subprocess
from pathlib import Path

BLENDER_VER = "5.1.2"
BLENDER_URL = f"https://download.blender.org/release/Blender5.1/blender-{BLENDER_VER}-linux-x64.tar.xz"
BLENDER = f"/tmp/blender-{BLENDER_VER}-linux-x64/blender"

def sh(cmd, env=None):
    print(f">>> {cmd}", flush=True)
    subprocess.run(cmd, shell=True, check=True, env=env)

# 1. Install portable Blender into /tmp (keeps 20 GB /kaggle/working clean; ~38s total)
if not Path(BLENDER).exists():
    sh(f"curl -fsSL '{BLENDER_URL}' -o /tmp/b.tar.xz && tar -xf /tmp/b.tar.xz -C /tmp && rm -f /tmp/b.tar.xz")
    sh("apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq libegl1 libvulkan1")

# 2. Wire NVIDIA Vulkan + EGL ICD manifests
Path("/usr/share/vulkan/icd.d").mkdir(parents=True, exist_ok=True)
Path("/usr/share/vulkan/icd.d/nvidia_icd.json").write_text(json.dumps({
    "file_format_version": "1.0.0",
    "ICD": {"library_path": "libGLX_nvidia.so.0", "api_version": "1.3.289"},
}))
Path("/usr/share/glvnd/egl_vendor.d").mkdir(parents=True, exist_ok=True)
Path("/usr/share/glvnd/egl_vendor.d/10_nvidia.json").write_text(json.dumps({
    "file_format_version": "1.0.0",
    "ICD": {"library_path": "libEGL_nvidia.so.0"},
}))

# 3. Stage .blend (from S3 presigned URL or mounted /kaggle/input/<dataset>/)
# sh("curl -fsSL '<PRESIGNED_URL>' -o /tmp/scene.blend")
BLEND_FILE = "/kaggle/input/my-scene-dataset/scene.blend"  # or /tmp/scene.blend

# 4. Render frames to /tmp/frames (2.5 TB space) using Vulkan EEVEE
env = os.environ.copy()
env["VK_ICD_FILENAMES"] = "/usr/share/vulkan/icd.d/nvidia_icd.json"
env["VK_DRIVER_FILES"] = "/usr/share/vulkan/icd.d/nvidia_icd.json"
env["__EGL_VENDOR_LIBRARY_FILENAMES"] = "/usr/share/glvnd/egl_vendor.d/10_nvidia.json"

Path("/tmp/frames").mkdir(parents=True, exist_ok=True)
sh(
    f"'{BLENDER}' -b '{BLEND_FILE}' --gpu-backend vulkan -E BLENDER_EEVEE "
    f"-o /tmp/frames/frame_#### -s 1 -e 240 -a",
    env=env,
)

# 5. Encode final MP4 (or tarball) into /kaggle/working/ (20 GB limit)
sh(
    "ffmpeg -y -framerate 24 -pattern_type glob -i '/tmp/frames/frame_*.png' "
    "-c:v libx264 -pix_fmt yuv420p -crf 17 -movflags +faststart /kaggle/working/render.mp4"
)
```

Dispatch with `kaggle_run.py`:

```bash
python3 ~/.gemini/config/skills/kaggle-cli/scripts/kaggle_run.py \
  --gpu T4 --slug eevee-shot01 --dataset samirpatil10/my-scene-dataset \
  --timeout 7200 --out ./renders ./render_eevee.py --cleanup
```

---

## 3. Headless Cycles on Dual T4 (OptiX / CUDA)

Kaggle T4 ×2 exposes both GPUs (`libnvoptix.so.1` + `libcuda.so.1`). Pass a `-P enable_cycles.py` script to bind Cycles to **both** Tesla T4s simultaneously:

```python
import bpy

def enable_cycles_dual_gpu(prefer_optix=True):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    cprefs = bpy.context.preferences.addons['cycles'].preferences

    for dev_type in (('OPTIX', 'CUDA') if prefer_optix else ('CUDA', 'OPTIX')):
        try:
            cprefs.compute_device_type = dev_type
            cprefs.get_devices()
            if any(d.type != 'CPU' for d in cprefs.devices):
                break
        except Exception:
            pass

    for d in cprefs.devices:
        d.use = (d.type != 'CPU')

    scene.cycles.device = 'GPU'
    print(f"Cycles devices ({cprefs.compute_device_type}): {[d.name for d in cprefs.devices if d.use]}", flush=True)

enable_cycles_dual_gpu()
```

---

## 4. Papercuts & Known Gotchas

| Papercut | Symptom / Failure | Fix / Solution |
|---|---|---|
| **Missing NVIDIA ICD Manifests** | Blender EEVEE prints `EGL_BAD_MATCH` or silently falls back to slow Mesa CPU `llvmpipe`. | Always write `/usr/share/vulkan/icd.d/nvidia_icd.json` (`libGLX_nvidia.so.0`) and `/usr/share/glvnd/egl_vendor.d/10_nvidia.json` (`libEGL_nvidia.so.0`) and export `VK_ICD_FILENAMES` / `VK_DRIVER_FILES` / `__EGL_VENDOR_LIBRARY_FILENAMES`. |
| **Blender 4.x vs 5.x EEVEE Engine ID** | `-E BLENDER_EEVEE_NEXT` fails on Blender 5.x; `-E BLENDER_EEVEE` fails on 4.2–4.5. | Pin the downloaded Blender version to match your local `/Applications/Blender.app` (`5.1.2` -> `-E BLENDER_EEVEE`; `4.2–4.5` -> `-E BLENDER_EEVEE_NEXT`). |
| **`/kaggle/working` 20 GB Limit** | Kernel fails with `No space left on device` when rendering hundreds of uncompressed PNG/EXR frames directly into `/kaggle/working`. | Render raw frames to `/tmp/frames` (2.5 TB available), then encode to `/kaggle/working/render.mp4` via `ffmpeg` or upload frames straight to S3. |
| **Missing Textures / Pink Shaders** | Linked local textures don't exist in the Kaggle container. | Run `File → External Data → Pack Resources` in Blender before uploading the `.blend` to S3 or a Kaggle Dataset. |
| **Outdated `apt-get install blender`** | Installs ancient Ubuntu repo Blender lacking 5.x EEVEE Vulkan & OptiX support. | Always download the official Linux `.tar.xz` from `download.blender.org` into `/tmp/` (~27s on Kaggle). |
| **Multi-GPU EEVEE Scaling** | A single Blender EEVEE process renders on 1 GPU (`[0] Tesla T4`) even on T4 ×2. | For long animations, either launch 2–3 sharded Kaggle kernels with distinct slugs (each rendering a disjoint `-s`/`-e` frame range) or check `--debug-gpu` device ordering before pinning two processes inside one kernel. |
| **No Live Logs While Running** | `kaggle kernels logs` returns empty until the batch kernel completes. | For renders > 20 min, print frame timestamps and optionally upload periodic progress markers or finished frame batches to S3 so progress is visible mid-run. |
