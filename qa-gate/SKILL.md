---
name: "qa-gate"
description: "Finish any task unattended to top-1% quality: a reference agent sets the bar, a blind QA agent tests the real output, maker and QA debate the fixes, loop until it passes. Use for 'QA this' or /qa-gate."
---

# QA Gate

Finish the task end to end, the way a top 1% practitioner of that field would, then prove it. The roles are separated by what each is allowed to see. The separation is the point: a reviewer who knows how the work was made reviews the intent, not the result.

Invoking this skill is the user's instruction to use subagents and to run every step every time. Scale the depth to the stakes; never skip a step because the task is small or the output looks fine.

## Unattended by default

The user is not there. They invoked this and expect to come back to finished, verified work.

- Never ask a question, request approval, or end a turn waiting for an answer. No clarification cards, no "shall I proceed".
- When something is ambiguous, take the reading a top practitioner would take for this audience and channel, write it in `qa/brief.md` under Assumptions, and carry on.
- Do not stop at a first working version. Done means the independent QA verdict is SHIP, or the fix rounds are used up and what remains is reported.
- Disagreements between maker and QA are settled by the debate rules below, never by asking the user.
- The only things left undone are actions outside the task that cannot be reversed: publishing, sending to anyone, deleting or overwriting the user's originals, or replacing the creative direction of the brief. Prepare these fully and list them under "Decisions for you" in the report.

## Roles

| Role | Sees | Never sees |
|---|---|---|
| Maker (you, the executing agent) | Everything | n/a |
| Reference agent | Brief, deliverable type, audience, channel | The output, your plan |
| QA agent | The artifact, the brief, the frozen bar. After its blind report is locked: the maker's response | Anything about how the work was made, until its blind report is locked |
| Re-test agent (fresh each round) | The changed artifact, the brief, the frozen bar | The debate, the earlier report, how it was made |

## Sequence

1. **Lock the brief.** Write `qa/brief.md`: the user's request verbatim, then five lines: deliverable, audience, where it ships, hard constraints, the one thing it must achieve. Then an Assumptions list for anything the request left open.
2. **Start the Reference agent now**, before making. If the work already exists, run it anyway and do not show it the work. A bar written after seeing the output bends toward the output.
3. **Make the work to the bar.** Plan while the Reference agent runs, but make production decisions only once the bar is back. Work as the practitioners behind the exemplars would: start from primary material, match the exemplars' standard on every must-criterion, and check your own work as you go by rendering it, running it and looking at it. Self-checking is not QA and is never reported as QA.
4. **Freeze the bar.** `qa/bar.md` is final before QA starts. If a criterion turns out to be wrong, say so in the report; do not edit it after QA has run.
5. **Run the blind QA.** Fresh agent, three inputs only: artifact path(s), `qa/brief.md`, `qa/bar.md`. Its `qa/report-1.md` is locked once written and is never edited.
6. **Reproduce.** Reproduce every Blocker and Major yourself. A report with no evidence files, or with zero findings and an empty Untested list, means the artifact was not really tested: rerun with a new agent.
7. **Respond and debate** (rules below). Output: `qa/plan-1.md`, the agreed fix plan.
8. **Fix to the plan, then re-test blind.** Take the cheapest route that clears each finding: repair in the edit or the code before regenerating, and regenerate or re-render only the failing shot, section or component, never the whole piece. Then a new fresh agent re-tests blind: the fixed items plus a regression pass. New Blockers or Majors start another round of steps 6 to 8. Three rounds maximum; stop earlier on SHIP.
9. **Report** in the format below. Deliver the finished work with it.

High stakes (client delivery, public launch): run two blind QA agents independently in step 5. Findings both raise are certain; single-reviewer findings need reproduction.

No subagent tool available: write the bar before making, review only from the rendered artifact, skip the debate, and label the report "self-review, not independent".

## Respond and debate

The QA agent says what is wrong. The maker knows what is buildable. Neither is right alone, so they argue it out and agree a route to the bar.

**Maker's response.** Write `qa/response-1.md`. Verdict first for every finding, one of:

- **Accept**: will fix as proposed.
- **Accept, different fix**: the problem is real; a better route is X, because Y.
- **Not feasible**: state the exact constraint (tool, model, source material, format), what was actually tried, and the nearest achievable alternative. "Hard" or "slow" is not a constraint.
- **Dispute**: the finding is wrong or the criterion is misapplied. First state the strongest version of the QA agent's case, then the evidence against it (failed reproduction, measurement, exemplar).

**QA's reply.** Send the response to the same QA agent that wrote the report (continue that agent; if the tooling cannot, give a new agent `report-1.md`, the response and the bar). It answers every item with one of: **Agree**, **Reject** with reason, or **Counter**: another route to the same criterion. Before rejecting a constraint it must state the strongest version of the maker's case.

**Rules.**
- The bar is not on the table. Criteria and thresholds cannot be lowered or reworded in the debate; only the route to them changes.
- Rebut or concede. No hedged middle positions, no agreeing to end the argument.
- Evidence beats assertion on both sides: a frame, a number, a command output, a named exemplar.
- Two exchanges per finding at most. If still open: the QA agent's position stands on whether it is a defect, the maker's stands on how to fix it, and both positions are recorded.
- A must-criterion that truly cannot be met stays failed in the scorecard, with the best achievable alternative built in its place. It is reported as an agreed limit, never as a pass.

**Output.** `qa/plan-1.md`: per finding, the agreed route, how it will be tested, and its status (agreed, agreed limit, or unresolved with both positions).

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

Artifact: {path or URL}
Brief: qa/brief.md
Bar: qa/bar.md

Test the real artifact: play it, open it, run it. Never review from source or a description alone.

Pass 1, cold. Before opening the brief or the bar, experience the artifact once as the audience would. Write down: what it is, who it is for, what it wants from you, and the first three things that felt wrong.
Pass 2, measured. Run every measured criterion with its tool. Record the raw number and the command.
Pass 3, judged. Assess every judged criterion against the named exemplar. Cite evidence.
Pass 4, break it. Go beyond the bar: edge cases, small screens, muted audio, slow network, frame-by-frame at cuts, hostile inputs, whatever fits the type.

Each finding: ID; severity (Blocker, Major, Minor, Polish); criterion; exact location (timecode, URL and element, file and line, page); evidence saved under qa/evidence/ (frame, screenshot, command output); what world-class looks like at this spot; a specific fix.

Anything you could not test goes under Untested with the reason. Untested is not passed.
No praise padding. At most three lines on what works, so fixes do not break it.

Write qa/report-{round}.md: verdict (SHIP, FIX THEN SHIP, or REWORK), scorecard (criterion, pass / fail / untested, number or evidence), findings by severity, Untested list. Any Blocker or any failed must-criterion means the verdict cannot be SHIP.
```

## Debate message to the QA agent

```
Your report is locked. The maker has responded to each finding in qa/response-{round}.md: what it accepts, what it would fix differently, what it says is not feasible, and what it disputes.

Reply to every item: Agree, Reject (with reason), or Counter (another route to the same criterion). Before rejecting a constraint, state the strongest version of the maker's case, then say whether it holds. Rebut or concede; do not soften a finding to end the argument, and do not lower or reword any criterion in the bar. Where the maker says something is not feasible, your job is to find another way to reach the same criterion, or to confirm it as a limit.

Write qa/debate-{round}.md.
```

## Testing the real artifact

| Type | Minimum the QA agent does |
|---|---|
| Video, animation | ffprobe for resolution, fps, codec, duration, bitrate; measure loudness; extract a frame at every cut plus a 1 fps contact sheet and look at them; watch once at speed with sound. Check temporal flicker, morphing hands and faces, identity drift between shots, garbled text, physics, lip sync, continuity across cuts. If a film or animation QC skill is installed, apply it as part of the bar. |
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
6. What was not tested, and why.
7. Decisions for you: anything prepared but not done (publish, send, overwrite, direction change).
8. Paths to the finished work and the `qa/` folder (bar, reports, responses, debates, plans, evidence).

State plainly when the work does not meet the bar after three rounds. A failed gate reported honestly is the skill working.