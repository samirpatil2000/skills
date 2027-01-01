# Agent Skills (Codex / Claude Code / Antigravity / Pi / Hermes)

A curated collection of custom agent skills for sharper engineering, product thinking, planning, execution, documentation, and interface design.

This repository is built for people who want their AI coding assistant to behave less like a generic chatbot and more like a reliable collaborator with clear modes, strong taste, and task-specific judgment.

## Why This Repo Exists

Most AI assistants are capable, but their behavior is often too broad. A good skill gives the assistant a sharper operating mode:

- when to trigger
- how to think
- what to avoid
- what output format to use
- where to push back
- when to act and when to stay read-only

These skills turn repeated working styles into reusable instructions.

## Skill Catalog

| Skill | Purpose | File |
| --- | --- | --- |
| `senior-engineer-brainstorm` | Turns rough feature ideas into production-minded technical approaches, architecture options, risks, and implementation prompts. | [`senior-engineer-brainstorm/SKILL.md`](senior-engineer-brainstorm/SKILL.md) |
| `skill-ceo-review` | Reviews skill ideas through a founder/product lens before testing, with emphasis on scope, trigger quality, and ambition. | [`skill-ceo-review/SKILL.md`](skill-ceo-review/SKILL.md) |
| `jamming` | Collaborative thinking mode that reflects, maps knowns vs unknowns, asks one sharp question, and avoids premature answers. | [`jamming/SKILL.md`](jamming/SKILL.md) |
| `caveman` | Ultra-compressed communication mode for reducing token usage while preserving technical accuracy. | [`caveman/SKILL.md`](caveman/SKILL.md) |
| `plan` | Strict read-only planning mode for observing, scoping, and proposing next steps without modifying files. | [`plan/SKILL.md`](plan/SKILL.md) |
| `supermemory-search` | Searches a personal Supermemory knowledge base when the user asks to recall saved knowledge. | [`supermemory-fetch.md`](supermemory-fetch.md) |
| `clean-code` | Reviews and refactors code for readability, maintainability, naming, structure, and reduced complexity. | [`clean-code/SKILL.md`](clean-code/SKILL.md) |
| `execute` | Action mode for moving from planning into implementation, verification, and delivery. | [`execute/SKILL.md`](execute/SKILL.md) |
| `ask` | Answer-only mode for direct questions, with no edits or state-changing commands. | [`ask/SKILL.md`](ask/SKILL.md) |
| `interface-design` | Product interface design skill for dashboards, tools, settings pages, SaaS apps, and data-heavy workflows. | [`interface-design/SKILL.md`](interface-design/SKILL.md) |
| `steve-jobs-thinking` | Product taste mode focused on ruthless simplicity, user experience, and opinionated design decisions. | [`steve-jobs-thinking/SKILL.md`](steve-jobs-thinking/SKILL.md) |
| `the-razor` | Critical thinking engine that stress-tests arguments using Occam's, Sagan, Hitchens's, and Alder's razors. | [`the-razor/SKILL.md`](the-razor/SKILL.md) |
| `opencode-fusion` | Multi-model parallel execution, judge analysis, and synthesis — OpenRouter Fusion-style workflows via OpenCode CLI. | [`opencode-fusion/SKILL.md`](opencode-fusion/SKILL.md) |
| `debug-issue` | Systematic debugger for finding root causes. Generates hypotheses, suggests fixes, and provides verification paths for any broken code or unexpected behavior. | [`debug-issue/SKILL.md`](debug-issue/SKILL.md) |
| `terminal` | Executes user-provided shell commands as-is and returns raw output without commentary. | [`terminal/SKILL.md`](terminal/SKILL.md) |
| `align` | Interactive interview mode to resolve design decisions, clarify requirements, and eliminate ambiguity. | [`align/SKILL.md`](align/SKILL.md) |
| `seedance-prompt-en` | Write effective prompts for Jimeng Seedance 2.0 multimodal AI video generation. | [`seedance-prompt-en/SKILL.md`](seedance-prompt-en/SKILL.md) |
| `reddit-post-builder` | Turn real work the user has actually done into a Reddit post for r/ClaudeCode, r/ClaudeAI, r/codex, r/ChatGPTCoding, or r/cursor. | [`reddit-post-builder/SKILL.md`](reddit-post-builder/SKILL.md) |
| `log-papercuts` | Record small, non-blocking friction directly in `PAPERCUTS.md` at workspace root in the moment, and read before starting sessions. Pure file edits; no scripts or commands executed. (Alias: `papercut`). | [`log-papercuts/SKILL.md`](log-papercuts/SKILL.md) |
| `blueprint` | Full project scoping — combines codebase survey, architecture design, UI simplicity, and requirement interrogation before any code is written. | [`blueprint/SKILL.md`](blueprint/SKILL.md) |
| `wdyt` | Give a real, opinionated verdict on an idea, feature, or approach — accurate vs. best, what's missing, steelman opposition, and brief evidence. | [`wdyt/SKILL.md`](wdyt/SKILL.md) |
| `ai-paper-reader` | In-depth analysis of AI papers, generating publish-ready professional reading notes with formulas, architecture, and Q&A. | [`ai-paper-reader/SKILL.md`](ai-paper-reader/SKILL.md) |
| `simple-writing` | Write in Simplified Technical English (ASD-STE100). Short sentences, approved words, active voice, no ambiguity. | [`simple-writing/SKILL.md`](simple-writing/SKILL.md) |
| `claude-cli` | Delegate tasks to the locally installed Claude Code CLI with automated model selection (Opus 5.6, Sonnet, Haiku; Fable opt-in only), effort tiering (low to max), and Ultracode multi-agent workflows. | [`claude-cli/SKILL.md`](claude-cli/SKILL.md) |
| `codex-cli` | Delegate tasks to the locally installed OpenAI Codex CLI with reasoning tiers (low to ultra), native image generation, and vision support. | [`codex-cli/SKILL.md`](codex-cli/SKILL.md) |
| `execute-process` | Action mode with process watchdog and timeout guards to prevent silent hangs in AI CLIs and long-running scripts. | [`execute-process/SKILL.md`](execute-process/SKILL.md) |
| `slack-notify` | Send structured, color-coded notifications and alerts to Slack channels via incoming webhook. | [`slack-notify/SKILL.md`](slack-notify/SKILL.md) |
| `sleep-on-done` | Put macOS to sleep once a task or workflow completes using `pmset sleepnow`. | [`sleep-on-done/SKILL.md`](sleep-on-done/SKILL.md) |
| `quick-decision` | Delegates closed-ended decisions to Levanto Sage (~150ms): command safety gates, tool routing, triage, and visual pass/fail checks for Blender / three.js renders. | [`quick-decision/SKILL.md`](quick-decision/SKILL.md) |
| `opencode-cli` | Delegate tasks to OpenCode Zen API and CLI with multi-protocol auto-routing across DeepSeek, Kimi K3, Gemini 4 Argon, and Qwen. | [`opencode-cli/SKILL.md`](opencode-cli/SKILL.md) |
| `colab-cli` | Run code on Google Colab CPU, GPU (T4, L4, A100, H100), and TPU (v5e1, v6e1) runtimes via `colab`. | [`colab-cli/SKILL.md`](colab-cli/SKILL.md) |
| `cog-replicate` | Package ML models with Replicate Cog and push to Replicate — toolchain setup, `cog.yaml`, `predict.py`, large weights with `pget`, gated HF weights, local testing, and API verification. | [`cog-replicate/SKILL.md`](cog-replicate/SKILL.md) |
| `tripo-cli` | Generate and process 3D assets with Tripo3D CLI and Blender — modular sub-asset decomposition, PBR texturing, rigging, animation, and retopology. | [`tripo-cli/SKILL.md`](tripo-cli/SKILL.md) |
| `orchestrator` | Orchestrate complex, multi-step tasks by planning, delegating each subtask to the cheapest capable model tier, verifying results, and integrating final output. | [`orchestrator/SKILL.md`](orchestrator/SKILL.md) |
| `edits-mcp` | Control and automate the Edits video editor via its local HTTP MCP server — project management, timeline playback, media import, clipping, captions, and effects. (Alias: `edits`). | [`edits-mcp/SKILL.md`](edits-mcp/SKILL.md) |
| `doc-director` | Judge, direct, or critique interview-led documentary scenes, rough cuts, scripts, and archives against top documentary standards and truth gates. | [`doc-director/SKILL.md`](doc-director/SKILL.md) |
| `animation-director-qc` | Direct, plan, review, critique, or score animations, film shots, and generated videos with a cinematic checklist, mismatch checks, and 100-point rubric. | [`animation-director-qc/SKILL.md`](animation-director-qc/SKILL.md) |
| `qa-gate` | Finish any task unattended to top-1% quality: a reference agent sets the bar, two external CLI reviewers independently test the real output, maker and QA debate fixes, and the loop runs until it passes. | [`qa-gate/SKILL.md`](qa-gate/SKILL.md) |
| `kaggle-cli` | Run batch GPU (T4 x2), TPU (v5e-8), and CPU jobs, manage private datasets, and execute headless Blender EEVEE/Cycles renders on Kaggle via `kaggle`. | [`kaggle-cli/SKILL.md`](kaggle-cli/SKILL.md) |
| `cinematography-director` | Choose, plan, critique, or score camera angles, shots, and coverage for a clip or sequence: 2-3 tested approaches, a second-by-second shot plan, and a 100-point score. | [`cinematography-director/SKILL.md`](cinematography-director/SKILL.md) |
| `feedback` | Get two independent expert reviews from the best available external CLI models, then consolidate them into verified, prioritized recommendations. Used by `qa-gate` for each review pass. | [`feedback/SKILL.md`](feedback/SKILL.md) |
| `video-to-mocap-prompt` | Write AI video prompts whose output will be motion-captured (SAM 3D Body, GVHMR, Rokoko Video, Move.ai, DeepMotion): locked camera, grid studio, full-body framing, timed beats. | [`video-to-mocap-prompt/SKILL.md`](video-to-mocap-prompt/SKILL.md) |
| `modal-cli` | Run serverless CPU/GPU (T4, L4, A10G, L40S, A100, RTX-PRO-6000, H100, H200, B200, B300) jobs, parallel fan-outs, sandboxes, and endpoints on Modal via `modal`. | [`modal-cli/SKILL.md`](modal-cli/SKILL.md) |
| `gemini-api` | Use the Google Gemini API and Nano Banana 3 (`$GEMINI_API_KEY`) for text/reasoning, fast bbox JSON, PBR map extraction, rainbow metric depth, segmentation, transparent PNGs, `SVG_LAYERING`, TTS, Lyria, embeddings, interactions, and decisions. | [`gemini-api/SKILL.md`](gemini-api/SKILL.md) |


## Repository Structure

```text
.
├── README.md
├── ai-paper-reader/
│   ├── SKILL.md
│   └── scripts/
│       └── extract_figures.py
├── align/
│   └── SKILL.md
├── ask/
│   └── SKILL.md
├── blueprint/
│   └── SKILL.md
├── caveman/
│   └── SKILL.md
├── clean-code/
│   └── SKILL.md
├── debug-issue/
│   └── SKILL.md
├── execute/
│   └── SKILL.md
├── interface-design/
│   ├── SKILL.md
│   └── references/
├── jamming/
│   └── SKILL.md
├── log-papercuts/
│   └── SKILL.md
├── plan/
│   └── SKILL.md
├── reddit-post-builder/
│   ├── SKILL.md
│   └── references/
│       ├── formats.md
│       ├── sub-cheatsheet.md
│       ├── titles.md
│       └── voice.md
├── seedance-prompt-en/
│   └── SKILL.md
├── senior-engineer-brainstorm/
│   └── SKILL.md
├── skill-ceo-review/
│   └── SKILL.md
├── steve-jobs-thinking/
│   └── SKILL.md
├── the-razor/
│   └── SKILL.md
├── opencode-fusion/
│   ├── SKILL.md
│   └── run_fusion.sh
├── terminal/
│   └── SKILL.md
├── wdyt/
│   └── SKILL.md
├── simple-writing/
│   └── SKILL.md
├── claude-cli/
│   └── SKILL.md
├── codex-cli/
│   └── SKILL.md
├── execute-process/
│   ├── SKILL.md
│   └── scripts/
│       └── run_guarded.sh
├── slack-notify/
│   ├── SKILL.md
│   └── scripts/
│       └── slack-notify.sh
├── sleep-on-done/
│   └── SKILL.md
├── quick-decision/
│   ├── SKILL.md
│   └── scripts/
│       └── decision.sh
├── opencode-cli/
│   ├── SKILL.md
│   └── scripts/
│       └── opencode-cli.sh
├── colab-cli/
│   └── SKILL.md
├── cog-replicate/
│   ├── SKILL.md
│   ├── references/
│   │   ├── errors.md
│   │   ├── optimizations.md
│   │   └── patterns.md
│   └── scripts/
│       ├── http_predict.py
│       ├── push_detached.sh
│       ├── run_replicate.py
│       ├── telemetry.py
│       └── wsl_setup.sh
├── tripo-cli/
│   ├── README.md
│   └── SKILL.md
├── orchestrator/
│   └── SKILL.md
├── edits-mcp/
│   └── SKILL.md
├── doc-director/
│   └── SKILL.md
├── animation-director-qc/
│   └── SKILL.md
├── qa-gate/
│   └── SKILL.md
├── kaggle-cli/
│   ├── SKILL.md
│   ├── references/
│   │   └── blender.md
│   └── scripts/
│       └── kaggle_run.py
├── cinematography-director/
│   └── SKILL.md
├── feedback/
│   └── SKILL.md
├── video-to-mocap-prompt/
│   └── SKILL.md
├── modal-cli/
│   └── SKILL.md
├── gemini-api/
│   └── SKILL.md
└── supermemory-fetch.md
```

## How To Use

Each skill is self-contained. Open the relevant `SKILL.md`, review the trigger description at the top, and place the skill in your agent's skills directory or adapt it for your local setup.

## 💡 Personal Usage Guide: What to Use When

While there are many skills here, my typical workflow relies heavily on these core skills:

- **`jamming`**: Use when the idea is fuzzy and I just want to brainstorm architecture or strategy together. (Thinking Phase)
- **`align`**: Use when I think I know what I want to build, but need you to interrogate me and lock in the requirements/edge cases. (Requirement Phase)
- **`plan`**: Use when the requirements are set and I need a step-by-step roadmap of the codebase before writing code. (Scoping Phase)
- **`steve-jobs-thinking`**: Use when working on UI/UX changes to ensure ruthless simplicity, great taste, and a user-obsessed design. (Design Phase)
- **`debug-issue`**: Use whenever there's a bug, crash, or unexpected behavior. (Fixing Phase)

## Documentation Standards

Every skill should make the following obvious:

- **Name**: short, memorable, and specific
- **Description**: clear trigger conditions and intended use
- **Behavior**: what the assistant should do differently
- **Boundaries**: what the assistant must not do
- **Output format**: predictable structure when useful
- **Persistence rules**: whether the mode lasts across turns

Good skills are not long because they are verbose. They are long only where precision prevents bad behavior.

## Security Note

Do not commit private API keys, tokens, credentials, or personal secrets inside skill files. If a skill needs external service access, prefer environment variables and document the required variable names instead of hardcoding credentials.

## Contributing

Improvements are welcome when they make a skill more reliable, easier to trigger correctly, or safer to use.

Before adding a new skill:

1. Make sure it solves a repeated problem.
2. Keep the trigger description specific.
3. Define what the assistant should refuse or avoid.
4. Include examples only when they clarify behavior.
5. Prefer one sharp skill over one broad skill that tries to do everything.

## License

No license has been specified yet. Add one before distributing or reusing this repository publicly.
