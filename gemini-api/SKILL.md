---
name: gemini-api
description: Use the Google Gemini API and Nano Banana 3 (`gemini-nano-banana-3`) via REST with `$GEMINI_API_KEY` for text/reasoning, fast bounding-box JSON (`gemini-3.5-flash-lite`), PBR map extraction (albedo, normal, roughness, rainbow metric depth), instance segmentation, visual callouts, transparent RGBA PNGs, `SVG_LAYERING`, TTS, Lyria music, embeddings, `/v1beta/interactions`, and `/v1beta/decisions`.
---

# Gemini API & Nano Banana 3

> **Auth:** `$GEMINI_API_KEY` (Google AI Studio `AQ.` auth key, replaces `AIza...`) via `x-goog-api-key` header or `?key=` · **Base:** `https://generativelanguage.googleapis.com` (`v1beta`: 75 models, `v1`: 34) · **Verified:** 2027-01-01

## 1. Token & API Matrix

| Endpoint / Family | Status | Key Detail |
|---|---|---|
| `x-goog-api-key` / `?key=` (`v1`, `v1beta`, `v1alpha`) | **200** | Works; Vertex AI (`403`) & Bearer (`401`) blocked |
| Text / Reasoning (`gemini-3.1/3.5/3.8-flash*`, `3.1-pro-preview`, `4-carbon/neon/hydrogen/helium`, `gemma-4-*`) | **200** | `2.5-flash`, `2.5-pro`, `4-argon` → **404** (retired for new users) |
| **All 6 Nano Banana** (`nano-banana-3`, `nano-banana-2.1`, `3-pro-image`, `3.1-flash-image`, `3.1-flash-lite-image`, `2.5-flash-image`) | **200** | NB3 also verified: `background: "transparent"` (RGBA PNG) & `task: "SVG_LAYERING"` |
| TTS (`2.5-flash-preview-tts`, `3.1-flash-tts-preview`, `3.8-flash(-lite)-tts`) | **200** | `2.5/3.1` → PCM 24kHz; `3.8*` → `audio/wav` |
| Music (`lyria-3-clip-preview`, `lyria-3.5`, `lyria-4`) | **200** | Returns `audio/mpeg` + text |
| Embeddings (`gemini-embedding-001`, `gemini-embedding-2`) | **200** | 3072-dim vectors |
| `/v1beta/interactions` (`gemini-omni-1.2-flash`, `3.5-flash-lite`) | **200** | Required for `gemini-omni-*` (`:generateContent` returns `400`) |
| `/v1beta/decisions` (`gemini-decision-1`, `gemini-decision-2`) | **200** | Typed answer + confidence, `0` output tokens |
| Tools (`google_search`, `responseSchema`, `code_execution`) | **200** | Plus `/files`, `/cachedContents`, `/batches` |
| `imagen-*`, `veo-*`, `/tunedModels`, `/corpora`, `/operations` | **404 / 401 / 501** | Not accessible on this key |

*(Catalog-only, untested: `bidiGenerateContent` Live/Translate models, `antigravity-preview-*`, `deep-research-*`, `robotics-er-2-*`, `computer-use-*`.)*

## 2. Model Choice & Verified Benchmarks (1K, 16:9)

| Task | Model | Observed Latency & Behavior |
|---|---|---|
| **Base image generation** | `gemini-nano-banana-3` | ~6.4s at `1K`, `16:9` |
| **Bounding-box JSON** | `gemini-3.5-flash-lite` | Fastest (**~1.8s**). Tight `box_2d` `[ymin, xmin, ymax, xmax]` (0–1000) |
| **Visual Callouts** | `gemini-nano-banana-3` | ~15.8s. Crisp leader lines & accurate material notes; zero photo drift |
| **Normal Map (camera-space)** | `gemini-nano-banana-3` | ~22.0s. Pixel-locked geometry down to fine surface detail |
| **Delighted Albedo** | `gemini-nano-banana-3` | ~28.9s. Window specular & cast shadows cleanly stripped; flat diffuse preserved |
| **Depth: Rainbow vs Grayscale** | `gemini-nano-banana-3` | **Rainbow (~17.2s) beats grayscale (~23.6s).** Grayscale clips foreground to white; *Vision Banana* rainbow keeps full near-to-far precision |
| **Instance Segmentation** | `gemini-nano-banana-3` | ~38.3s. Clean solid colors on pure black, separates fine parts |
| **PBR Roughness Map** | `gemini-nano-banana-3` | ~20.1s. Physically sensible (`black=smooth`, `white=matte`) |

## 3. *Vision Banana* (`arXiv:2604.20329`) & Prompt Contracts

Lightweight instruction-tuning on **Nano Banana Pro** unlocks dense 2D/3D perception as **pixel-aligned RGB images** steered by text prompts (matching or beating SAM / Depth Anything / NYUv2 specialists while preserving image generation).

- **Why rainbow depth:** `(black → red → yellow → green → cyan → blue → violet → white)` avoids 8-bit grayscale clipping and encodes far ranges (up to 500 m) cleanly.
- **Exact paper prompts:**
  - Depth: `"Predict the metric depth of this scene as an image. Visualized in the rainbow (black-red-yellow-green-cyan-blue-violet-white) color palette."`
  - Normals: `"Generate a surface normal map of the input image."` / `"Predict the surface normal of this scene."`
- **RGB-contract prompting:** Always specify exact color encoding so downstream decoding is deterministic:
  - Depth → `rainbow (black-red-yellow-green-cyan-blue-violet-white)`
  - Normals → `XYZ-to-RGB` / `#8080FF` flat-facing
  - Segmentation → `solid distinct colors on pure black`
  - Roughness → `black=smooth / white=matte`

## 4. Production Workflows

| Use Case | Pipeline |
|---|---|
| **Single-image → PBR set** | Feed photo/render to NB3 → extract **delighted Albedo**, **camera/tangent Normal**, **Roughness**, **Height/Depth**, **AO**, **Metallic** → pack ORM channels → plug into Blender Principled BSDF / Unreal / Unity |
| **Tileable orthographic textures** | Prompt seamless 1:1 flat-lit surface → derive matching normals & depth for parallax/displacement without photogrammetry |
| **2D plate relighting** | Decompose static photo into Albedo + Normal + Depth + Roughness → relight dynamically in WebGL/game engines without 3D modeling |
| **Segmentation / synthetic annotation** | Zero-shot solid-color masks on black → decode deterministically to COCO RLE / training masks; pair with `gemini-3.5-flash-lite` `box_2d` JSON for fast labeling |
| **Game UI / Live2D / Sprites** | `background: "transparent"` RGBA PNG + `task: "SVG_LAYERING"` for clean cutouts & editable layered vectors; up to 14 reference images for style/character lock |
| **Hard mask inpainting / upscaling** | Lossless PNG `mask` (white=edit, black=keep) + opaque `base_image`; `imageConfig.task: "UPSCALE"` up to **8K** (~67 MP) |

## 5. Gotchas (Verified)

1. **`imageConfig.outputMimeType` fails on `v1beta` REST:** Returns `400 Unknown name`. Omit it on `:generateContent` (NB3 returns JPEG by default, or PNG when `background: "transparent"` / `SVG_LAYERING`).
2. **Forbidden NB3 / NB2.1 params:** Do **not** pass `temperature`, `topP`, `topK`, `seed`, `logprobs`, or `responseLogprobs` (`400 INVALID_ARGUMENT`).
3. **Multi-turn editing:** Always echo `thoughtSignature` verbatim in REST history if returned, or the next turn throws `400`.
4. **Pick the right model for annotation:** Use **`gemini-3.5-flash-lite`** for fast JSON bounding boxes (~1.8s), **`gemini-nano-banana-3`** for pixel-accurate segmentation masks, visual callouts, PBR maps, layers, and transparency.
5. **Model routing:** `gemini-2.5-flash`, `gemini-2.5-pro`, and `gemini-4-argon` return `404` on new keys; `gemini-omni-*` requires `/v1beta/interactions` (not `:generateContent`).
