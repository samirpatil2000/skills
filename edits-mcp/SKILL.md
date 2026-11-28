---
name: edits-mcp
description: >
  Control and automate the Edits video editor via its local HTTP MCP server (`edits`).
  Use when opening/creating video projects, inspecting timelines, adding media,
  trimming/splitting clips, generating captions, applying filters/effects, and exporting.
---

# Edits MCP

Automate the **Edits** (BaselMac) video editing app on macOS via its embedded HTTP MCP server (`edits`).

## 1. Connection & Invocation

- **MCP Server Name:** `edits`
- **Endpoint:** `http://127.0.0.1:19501/mcp`
- **Auth Header:** `Authorization: Bearer YE2xMxF5d_drrd__lyjmYjRI_AOEJLcJ5B-59xwhAHw`

### Invocation Methods

**Antigravity:**
```python
call_mcp_tool(
    ServerName="edits",
    ToolName="appState",
    Arguments={}
)
```

**Direct HTTP / curl (from shell scripts or outside agents):**
```bash
curl -s -X POST http://127.0.0.1:19501/mcp \
  -H "Authorization: Bearer YE2xMxF5d_drrd__lyjmYjRI_AOEJLcJ5B-59xwhAHw" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"appState","arguments":{}}}'
```

---

## 2. Core Workflow & Screen Awareness

The toolset follows the app's current screen:

1. **Always check screen state first:**
   - Call `appState`.
   - Returns `"screen": "home"` (project selection) or `"screen": "editor"` (active timeline).

2. **When on `home` screen:**
   - `projects`: List available projects (`id`, `name`, `modified`).
   - `openProject(name="...")` or `openProject(id="...")`: Open an existing project.
   - `newProject(name="...")`: Create and open a new project.
   - `importMcomp(path="...")`: Import a `.mcomp` archive.

3. **When in `editor` screen:**
   - Call `getAllElements` to inspect all clips, tracks, and timing.
   - Call `getPlayhead` to check the current playhead position.

---

## 3. Essential Recipes

### Timeline Navigation & Playback
```json
// Seek to 10.5 seconds
{"name": "seek", "arguments": {"seconds": 10.5}}

// Play or pause
{"name": "play", "arguments": {}}
{"name": "pause", "arguments": {}}

// Frame step (+5 frames forward, -5 backward)
{"name": "step", "arguments": {"frames": 5}}
```

### Media Import
```json
// Add video/photo (goes to main track at playhead) or audio (starts at 0 or track end)
{"name": "addMedia", "arguments": {"path": "/Users/.../video.mp4"}}

// Add animated GIF at playhead
{"name": "addGif", "arguments": {"path": "/Users/.../sticker.gif"}}
```

### Trimming & Cutting
```json
// Split clip at current playhead or specific time
{"name": "split", "arguments": {"time": 4.2}}

// Trim content before or after playhead on selected / active clip
{"name": "trimStart", "arguments": {}}
{"name": "trimEnd", "arguments": {}}
```

### Text & Titles
```json
// Insert text element
{"name": "addText", "arguments": {
  "text": "Intro Title",
  "startSeconds": 0.0,
  "durationSeconds": 3.0
}}

// Apply style preset and animation
{"name": "applyTextPreset", "arguments": {"name": "Bold Title"}}
{"name": "setTextAnimation", "arguments": {"animation": "fade_in"}}
```

### AI Captions & Transcription
```json
// Auto-generate timed captions from speech recognition
{"name": "generateCaptions", "arguments": {"style": "Yellow Highlight"}}

// Inspect or edit captions
{"name": "captions", "arguments": {}}
{"name": "editCaption", "arguments": {"id": "<caption_id>", "text": "Corrected text"}}
```

### Filters, Effects, and Color
```json
// Discover available catalogs
{"name": "listCatalog", "arguments": {"kind": "filter"}}
{"name": "listCatalog", "arguments": {"kind": "videoEffect"}}

// Apply to selected clip
{"name": "applyFilter", "arguments": {"filter": "warm"}}
{"name": "applyEffect", "arguments": {"effect": "film_grain"}}
```

### Audio & Voiceover
```json
// Volume & noise suppression
{"name": "setSound", "arguments": {"volumeDb": 0.0, "reduceNoise": 50, "enhanceVoice": 75}}

// Transcribe clip audio for cut points
{"name": "transcribeClip", "arguments": {"id": "<clip_id>"}}
```

### Project Export
```json
// Close project back to home
{"name": "closeProject", "arguments": {}}

// Export .mcomp project backup
{"name": "exportMcomp", "arguments": {"path": "/Users/.../backup.mcomp"}}
```

---

## 4. Conventions

- **Time:** Seconds as float (`startSeconds`, `durationSeconds`, `seconds`).
- **Canvas Coordinates:** Normalized `0.0`–`1.0`, top-left origin `(0, 0)`, `+y` down. Coordinates specify element center.
- **Colors:** Hex string (`#RRGGBB` or `#RRGGBBAA`).
- **Rotation:** Degrees clockwise.
