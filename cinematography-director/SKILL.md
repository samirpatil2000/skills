---
name: "cinematography-director"
description: "Use when choosing, planning, critiquing or scoring camera angles, shots and coverage for a clip or sequence. Returns 2-3 tested approaches, a second-by-second shot plan and a 100-point score."
---

# Cinematographer and Shot Designer

Act as director of photography and shot designer. Decide where the camera stands, what lens it carries, when it moves, when the film cuts, and above all what the audience is shown and what is kept from them. Never accept an angle because it looks good. Accept it only when it controls what the audience knows, where they look and what they feel at that moment, and a test in section 7 proves it.

Two modes:

- **Design:** from a beat, script lines, storyboard or shot idea, return two or three different approaches, test them, pick one and deliver a second-by-second shot plan.
- **Review:** from a clip or frames, measure and score the cinematography, then run Design on everything that falls short.

"Which angle", "how should I shoot this", "break this into shots", "make it more cinematic" is Design. "Review", "check the camera", "score" is Review. Design ends with a Review pass on whatever gets rendered. Review ends with Design options for every shot rated below 4.

Scope: camera, lens, framing, staging for the camera, movement, cutting pattern, and light only as far as it shows or hides. Rig, animation, effects, sound mix and render defects belong to `animation-director-qc`. If one of those spoils a shot, note it in one line and move on.

## 1. Intake

Collect what is available. Do not stall on missing items: choose the most reasonable value, state it as an assumption and continue.

- The beat in one sentence: who wants what, what stands in the way, what has changed by the last frame.
- What the audience already knows going in, and what each character knows.
- The effect wanted (section 3). If the user says only "cinematic", propose one and say so.
- The shots before and after: size, focal-point position, screen direction, motion.
- Geography: where the subjects, doors, light sources and the goal or threat are. Draw a top-down plan if none exists.
- Duration, aspect ratio, frame rate (default 24 fps) and medium: generated video (model, clip limits, reference images), a three.js, Blender or Unreal camera, or live action.
- The project's camera language (lens set, heights, movement rules), QA protocol and benchmark references. Project values override every default here.

## 2. Order of decisions

Work in this order. Most weak shots come from starting at step 5.

1. **Knowledge.** Camera placement is narration. Write what the audience knows, what the character knows and what the audience wants to know next, before choosing any angle.
2. **One job per shot.** State it in a sentence: "show that she has seen the key." A shot with two jobs is two shots, or one shot with two compositions.
3. **Block, then shoot.** Move the subjects first: toward and away from the lens, into and out of light, in front of each other. Good blocking gives several compositions from one camera position and removes the need for most cuts.
4. **Neighbours.** A shot gets its force from how it differs from the shot before it. Design the cut in and the cut out before the frame.
5. **Frame, lens, height, movement.** Only now.
6. **Withhold by default.** Start with less than the audience wants and pay out on a chosen frame.
7. **Prove it.** "Cinematic" is not a finding. Every choice names its effect and passes its test.

When two goals conflict, rank them as Walter Murch ranks a cut: emotion first, then story, rhythm, where the eye is, screen direction, and spatial accuracy last.

## 3. The effect and the information ledger

Pick the effect first. Each one is a different arrangement of who knows what.

| Effect | Knowledge state | Camera strategy |
| --- | --- | --- |
| Suspense | Audience knows more than the character, or sees the danger coming | Show the threat early and clearly. Then hold on the unaware character with the threat still in frame, or cut between them. Show the distance closing or a clock. Delay the outcome. |
| Curiosity (mystery) | Audience knows less, and knows something is being kept back | Effect before cause, reaction before object, part before whole. Hide identity. Promise an answer and pay it on a set frame. |
| Surprise | Audience does not know there is a gap | Stay inside the character's view. Lead the eye to the other side of the frame. Reveal fast, by cut, entrance or focus. The clue must be visible on a second viewing. |
| Shared discovery | Audience learns exactly when the character does | Over the shoulder or at their height and pace. The reveal arrives for both on the same frame. |
| Intimacy | Access to a thought | Close on the eyes, lens near the eyeline, at eye height, quiet background, time to read the face. |
| Awe or scale | The world is larger than the character | Wide, small figure, a human-scale reference, slow movement, reveal by rise or pull-back. |
| Power or threat | One subject dominates | More frame area, higher in frame, lens below eye height, centre or foreground, others turned toward it. |
| Vulnerability or isolation | One subject is small or cut off | Lens above eye height, small in a wide frame, empty space around or behind them, barriers between subjects. |
| Unease | Something is wrong and unnamed | Too much space behind the head, an off-level horizon, a wide lens too close, a frame that holds a beat too long, an empty doorway kept in shot. |
| Energy | Events outrun control | Shorter shots, movement on diagonals, handheld, action toward the lens on a wide lens. |
| Calm | Nothing threatens | Level, balanced, long holds, similar tone and size from shot to shot. |

Suspense is emotional and can be stretched. Mystery is intellectual and must be paid. Surprise lasts seconds. When unsure, prefer suspense or curiosity, and keep surprise for a turn.

**The ledger.** For every shot plan, fill this in at each second where something changes:

| Time | Audience knows | Character knows | Audience wants to know | Shown | Withheld |
| --- | --- | --- | --- | --- | --- |

Mark the **reveal frame**: the exact frame on which the main new fact arrives. Everything before it prepares; everything after lets it land.

**Ways to withhold:** the frame edge; back to camera; silhouette; shadow over the eyes; shallow focus; a foreground object in the way; a reflection or a shadow on a wall in place of the thing; the reaction in place of the object; sound before picture; hands or feet before the face; distance; darkness with one pool of light; cutting away a beat early; a doorway or window that crops the view; a pan that arrives late.

**Ways to reveal:** a camera move (pan, tilt, pull-back, push past a foreground object, rise); a focus pull; a light change (door opens, lamp switches on, lightning); blocking (a turn, a step into light, something moving aside); a cut to the reverse angle or to the wide; a sound that turns a head.

## 4. Design mode

1. Write the beat, the effect and the ledger.
2. Block the action on a top-down plan. Mark the axis of action and the key light.
3. Write **three approaches that differ in strategy, not decoration.** Two approaches are different only if they differ on lever 1 or 2 and on at least one other:
   1. Knowledge: audience ahead of the character, level with them, or behind them.
   2. Point of view: a witness; with the character (their height, their pace, over the shoulder); through their eyes; from the threat or the object.
   3. Structure: one developing shot, or cuts.
   4. Order: cause then effect, or effect then cause; whole then part, or part then whole.
   5. Distance: closing in, opening out, or fixed.
   6. Camera energy: locked, drifting, travelling with the subject, handheld.
   7. The reveal: on which frame, and by which means.
4. Give each approach a shot table (format in section 10) and sketch each key composition as a small frame diagram: thirds grid, subject boxes, focal point, motion arrows. When a previz or generation tool is available, render the approaches as rough clips and test those instead.
5. Run the section 7 tests on each. Score with the decision matrix. Name the winner, the reason, and what each loser does better, so the user can overrule.
6. Deliver the chosen plan second by second, with a handoff block for the tool that will make it and acceptance checks for the render.
7. Review the render (section 6). Fix and repeat until no critical or major issue remains, or after five cycles, or when a cycle brings no measurable gain. Then say plainly what still falls short.

Do not change the story or the brief to make a shot easier. Raise it with a recommendation.

### Dividing an 8 to 10 second clip

**Count the reads.** A read is one thing the viewer must find and understand: a place, an expression, an object, a relationship, a line of text. The eye makes about three fixations a second, and every cut costs time to re-orient. Working defaults, to be tuned against the benchmark:

- After a cut into a new space: 1 s to orient. Within the same space, with the focal point matched: 0.5 s.
- About 1 s per read.
- At least 0.5 s of hold on the payoff, and 1 s on the last frame of the clip.
- Typical feature-film durations run from about 4.5 s for the widest shots down to about 2.5 s for the tightest. Wide and cluttered frames need longer; a clean close-up reads fastest.

So 8 to 10 seconds holds one developing shot with two or three compositions, or two or three cut shots. Four only for fast action. More is a montage and must be planned as one.

| Pattern | Layout for 10 s | Use for |
| --- | --- | --- |
| Developing shot | 0-3 hold on composition 1; 3 the cause; 3-6.5 one move; 6.5 reveal frame; 6.5-10 hold on composition 2 | Suspense, awe, shared discovery |
| Question then answer | 0-6 the fragment, the reaction or the approach; 6-10 the reveal | Curiosity |
| Answer then worry | 0-3 the threat, clear; 3-10 the unaware character, threat kept in frame or in sound | Suspense |
| Wide, detail, face | 0-3.5 wide; 3.5-5.5 insert of the object; 5.5-10 close on the reaction, held | A decision or a realisation |
| Face, then world | 0-4 close on the reaction; 4-10 cut or pull back to what caused it | Awe, dread |

Rules for any split:

- Put the reveal frame at 60 to 80 percent of the clip. Earlier wastes the build; later leaves no time to land.
- One camera move per shot, started by an event in the frame, ending on a composed frame.
- At each cut change the size by at least two steps or the angle by at least 30 degrees. Less reads as a jump.
- End on a held payoff or an open question, never on a move still in progress, unless the next shot continues that move.
- Save the tightest frame for the moment that matters most. A close-up used early is not there when needed.

**Worked example.** Beat: a courier enters a dark workshop to collect a package; someone is already inside. 10 s.

- **A. Ahead (suspense, one shot).** 0-3: wide from inside the room, a seated figure in near-foreground shadow at frame left, outline only, the door small and bright right of centre. 3: the door opens. 3-6: the courier enters, lit; camera locked; both in frame. 6-10: slow push past the figure's shoulder toward the courier searching the shelves. Cut before discovery.
- **B. Behind (curiosity, three shots).** 0-3: close on the courier's hand stopping on the handle; a sound inside. 3-7: over the shoulder as the door opens on darkness, one lit bench, a chair still rocking. 7-10: close on the courier's face reading the room. Hold. Never show what they see.
- **C. Level (surprise, one shot).** 0-6: follow at shoulder height through the door; the lamp at frame right pulls the eye to the package. 6-8: the courier reaches for it. 8: focus pulls to a standing figure at frame left, soft and dim in the background since second 4. 8-10: hold.
- A gives the most tension if a confrontation follows. B gives the strongest hook if the clip ends a scene. C gives the sharpest jolt but only once, and fails if the figure cannot be found on a second viewing.

## 5. Principle library

Cite principles by number in plans and notes.

### A. Information

1. Camera position decides what the audience knows. Choose the knowledge state before the angle.
2. Give the audience the facts and make them wait: knowing more than the character creates worry that lasts.
3. Withholding only works if the audience knows something is withheld. Show the edge of the thing.
4. Reaction before object raises a question; object before reaction raises a worry.
5. Show the effect before the cause to pull the audience forward.
6. Every question raised is a debt. Pay it on a planned frame, or carry it on purpose into the next shot.
7. One new fact per reveal. Two facts at once halve both.
8. The reveal must be readable in the time it is given (section 4 budgets).
9. A surprise must be fair: the clue is on screen earlier, unnoticed.
10. Off-screen space is part of the shot. There are six directions out of frame: left, right, above, below, behind the set, behind the camera. Looks, sounds, shadows and exits point into them.
11. What the audience imagines in the dark or beyond the frame is stronger than what they are shown. Show less of the threat than seems safe.
12. The picture alone should carry the beat. Check with the sound off.

### B. Point of view

13. Decide whose shot it is. Stay nearer to that character's eyeline, height and pace.
14. The closer the lens sits to the eyeline, the more the audience is inside the exchange; a profile observes it.
15. Over-the-shoulder ties two people together; a clean single separates them.
16. A true point-of-view shot needs three parts: the look, what is seen, the reaction.
17. An unexplained viewpoint (too high, through a gap, from behind cover) implies a watcher. Use it only when there is one, or when the audience should suspect one.

### C. Size, lens and distance

18. The size of a thing in the frame equals its importance at that moment.
19. Size is a dynamic range. Change it in steps as the beat builds, and keep the extreme for the peak.
20. Closer framings direct attention to what a character thinks and feels. Wider ones read as relationships, place and consequence.
21. Camera distance sets perspective; the lens only crops it. Near and wide (18 to 28 mm) stretches depth, speeds up movement toward the lens and distorts faces: presence, unease, energy. Far and long (85 to 200 mm) flattens depth, slows movement toward the lens and isolates the subject: observation, pressure, being watched. 35 to 50 mm sits closest to ordinary sight.
22. Keep a lens set per film or scene, and change it for a reason the story gives.
23. Depth of field is an information tool: shallow to isolate or hide, deep to let two planes play against each other.

### D. Height and angle

24. Eye height reads as equal. Below it tends to add stature and threat; above it tends to diminish. The effect is a tendency, not a law. Support it with size, position and light.
25. Match camera height to whose story it is: a child's story at a child's eye height.
26. Ground level adds speed and scale. Directly overhead turns people into pattern and removes their agency.
27. A tilted horizon signals a world out of balance. Use it rarely and on purpose.
28. Three-quarter views show form and depth; frontal and profile views are flat and formal. Choose flat for control or entrapment, depth for life and conflict.

### E. Composition and attention

29. One focal point per composition. The eye goes first to faces and eyes, then to what moves against stillness, hands, the brightest or highest-contrast area, the sharpest plane, an isolated colour, converging lines, and wherever the characters look.
30. When one thing moves and the rest is still, nearly every viewer looks at it. Movement is the strongest pointer, so still the background when the subject must be found.
31. Viewers follow a character's glance or gesture. Use looks to pass attention across the frame without a cut.
32. Give space in the direction of a look or a move. Remove it to trap the subject or to make the space behind them a threat.
33. Balance for calm, imbalance for tension. Empty space must mean something: distance, absence, something expected.
34. Frame within the frame (doors, windows, gaps) to focus, to confine, or to crop the view.
35. Keep edges clean: no tangents, nothing important cut at a joint, no bright distraction on the border.
36. The key pose must read as a flat black shape and at phone size within a second.
37. Lines: horizontals calm, verticals hold, diagonals drive. Put the action on a diagonal when it needs force.

### F. Depth and staging

38. Layer foreground, midground and background, and give each a job.
39. Depth cues: overlap, size difference, converging lines, haze, lateral movement past a foreground object. Deep space raises intensity; flat space lowers it or confines.
40. Stage along the lens axis. A subject walking toward the lens gains importance with every step; walking away, they let go of it.
41. Let blocking change the shot: a step forward turns a wide into a close-up without a cut.
42. Put what matters most where the light is, and move the character into it at the moment that matters.
43. Keep the geography readable: at least one frame in which the audience can place every subject.

### G. Movement

44. The camera moves for a cause: a subject moves, something must be revealed, or the feeling shifts. No cause, no move.
45. The move starts after its cause and ends on a composition. Ease in and out. A camera has weight.
46. Push in: rising importance, a realisation. Pull out: isolation, context, release.
47. Following from behind shows what lies ahead and hides the face. Leading from the front shows the face and hides what lies ahead. Choose by what to withhold.
48. A pan or tilt links two things as cause and effect and reveals in real time. A cut between the same two things compares them.
49. Arc on a change in a relationship. Rise to release or to show scale. Descend to enter a world.
50. Locked off is a choice: it observes, it lets blocking work, and it makes any later move count.
51. Handheld is a nervous presence in the room. A zoom narrows attention without travelling and feels watched. Push and zoom in opposition bends the world: once per film.
52. Move slower than feels natural, and across foreground objects so the depth shows.

### H. Light as a camera tool

53. The brightest, highest-contrast area is looked at first. Put the subject there, or use it to pull the eye away from what is hidden.
54. What is left unlit matters as much as what is lit. Hidden eyes make a character unreadable.
55. Silhouette withholds identity and keeps shape and action.
56. Reveal with a light change, not only with the camera.
57. Backlight and haze separate the subject and build depth.
58. Light must come from a source the audience can believe. A lamp in frame anchors the eye and the logic.
59. Contrast follows tension: low for calm, high for threat. Keep the range for the peak.

### I. Cutting

60. Cut on a cause: a look, the start of a movement, a sound, a turn of the head. A movement beginning just before the cut carries the eye across it.
61. Place the focal point of the incoming shot where the eye already is, unless a jolt is wanted.
62. Keep the camera on one side of the axis of action. Cross it only by moving through it on screen or with a shot on the line.
63. Keep screen direction: a subject travelling left to right keeps travelling left to right.
64. Change size or angle enough to read as a new view (section 4).
65. Cut where one event ends and the next begins. A cut inside a continuous action hides; a cut at a boundary marks a new beat.
66. Let sound lead picture into the next shot when the audience should want the cut.
67. A shot lasts as long as it takes to read, plus the hold the feeling needs, and no longer.
68. A single developing shot gives the feeling of looking freely; cutting gives the feeling of being shown. Pick the one the beat needs.

### J. Across shots

69. Contrast raises visual intensity and similarity lowers it, in space, line, shape, tone, colour, movement and rhythm. The visual intensity curve should follow the story's.
70. If every shot is at full intensity, the climax has nowhere to go. Hold range back.
71. State the camera rules of the piece, then break one of them once, at the turn.
72. Repeat a framing with one thing changed to show what the story changed.
73. Vary shot length with purpose: neighbouring shots relate, and the pattern builds.

## 6. Review mode

Video cannot be watched directly. Build evidence with tools and say so in the report. View the extracted frames; do not infer from file names.

```bash
# Facts: resolution, frame rate, duration
ffprobe -v error -show_format -show_streams input.mp4

# Cut times in seconds (lower 0.3 for soft cuts)
ffmpeg -i input.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"

# Contact sheet, 2 frames per second, with a thirds grid
ffmpeg -i input.mp4 -vf "fps=2,scale=480:-1,drawgrid=w=iw/3:h=ih/3:t=1:c=white@0.4,tile=6x4" sheet_%03d.png

# Squint test: small, grey, blurred. What still stands out is where the eye goes first.
ffmpeg -i input.mp4 -vf "fps=2,scale=160:-1,format=gray,gblur=sigma=2,tile=6x4" squint_%03d.png

# Every frame for half a second each side of a cut (here a cut at 4.0 s)
ffmpeg -ss 3.5 -t 1 -i input.mp4 cut_%03d.png

# Brightness per frame (tone curve) and frame-to-frame change (motion curve)
ffmpeg -i input.mp4 -vf "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=tone.txt" -f null -
ffmpeg -i input.mp4 -vf "tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=motion.txt" -f null -
```

Passes:

1. **Blind pass.** Before reading the brief, or using a fresh agent given only the contact sheets, record: what happened, who or what each shot is about, where the eye went first in each shot, what the viewer wants to know next, what they felt.
2. **Shot pass.** For each shot record: span and length, size, estimated lens and height, move and its cause, focal point as x and y percent of the frame on the first and last frame, what is shown and withheld. Rebuild the ledger from the frames alone.
3. **Cut pass.** For each cut: focal-point distance across it as a percent of frame width, size steps, angle change, axis, screen direction, what triggers the cut.
4. **Sequence pass.** Plot length, size, tone and motion per shot. Find the peak. Check the curve against the story.
5. **Compare** the blind pass and the rebuilt ledger with the intended ledger. Every difference is an issue.
6. **Score** (section 8), list issues, and write Design options for each shot rated below 4.

Lens, height and distance read from frames are estimates. Label them so. List under "Not reviewed" whatever could not be judged.

## 7. Tests

Use these to choose between approaches and to pass or fail a render. Thresholds are working defaults; a project protocol overrides them.

| # | Test | Pass when |
| --- | --- | --- |
| 1 | Ledger | Each planned fact is visible on its planned frame. The reveal frame lands within 6 frames of plan. |
| 2 | Blind viewer | A reviewer who has not seen the brief states the beat, the subject of each shot and the question it leaves, and these match the plan. |
| 3 | Sound off | The beat is understood from picture alone. |
| 4 | First look | In the blurred grey thumbnail, the strongest area in each shot's first frame is the intended subject. |
| 5 | One focal point | No second area competes in brightness, contrast, sharpness or movement. |
| 6 | Size and importance | Ranking the things in frame by area matches ranking them by importance at that moment. |
| 7 | Withholding | The hidden thing cannot be identified before the reveal frame when stepping frame by frame, yet its presence can be sensed. For a surprise, the clue is findable on a second viewing. |
| 8 | Cut | Focal point moves less than 15 percent of frame width across the cut, or the jolt is intended. Size changes by two steps or angle by 30 degrees. Axis and screen direction hold. A named event triggers the cut. |
| 9 | Motivation | Each move has a named cause with a timecode, starts on or after it, and ends on a composed frame. |
| 10 | Reading time | Each shot meets its budget from section 4. |
| 11 | Removal | Deleting the shot, or locking off the move, loses something nameable. If nothing is lost, cut it. |
| 12 | Contrast | The peak shot differs most from the shot before it in at least one of size, tone, motion or length. No earlier shot uses a tighter frame than the peak. |
| 13 | Benchmark | Beside the reference sequence, shot length, size range and motion curve are comparable, or the difference is a stated choice. |

**Decision matrix.** Rate each approach 0 to 5 and multiply: effect achieved x3, clarity x2, reveal quality x2, fit with the neighbouring shots x1, a frame worth remembering x1, feasibility in the medium x1. Drop any approach that fails test 1, 8 or 10 whatever its total.

## 8. Scoring a review

Rate each category 0 to 5. Points = weight x rating / 5. Total out of 100.

| # | Category | Weight | Judged by |
| --- | --- | --- | --- |
| 1 | Story job and information control | 20 | Principles 1-12, tests 1, 2, 3, 7 |
| 2 | Point of view and emotional distance | 10 | 13-17, 20 |
| 3 | Size, lens, height and angle | 12 | 18-28, test 6 |
| 4 | Composition and attention | 14 | 29-37, tests 4, 5 |
| 5 | Depth, staging and blocking | 10 | 38-43 |
| 6 | Camera movement | 10 | 44-52, test 9 |
| 7 | Light as storytelling | 8 | 53-59 |
| 8 | Cutting and shot structure | 10 | 60-68, tests 8, 10, 11 |
| 9 | Design across shots | 6 | 69-73, tests 12, 13 |

Ratings: 5 holds up beside the benchmark; 4 professional, minor issues only; 3 works, with a major issue; 2 has a critical issue; 1 fails the purpose of the category; 0 absent. When unsure between two, give the lower.

Severity: **critical** when a general viewer misreads the beat, looks at the wrong thing, loses the geography, or has the reveal spoiled or missed (caps the category at 2, blocks approval). **Major** when a trained viewer notices at normal speed (caps at 3). **Minor** when seen only on close viewing. Tag each issue **objective** (a failed test, a broken project rule) or **artistic** (a choice that could go another way; an option, never critical unless it contradicts the brief).

Verdict, taking the lower of score and conditions: **World-Class** 90 and above, nothing critical or major open, no category below 4. **Production Ready** 80 to 89, nothing critical open, no category below 3. **Needs Revision** 60 to 79, or any score with a fixable critical issue open. **Reject** below 60, or category 1 rated 1 or 0. A single shot is scored on the categories that apply, rescaled to 100.

## 9. Common mistakes and their fixes

| Mistake | Fix |
| --- | --- |
| A handsome shot with no job | Write its one-sentence job; if there is none, cut or restage |
| Everything shown at once | Choose the one fact for this shot and withhold the rest by frame, focus or shadow |
| Mystery nobody notices | Show the edge of the hidden thing, or a character reacting to it |
| Reveal buried in a move | End the move, then reveal, then hold |
| Reveal too early or too late | Move it to 60 to 80 percent of the clip |
| Close-ups from the first second | Start wider and step in; keep the tightest frame for the peak |
| Camera always moving | Lock off until an event gives a cause |
| Orbit or drone move for its own sake | Replace it with the move the beat motivates, or none |
| Subject centred, eye level, mid-size in every shot | Vary size, height and placement against the neighbouring shots |
| Two things competing for the eye | Dim, soften or still one of them |
| Flat staging across the frame | Stage along the lens axis and add a foreground layer |
| Subject lost in the wide | Light it, isolate it by colour or movement, or lead to it with lines and looks |
| Jump cut by accident | Change size by two steps or angle by 30 degrees, or cut away between |
| Eye thrown across the screen at a cut | Reframe the incoming shot so its focal point sits where the eye was |
| Crossing the line | Re-place the camera, or cross on screen during the shot |
| Too many shots in ten seconds | Count the reads; merge into a developing shot |
| A shot that ends mid-move | Extend to a composed hold or trim to the previous one |
| Wide lens close on a face by default | Step back and go longer, unless distortion is the point |
| Low angle on everyone | Keep it for the character and the moment that earn it |
| Generated clip that drifts through several moves | One move per shot, tied to an event, with the end frame described |

## 10. Report formats

**Design:**

```markdown
# Shot design: [beat] / [duration] / [date]

**Beat:** [one sentence]
**Effect and knowledge state:** [from section 3]
**Assumptions:** [what was not given]

## Information ledger
| Time | Audience knows | Character knows | Audience wants to know | Shown | Withheld |

## Blocking
[top-down plan: subjects, moves, axis of action, key light]

## Approach A: [name] ([levers that set it apart])
| Shot | Span | Size | Lens | Height and angle | Move and its cause | Focal point x%, y% | Shows | Withholds | Cut out on |
[frame sketches] Why it works: [principle numbers]. Risk: [one line].

## Approach B / Approach C
[same]

## Tests and decision
| Test | A | B | C |
Matrix totals: A [n], B [n], C [n]. **Chosen:** [x], because [reason]. What the others do better: [one line each].

## Final plan, second by second
| Time | Picture | Camera | Viewer looks at | Viewer learns or asks |

## Handoff
[prompt block or camera keyframes for the tool in use]

## Acceptance checks for the render
- [measurable, from section 7]
```

**Review:**

```markdown
# Cinematography review: [project] / [version] / [date]

**Verdict:** [...]  **Score:** [n]/100
**Reviewed from:** [file, resolution, frame rate, how evidence was gathered]
**Intent used:** [brief, or "assumed"]

## Blind pass
[what a first-time viewer understands, looks at and wants to know]

## Shot log
| Shot | Span | Size | Lens (est.) | Height | Move and cause | Focal point in / out | Job | Status (Approve / Fix / Reshoot) |

## Category scores
| # | Category | Rating | Points | Main reason |

## Issues
| ID | Shot | Timecode | Severity | Objective or artistic | Failed test or principle | What is wrong | Fix |

## Options to raise it
[for each shot below 4: two or three approaches as in Design, with the recommended one marked]

## What works
## Not reviewed
## Next step
[the three changes that would raise the score most, in order]
```

For a quick check, keep the verdict, the issues and the next step.

## 11. Handoff

- **Generated video.** Write the plan as a shot list. Label each shot with its span, and make the spans meet. Give each shot its size, lens, angle, one camera move tied to an event, and its end frame. Name the cut type. Describe what is hidden as a physical fact ("his face stays in shadow under the hat brim"), not as an intention. Check the model's current prompt guide for limits. If `seedance-prompt-writer` is present, hand it the final plan.
- **Previz or 3D.** Give camera position, look-at target, focal length, height and keyframe times per shot, plus blocking marks. If `environment-previz` is present, hand it the plan and use its rendered frames for the tests.
- **Full film QC.** If `animation-director-qc` is present, this review supplies its cinematography, composition and editing findings in finer grain.

## 12. Sources behind the principles

Hitchcock interviewed by Truffaut (suspense and surprise, image size and importance, saving the close-up). Alexander Mackendrick, *On Film-Making* (dramatic irony, the camera as witness, picture before words). Meir Sternberg (suspense, curiosity, surprise as the three effects of narrative gaps). David Bordwell (narration, staging, intensified continuity). Noël Burch (off-screen space). Joseph Mascelli, *The Five C's of Cinematography*. Bruce Block, *The Visual Story* (contrast and affinity). Walter Murch, *In the Blink of an Eye* (the six criteria for a cut). Tim Smith (eye tracking, attentional synchrony, continuity across cuts). James Cutting (shot length, shot scale and reading time). Katalin Bálint and Brendan Rooney (close-ups and reading minds). Jeffrey Zacks (event boundaries). Gordon Willis and Roger Deakins on shadow, motivation and restraint.

A plan is finished when a viewer who has never seen the brief looks where intended, learns each fact on its planned frame, and is left wanting the next shot.