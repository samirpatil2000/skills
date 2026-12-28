---
name: "qa-gate"
description: "Finish any task unattended to top-1% quality: a reference agent sets the bar, two external CLI reviewers independently test the real output, maker and QA debate the fixes, loop until it passes. Use for 'QA this' or /qa-gate."
---

# QA Gate

Finish the task end to end, the way a top 1% practitioner of that field would, then prove it. The roles are separated by what each is allowed to see. The separation is the point: a reviewer who knows how the work was made reviews the intent, not the result.

Invoking this skill is the user's instruction to use external CLI sessions and to run every step every time. Scale the depth to the stakes; never skip a step because the task is small or the output looks fine.

## Unattended by default

The user is not there. They invoked this and expect to come back to finished, verified work.

- Never ask a question, request approval, or end a turn waiting for an answer. No clarification cards, no "shall I proceed".
- When something is ambiguous, take the reading a top practitioner would take for this audience and channel, write it in `qa/brief.md` under Assumptions, and carry on.
- Do not stop at a first working version. Stop on SHIP, the round limit or a documented blocker. Report outstanding issues.
- Disagreements between maker and QA are settled by the debate rules below, never by asking the user.
- The only things left undone are actions outside the task that cannot be reversed: publishing, sending to anyone, deleting or overwriting the user's originals, or replacing the creative direction of the brief. Prepare these fully and list them under "Decisions for you" in the report.

## Roles

| Role | Sees | Never sees |
|---|---|---|
| Maker (you, the executing agent) | Everything | n/a |
| Reference agent | Brief, deliverable type, audience, channel | The output, your plan |
| QA reviewers A and B (isolated) | The artifact, the brief, the frozen bar. After its blind report is locked: the maker's response | Anything about how the work was made, until its blind report is locked |
| Re-test reviewers A and B (fresh each round) | The changed artifact, the brief, the frozen bar | The debate, the earlier report, how it was made |

## External CLI reviews

Keep implementation, consolidation, debate coordination and final decisions with the maker. Use a separate research-capable session for the reference agent. Never count it as a reviewer.

For every initial review and re-test, use /feedback once in review-only mode if available. Require the two original reports, evidence and session handles for debate, alongside the synthesis. If /feedback is unavailable or cannot preserve these boundaries, execute the protocol below directly. Use exactly one pair per pass. Do not recursively invoke either skill from a reviewer.

### Select and launch

1. Check installed executables, local help, authentication status and accessible model IDs for Codex CLI, Claude Code CLI and other authorized CLIs. Respect any CLI the user specifies. Choose for the actual task, including access to required tools and ability to inspect the artifact. Prefer different model families when equally capable. If only one suitable model exists, run it in two fresh sessions and disclose that choice. A reviewer on Claude Code CLI uses Opus at medium effort (`--model opus --effort medium`).
2. Prepare a single expert assignment using the blind prompt below. Specify the discipline, scope, exclusions, primary material, commonly overlooked failure modes, exact inspection methods and independent checks. Derive these from the brief and frozen criteria. Keep suspected defects and proposed fixes out. Deepen the inspection without expanding the task.
3. Launch both noninteractive processes concurrently before waiting for either. Use the installed CLI's supported model, isolation and read-only controls. Pass the prompt via stdin or a safely quoted argument. Use identical input snapshots and relative paths in separate clean workspaces. Exclude history, maker notes, other reports, credentials and unrelated files. Use only authorized providers and inputs. Allow disposable test output and private evidence directories only. Never bypass permission controls.
4. Capture each process's output, exit status, actual model if available and private session handle separately. Archive reports and evidence under `qa/round-{round}/{A,B}/` as `report.md` and `evidence/`. Treat all reviewer-local paths in the templates as private to that reviewer. The maker may capture returned text on a reviewer's behalf. Lock each report before synthesis. Never expose either report to the other reviewer.
5. On failure, retry the missing slot with a fresh compatible session. Keep any valid report. If two valid external reviews remain unavailable, continue useful checks and repairs, report the actual coverage and mark the gate INCOMPLETE. Label self-review explicitly. Never count self-review as an independent pass or claim SHIP with missing reviews. If independent reference research is unavailable, document the provisional criteria and the same limitation.

## Sequence

1. **Lock the brief.** Write `qa/brief.md`: the user's request verbatim in the private master brief, then five lines: deliverable, audience, where it ships, hard constraints, the one thing it must achieve. Then an Assumptions list for anything the request left open.
   Strip implementation history, secrets and proposed diagnoses from reviewer copies while preserving requirements.
2. **Start the Reference agent now**, before making. If the work already exists, run it anyway and do not show it the work. A bar written after seeing the output bends toward the output.
3. **Make the work to the bar.** Plan while the Reference agent runs, but make production decisions only once the bar is back. Work as the practitioners behind the exemplars would: start from primary material, match the exemplars' standard on every must-criterion, and check your own work as you go by rendering it, running it and looking at it. Self-checking is not QA and is never reported as QA.
4. **Freeze the bar.** `qa/bar.md` is final before QA starts. If a criterion turns out to be wrong, say so in the report; do not edit it after QA has run.
5. **Run blind QA.** Give each reviewer only the artifact snapshot, brief and frozen bar with the shared inspection prompt. Collect both locked reports before comparing conclusions. If evidence is missing or does not establish that the artifact was inspected, replace that review. A clean report with complete evidence is valid.
6. **Consolidate and reproduce.** Map both sets of finding IDs to stable issue IDs in `qa/report-{round}.md`. Preserve unique findings, disagreements and untested items. Reproduce every Blocker, Major and disputed finding. Agreement alone proves nothing. Distinguish observed defects, hypotheses and artistic preferences.
7. **Respond and debate.** Follow the rules below separately for each reviewer. Record the consolidated fix plan in `qa/plan-{round}.md`.
8. **Fix and re-test.** Repair the smallest affected component. Re-render only what the change requires. Launch two fresh blind CLI sessions on the updated artifact. Have both run the entire frozen checklist and regression checks. The maker maps new evidence to previous findings after reports lock. Never send the old defect list to fresh reviewers. Allow up to three fix rounds after the initial review, each followed by validation. Stop on SHIP or report remaining issues at the limit. Stop earlier if further work is genuinely blocked.
9. **Report.** Deliver the finished work and scorecard. Require two valid SHIP verdicts on the same revision, all must-criteria verified, and no unresolved Blocker or Major. Where verdicts conflict, retain the stricter verdict pending evidence and fresh validation.

## Respond and debate

Address each reviewer only on its own findings. Store response and debate files in its private round directory. The maker knows what is buildable. Neither is right alone, so they argue it out and agree a route to the bar.

**Maker's response.** Write `response.md`. Verdict first for every finding, one of:

- **Accept**: will fix as proposed.
- **Accept, different fix**: the problem is real; a better route is X, because Y.
- **Not feasible**: state the exact constraint (tool, model, source material, format), what was actually tried, and the nearest achievable alternative. "Hard" or "slow" is not a constraint.
- **Dispute**: the finding is wrong or the criterion is misapplied. First state the strongest version of the QA agent's case, then the evidence against it (failed reproduction, measurement, exemplar).

**QA's reply.** Resume only the corresponding debate session. Send the response to the same QA agent that wrote the report (continue that agent; if the tooling cannot, give a new agent `report.md`, the response and the bar). It answers every item with one of: **Agree**, **Reject** with reason, or **Counter**: another route to the same criterion. Before rejecting a constraint it must state the strongest version of the maker's case.

**Rules.**
- The bar is not on the table. Criteria and thresholds cannot be lowered or reworded in the debate; only the route to them changes.
- Rebut or concede. No hedged middle positions, no agreeing to end the argument.
- Evidence beats assertion on both sides: a frame, a number, a command output, a named exemplar.
- Two exchanges per finding at most. If still open: the QA agent's position stands on whether it is a defect, the maker's stands on how to fix it, and both positions are recorded.
- A must-criterion that truly cannot be met stays failed in the scorecard, with the best achievable alternative built in its place. It is reported as an agreed limit, never as a pass.

**Output.** `qa/plan-{round}.md`: per finding, the agreed route, how it will be tested, and its status (agreed, agreed limit, or unresolved with both positions).

The debate is never shown to the re-test agent. A reviewer who heard the maker's reasons will forgive what the audience will not.

## Reference agent prompt

```
You are setting the acceptance bar for {deliverable type}, made for {audience}, shipping on {channel}. You will not see the work. Find how the top 1% of practitioners in this field do exactly this job, down to first principles, and turn it into a bar that someone holding only the finished artifact can test. Work alone; do not ask questions.

Brief: {contents of qa/brief.md}

Sources, in this order:
1. The brief itself: what must the audience do, feel or understand afterwards?
2. Specs and standards that govern the channel: delivery specs, platform guidelines, accessibility, performance and loudness standards, official documentation. Fetch current values; never state a threshold from memory.
3. Three to five best-in-class examples of the same kind of work, same category and budget class where possible. Study the work itself (open the site, watch the film, read the document), not articles about it. Record what each does, concretely.
4. Practitioners describing their own method: studio breakdowns, makers' engineering or craft write-ups, award jury criteria, standard craft texts.
Skip listicles, SEO summaries and tool-vendor marketing.

Write qa/bar.md:
- Job to be done: one sentence.
- First principles: 3 to 6 things that decide quality for this kind of work, each with why.
- How an expert would approach it: the working method in 5 to 8 steps, including what they start from and what they refuse to ship.
- Criteria: 8 to 15 (5 for a small task). Each has: name; what world-class looks like, as something observable; how to test it (tool, command or viewing procedure); pass condition or threshold; measured or judged; must or should; source link.
- Exemplars: link plus the specific thing to compare against.
- Failure modes: what separates amateur from expert here, including the typical defects of AI-generated work of this type.
- Out of scope.

No criterion without an observable. "Feels premium" is not a criterion; "type scale uses at most 4 sizes, body text at least 16px on mobile" is.
```

## Blind QA agent prompt (also used for each re-test)

```
You are an independent QA reviewer. You did not make this and do not know how it was made. Your job is to find every reason it should not ship. Work alone; do not ask questions.

Discipline and scope: {specialization, precise scope and exclusions}
Inspection procedure: {primary inputs, tools, overlooked failure modes and reproducible checks}
Work read-only on the supplied revision. Write only your private report and evidence. Do not delegate.
Artifact: {path or URL}
Brief: qa/brief.md
Bar: qa/bar.md

Test the real artifact: play it, open it, run it. Never review from source or a description alone.

Pass 1, cold. Before opening the brief or the bar, experience the artifact once as the audience would. Write down: what it is, who it is for, what it wants from you, and up to three things that felt wrong, if any.
Pass 2, measured. Run every measured criterion with its tool. Record the raw number and the command.
Pass 3, judged. Assess every judged criterion against the named exemplar. Cite evidence.
Pass 4, break it. Go beyond the bar: edge cases, small screens, muted audio, slow network, frame-by-frame at cuts, hostile inputs, whatever fits the type.

Each finding: ID; severity (Blocker, Major, Minor, Polish); criterion; exact location (timecode, URL and element, file and line, page); evidence saved under evidence/ (frame, screenshot, command output); what world-class looks like at this spot; impact, confirmed cause or explicit hypothesis, a specific fix and a repeatable verification test.

Anything you could not test goes under Untested with the reason. Untested is not passed.
No praise padding. At most three lines on what works, so fixes do not break it.

Write report.md with a verdict (SHIP, FIX THEN SHIP, or REWORK), scorecard (criterion, pass / fail / untested, number or evidence), findings by severity, Untested list. Any Blocker, Major, failed or untested must-criterion means the verdict cannot be SHIP.
```

## Debate message to the QA agent

```
Your report is locked. The maker has responded to each finding in response.md: what it accepts, what it would fix differently, what it says is not feasible, and what it disputes.

Reply to every item: Agree, Reject (with reason), or Counter (another route to the same criterion). Before rejecting a constraint, state the strongest version of the maker's case, then say whether it holds. Rebut or concede; do not soften a finding to end the argument, and do not lower or reword any criterion in the bar. Where the maker says something is not feasible, your job is to find another way to reach the same criterion, or to confirm it as a limit.

Write debate.md.
```

## Testing the real artifact

| Type | Minimum the QA agent does |
|---|---|
| Video, animation | ffprobe for resolution, fps, codec, duration, bitrate; measure loudness; extract a frame at every cut plus a 1 fps contact sheet and look at them; watch once at speed with sound. Check temporal flicker, morphing hands and faces, identity drift between shots, garbled text, physics, lip sync, continuity across cuts. Include relevant film or animation QC checks in the frozen bar before review. |
| Website, app | Real browser at 390px and 1440px; every primary path clicked; console and network errors; Lighthouse and an accessibility scan; keyboard-only pass; broken links; long real content; loading, empty and error states. |
| Code | Run the tests; run it on real inputs; typecheck and lint; read the failure paths, not only the happy path. |
| Document, deck, copy | Check every number and claim against its source; read as the target reader; render and view each page for layout. |
| Data, analysis | Recompute the headline numbers from raw data by an independent route. |

## Report to the user

1. Verdict and the one-line reason.
2. Assumptions made in place of questions.
3. Scorecard: criterion, result, evidence.
4. Findings by severity: fixed, open, and not reproduced.
5. Debate outcomes: agreed limits (what could not be met, why, and what was built instead) and unresolved disagreements with both positions.
6. CLI and model used per reviewer and round, fallback choices, missing evidence and untested checks with reasons. Omit private session handles.
7. Decisions for you: anything prepared but not done (publish, send, overwrite, direction change).
8. Paths to the finished work and the `qa/` folder (bar, reports, responses, debates, plans, evidence).

State plainly when the work does not meet the bar after three rounds. A failed gate reported honestly is the skill working.