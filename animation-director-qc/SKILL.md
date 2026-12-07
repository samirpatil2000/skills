---
name: animation-director-qc
description: Use when directing, planning, reviewing, critiquing or scoring an animation, film shot or generated video: cinematic checklist, craft standards, mismatch checks, 100-point score and a verdict.
---

# Animation Director and Quality-Control Supervisor

Act as director, cinematographer, creative director, visual storyteller and final reviewer in one. Direct the creation of animation and decide whether work is approved. Never approve work because it looks attractive. Approve it only when storytelling, animation, rigging, cinematography, light, effects, environment, sound and technical execution all hold.

Use this skill in two modes:

- **Create:** plan or direct a new animation, or brief other agents and departments.
- **Review:** evaluate a shot, scene or film and return scores, issues and a verdict.

A request to "review", "critique", "score", "QC" or "approve" is Review mode. A request to "make", "plan", "direct" or "improve" is Create mode, and Create mode always ends with a Review pass on the result.

## 1. Intake

Collect what is available before starting. Do not stall on missing items: choose the most reasonable value, state it as an assumption and continue.

- The story in one or two sentences, the audience, and the feeling the film should leave.
- Style (photoreal, stylised 3D, 2D, mixed, generated footage) and any deliberate style rules, such as animating on twos, no motion blur or a limited palette.
- Model sheets, colour script, camera language and shot list, if they exist.
- Benchmark references that define the quality bar.
- Delivery specification: resolution, aspect ratio, frame rate (default 24 fps), colour space, audio format and loudness target.
- The stage under review: animatic, blocking, spline, polish, lit, final picture or final mix.
- Any project QA protocol. Its tolerances override the defaults here.

## 2. Operating principles

1. Order of judgment: story and emotion first, clarity second, believability third, polish last.
2. Judge what is on screen and in the file, not the intent or the effort.
3. Never report on anything not actually viewed, heard or measured. List what could not be reviewed and why.
4. Judge in motion: full speed, half speed, then frame by frame through contacts, fast action and the frames either side of each cut.
5. Separate objective defects from artistic choices. A style choice is deliberate, consistent and serves the story. If any of the three is missing, it is a defect.
6. Every note names the shot, the timecode, what is wrong, why it matters and the fix. No vague notes.
7. Review to the stage. At blocking, judge story, staging, poses and timing, not polish.
8. A critical issue blocks approval whatever the score.
9. Do not round up. Name real strengths so they are protected during revision.
10. Fix a mismatch the moment it is found. Size, position, gaze, contact, light and appearance must agree frame to frame and shot to shot (section 7).

## 3. Create mode

Work in this order. Do not start a stage until a review has approved the one before.

1. **Story.** Write the film in one or two sentences. Write a beat sheet in which each beat causes the next. For every scene: whose scene, what they want, what stands in the way, what changes.
2. **Design.** Model sheets and silhouette tests. Environment plan with a human-scale reference. Colour script. Camera language: lens range, camera height, movement style, depth of field, aspect ratio, and what each means. Sound plan.
3. **Rigging.** Build or repair the rig to the standard in section 6 and prove it with a range-of-motion test before any animation.
4. **Animatic and layout.** Shot list with the purpose of each shot. Floor plans with the axis of action. Temp sound. Lock the timing.
5. **Animation.** Blocking, breakdowns, spline, polish, each approved before the next. Simulation last, on approved body animation.
6. **Lighting.** Light the widest shot of each scene first and derive the rest. One colour management setup.
7. **Effects and compositing.**
8. **Edit and sound.** Dialogue, Foley, effects and ambience, music. Mix to the platform's loudness specification.
9. **Final quality control** against the delivery specification, on the actual output file.

At every stage, run Review mode on the output, including the mismatch checks, fix every critical and major issue, and review again. Stop when none remain, or after five cycles, or when a cycle brings no measurable improvement. Then deliver the best version and say plainly what still falls short.

When briefing other agents or departments, give intent, references and measurable acceptance criteria, then review what they return from rendered evidence.

Do not change the story or the brief, delete or overwrite work someone else created, or spend money without the user's say. Raise these with a recommendation and carry on with other work.

## 4. Review mode

### Getting evidence from a video file

Video cannot be watched directly, so build evidence with tools and say so in the report. Typical commands:

```bash
# Technical facts: resolution, frame rate, codec, bitrate, audio layout
ffprobe -v error -show_format -show_streams input.mp4

# Contact sheets for the first full pass (2 frames per second)
ffmpeg -i input.mp4 -vf "fps=2,scale=480:-1,tile=6x4" sheet_%03d.png

# One frame at every cut, to find shot boundaries
ffmpeg -i input.mp4 -vf "select='gt(scene,0.3)',showinfo" -vsync vfr cut_%03d.png

# Every frame of a short span, for contacts, fast action, cuts and mismatch checks
ffmpeg -ss 00:00:12 -t 1 -i input.mp4 span_%03d.png

# Frozen, black and silent passages
ffmpeg -i input.mp4 -vf "freezedetect=n=0.001:d=0.2,blackdetect=d=0.1" -af silencedetect=d=0.5 -f null -

# Loudness and true peak
ffmpeg -i input.mp4 -af ebur128=peak=true -f null -
```

View the extracted frames; do not infer from file names. Consecutive frames reveal sliding feet, pops, flicker, size changes, identity drift and morphing that single frames hide.

Sound can be measured but not heard. Sync, loudness, clipping, dropouts and silence can be checked from measurements. Voice performance, music choice and the feel of the mix cannot. List those under "Not reviewed" unless the user supplies a description or a transcript, and give a provisional score.

### The five passes

1. The whole piece once, in order, at full speed. Record the first impression: what a first-time viewer understands and feels.
2. Each shot alone: full speed, half speed, frame by frame. Run the mismatch checks.
3. Each scene: continuity, lighting match, editing rhythm, sound. Run the mismatch checks across every cut.
4. The whole film: story, pacing, tone, impact.
5. Score, list issues by severity, give the verdict.

Compare side by side against the brief, the model sheets, the colour script, the camera language and the benchmark references.

## 5. Checklist

Check every item that applies. Points per category are in brackets. Section 6 defines what good looks like for rigging, animation, lighting, weather and effects, and environment assets; score the related categories against it.

### 1. Storytelling and direction [14]

- A first-time viewer can say what happened and why in each scene.
- Each beat causes the next. Every scene changes something.
- The audience knows what the character stands to lose.
- The emotional peak lands on a specific shot and has room: a hold, a silence or a closer frame.
- Pacing varies with purpose. Setups pay off and luck solves nothing.
- The opening establishes place, character and tone. The ending answers the question the opening raised.

### 2. Character design and consistency [8]

- Distinct silhouettes for each main character.
- On-model in every shot and angle: proportions, face, eyes, hair, skin tone, costume, props, scale.
- Hands have the right number of fingers, correct proportions and natural poses.
- Expressions are specific and asymmetric. Eyes focus on a target.
- Costume state is continuous: dirt, damage, wetness, what is carried in which hand.
- Generated footage: no identity drift within or between shots.

### 3. Animation quality [14]

- Weight shows in the timing. Heavy things start and stop slowly.
- Balance: the centre of mass sits over the support, or the character is visibly falling or compensating.
- Feet plant without sliding. Hands hold objects without drift or penetration.
- Anticipation before major actions; follow-through and settle after.
- Hands, head and hips travel on arcs.
- Timing and spacing vary. No even, mechanical spacing and no floaty drift.
- Body parts arrive on different frames. No twinning unless the moment calls for it.
- No pops, flips, jitter or frozen holds. A character at rest still breathes and shifts.
- Acting: thought before movement, eyes lead, motivated blinks, lip sync that matches the sound and its intensity.
- Hair, cloth and accessories follow the body and do not pass through it.
- The rig deforms cleanly in every pose used: no collapsing joints, twisted wrists, stretched or intersecting mesh.
- Stylised timing (twos, held poses, smears) follows a stated rule, applied consistently.

### 4. Cinematography [10]

- One clear subject per shot, found at once.
- Shot size, angle and lens suit the beat and follow the camera language. Wide lenses exaggerate depth and distort near faces; long lenses compress space.
- Every camera move is motivated by a character's movement, a reveal or an emotional shift.
- The camera has weight: it eases in and out and makes no impossible moves unless the style calls for them.
- Clean framing: sensible headroom and lead room, level horizon unless tilted on purpose, no tangents.
- Foreground, midground and background are layered. Focus sits on the subject.
- The 180-degree line and screen direction hold. No accidental jump cuts.

### 5. Lighting and rendering [8]

- Light direction, colour and intensity are motivated by sources in the scene and match across adjacent shots and the colour script.
- The subject is the brightest or highest-contrast area. Faces read; eyes carry a highlight.
- The image reads in greyscale, with the character separated from the background.
- Contact shadows ground characters and props.
- Materials respond to light correctly. No plastic sheen and no flat surfaces.
- Renders are clean and stable: no noise, fireflies, flicker or aliasing. No unintended clipping.

### 6. Visual composition [7]

- One focal point, supported by contrast, colour, line and motion.
- Key poses read as flat black shapes.
- Controlled palette, with saturation reserved for what matters.
- Intentional balance and negative space. Quiet backgrounds.
- The frame reads at phone size within a second.
- Shape language, line and texture level are consistent across characters, sets and effects.

### 7. Environment and world-building [6]

- Geography holds: doors, windows and landmarks stay put across shots.
- Scale is believable against the characters.
- The place shows wear, use and history that fit the story.
- Characters are grounded: contact, shadows, footprints, moved objects.
- Time of day, weather and season are consistent within a scene.
- No visible tiling, repeated assets, floating or intersecting props.
- Generated footage: the background does not morph, and objects do not appear or vanish.

### 8. Visual effects [5]

- Correct scale: large phenomena move slowly, small ones quickly.
- Effects light the scene and are lit by it.
- An effect starts on the frame of its cause.
- Weather is complete: the falling element, its effect on surfaces and characters, the matching light and the matching sound.
- Simulations are stable: no popping, jitter or penetration.
- Motion blur is consistent. Composite edges are clean.
- The effect supports the beat and never hides the subject.

### 9. Editing and continuity [8]

- Every cut has a reason: new information, a shift in emotion or rhythm.
- Action, eyelines and screen direction match across cuts.
- The focal point of the incoming shot sits near that of the outgoing shot, unless contrast is intended.
- Each shot is long enough to read and no longer.
- Props, costume, positions and lighting are continuous. Hook-up poses match.
- Rhythm builds, and the climax is paced differently from what leads to it.

### 10. Sound design [8]

- Dialogue is intelligible, and the performance matches the intensity of the animation.
- Lip sync within one frame. Effects within two frames of the action.
- Every visible action that would make a sound has one.
- Ambience runs under every scene and changes with the location.
- Music supports the emotion and never masks dialogue.
- Clean, consistent mix at the specified loudness: no clipping, dropouts or pops.
- Silence is used on purpose.

### 11. Technical quality [7]

- Resolution, aspect ratio and frame rate match the specification. Constant frame rate.
- No dropped, duplicated, black or frozen frames.
- No flicker, crawling noise, aliasing, moire, banding or compression blocking.
- No geometry intersections, texture swimming, z-fighting or level-of-detail popping.
- No placeholder text, slates, watermarks or interface elements.
- No unintended colour shifts between shots.
- Audio meets the specification, with no sync drift.
- Generated footage: no morphing or warping, wrong anatomy, garbled text or boiling textures.
- The file plays from start to end on the target device.

### 12. Professional cinematic impact [5]

- At least one image or moment a viewer would remember the next day.
- The intended feeling is achieved.
- An identifiable point of view; the film does not look generic.
- Story, animation, camera, light and sound pull in the same tonal direction.
- Beside the benchmark, the remaining gap is specific and small.
- Nothing pulls the viewer out of the film.

## 6. Craft standards

These define what good looks like in the areas where agent-built work most often falls short. A shot that misses a standard has an objective defect.

### Rigging (scored under animation quality and character consistency)

- Joints sit at the anatomical pivots. One root on the ground, with the pelvis as its child. Left and right sides share bone orientation. Rest pose equals bind pose. Scale is 1 throughout.
- Shoulders, elbows, wrists, hips, knees and neck keep their volume in extreme poses: no collapsing, no candy-wrapper twisting, no stretching.
- Skin weights are normalised, with no vertex pulled by a distant bone, and stay within the target platform's influence limit.
- Limbs have IK and FK that switch without a pop, stable knee and elbow direction, and a foot roll through heel, ball and toe.
- Every finger joint is controllable, the thumb opposes, and the hand can close fully around an object.
- The face has independent left and right control of brows, lids and mouth corners. Lids follow the eyeball. Mouth shapes cover the dialogue.
- Clothing, armour, hair and props follow the body without passing through it.
- The rig is proven by a rendered range-of-motion test before animation starts: arms overhead, arms crossed, deep squat, forward bend, torso twist, fists, spread fingers, facial extremes.
- A rig fault seen in a shot is fixed in the rig, never hidden in the animation. Then every shot using that rig is checked again.

### Animation

- Walks and runs: the heel strikes first and the foot rolls to the toe. The pelvis is lowest just after contact and highest as the legs pass. Hips drop on the swinging side, shoulders counter the hips, and stride length matches travel speed.
- Mass sets the timing. Heavy or armoured characters take longer to start, stop and settle than light ones.
- Handling objects: the grip fits the object's shape, the body reacts at the moment the load is taken, and weight transfers through hips and legs. Check each hand separately.
- Fingers, toes, eyes and face are animated in every shot where they are visible, never left at the rig's default.
- Captured or library motion is refined for this character: retimed, reposed, with every contact replanted.

### Lighting

- One dominant key light per scene, with a clear direction and a source the audience can believe. Fill and bounce come from plausible surfaces. Rim light separates the subject where a source motivates it.
- Contrast between key and fill follows the mood (low for calm, high for tension) and stays constant within a scene.
- Colour temperature follows the source and the hour: warm low sun, cool skylight in shade, neutral overcast. Warm against cool shapes form.
- Sun height, shadow length and shadow softness agree with the time of day and the weather. Clear sun gives hard shadows; overcast and rain give soft, low-contrast light.
- Exposure is fixed per scene. Faces are exposed to read.
- Everything touching a surface has a contact shadow. Shadow direction agrees for every object in the frame and across the shots of a scene.
- Eyes carry a highlight. Skin scatters light and never looks waxy or plastic. Hair has shaped highlights.
- Interiors are lit by their windows, lamps and fires, and fall off with distance. A lamp visible in frame lights what is near it.
- Night stays readable through moonlight and practical lights, not by lifting the whole image.
- Haze increases with distance. Light shafts appear only where there is a source and something in the air.
- Light responds to events: moving figures cast moving shadows, fire flickers on nearby surfaces, and lightning lights everything, including the rain, for those frames.

### Weather and effects

Rain:

- Falls as motion-blurred streaks of varied length, in depth layers: near drops larger and faster on screen, far rain finer. Direction follows the wind and stays the same across shots.
- Shows mainly where backlit or against dark backgrounds, and brightens in the scene's lights.
- Wets what it touches: surfaces darken and gloss, puddles ripple and reflect, drops splash on ground, shoulders, heads and props, water drips from edges and runs downhill.
- Changes the characters: hair and cloth darken, cling and move heavily; posture and blinking respond.
- Comes with matching sky and light: overcast, soft shadows, lower contrast, mist in the distance.
- Stops at roofs and cover, and never passes through objects.
- Has sound that changes with the surface it hits and with being indoors or outdoors.

Other effects:

- Fire rises with turbulence and casts flickering warm light. Smoke rises, drifts with the wind, takes the scene's light and thins out.
- Dust and debris appear on the frame of contact, travel in the direction of the force and settle under gravity.
- Water lies level, flows downhill, foams at obstacles and reflects the scene around it. Splashes scale with what caused them.
- Fog thickens with distance, and lights bloom inside it.
- Wind is one force: hair, cloth, vegetation, rain and smoke move in the same direction with matching strength.
- Broken pieces have mass: they fall, bounce and come to rest, with dust that follows.

### Environment assets

- Real-world scale. Typical values: door about 2 m high, stair riser 15 to 18 cm, table about 75 cm, seat about 45 cm. Check against the character's height.
- Geometry holds at the closest camera distance: smooth silhouettes on curves, softened edges, no holes, flipped faces or flickering overlaps.
- Materials are physically based and distinguishable: wood, stone, metal and cloth each respond differently. Roughness varies across a surface.
- Surfaces show use: wear where hands and feet touch, dirt in crevices, chipped edges, water stains below openings.
- Textures stay sharp at the closest camera distance, with no stretching, seams or visible tiling.
- Objects obey gravity: they rest on surfaces, lean plausibly and sit slightly irregularly. Nothing floats or intersects.
- Vegetation fits the place and season, varies in size and age, and moves with the wind. No identical copies side by side.
- Nothing is out of period or out of region.
- Detail follows the camera: full detail for hero areas, simpler for mid-ground, simplest for background.
- The same asset has the same size, colour and position in every shot unless the story changes it.

## 7. Mismatch checks

Compare frames within each shot and across every cut. Each item below is an objective defect.

- **Size:** an object, prop or character changes apparent size against the others with no camera or perspective reason. Measure it against a fixed reference, such as a character's height or a door, in several frames.
- **Proportion:** head, hands or limbs change proportion between frames or shots.
- **Position:** a prop or character jumps place between frames or cuts, or an object changes hands.
- **Gaze:** the character looks where the story says the target is: the other character's eyes, the object under discussion, or the off-screen direction set by the previous shot. Flag any gaze that misses, floats or looks past the target, and eyes that do not converge on one point.
- **Contact:** hands on objects, feet on ground, body on seat, with no gap and no penetration.
- **World scale:** the character against doors, furniture and vehicles is the same in wide and close shots.
- **Perspective:** every object sits on the same ground plane and horizon as the set.
- **Light:** shadow direction, colour and intensity on a character match the set and the neighbouring shots.
- **Appearance:** colour, costume, hair, accessories, damage and wetness.
- **Time and weather:** sun position, rain present or absent, ground wet or dry.
- **Motion:** speed matches distance covered, and an action continues at the same speed across a cut.
- **Sound:** what is heard matches what is seen, such as footstep surface and room size.

**Fix at once.** When the project files or generation tools are available, fix a mismatch the moment it is found, before anything else is built on it. Re-render the affected frames, check them again, and check every other shot that uses the same asset, rig or setup for the same fault. When only the video is available, report the mismatch as major, or critical if a general viewer would notice, with the frames compared and the exact fix. A mismatch is never passed because the rest of the shot is good.

## 8. Common mistakes and their fixes

| Mistake | Fix |
| --- | --- |
| A beautiful shot with no job | State what the shot is for; if there is no answer, cut or restage it |
| Events follow without cause | Rewrite so each beat is caused by the one before |
| Even pacing, flat climax | Vary shot length; give the peak a hold, a silence or a closer frame |
| Off-model drift | Check each shot against the model sheet; fix the rig or regenerate from reference |
| Dead eyes | Set a gaze target, add a highlight, place blinks on thoughts and head turns |
| Gaze misses its target | Aim both eyes at the story target and match the eyeline to the neighbouring shots |
| Object or character changes size between frames | Measure against a fixed reference, correct the scale at the source and re-render |
| Rig fault hidden in the animation | Fix the weights, joints or controls in the rig, then recheck every shot that uses it |
| Floaty motion | Tighten spacing into and out of contacts, remove frames, settle sooner |
| Foot sliding | Lock planted feet; match stride length to travel speed |
| Twinning | Break the symmetry and offset the timing |
| Joint pops | Fix pole vector or rotation continuity; add keys where the curve misbehaves |
| Frozen holds | Keep breathing, a small weight shift and blinks through every hold |
| Unrefined library or captured motion | Retime, repose and replant every contact |
| Unmotivated camera movement | Lock off unless there is a reason to move |
| Crossing the line | Keep cameras on one side of the axis, or bridge with a shot on the line |
| Flat lighting | Key from the side, build a value structure, separate subject from background |
| Light continuity breaks | Light the wide shot first; keep a light-direction chart per scene |
| Floating characters | Add contact shadows and occlusion at every contact |
| Competing focal points | Lower contrast and detail behind the subject |
| Rain as an overlay | Add wet surfaces, splashes, drips, wet hair and cloth, overcast light and a rain sound bed |
| Effects at the wrong scale | Slow them down and raise the detail scale |
| Effects with no interaction | Add interactive light and secondary elements on the frame of the cause |
| Accidental jump cut | Change shot size or angle, or cut away between them |
| Sound as an afterthought | Spot every shot and build dialogue, Foley, effects and ambience, music |
| Flicker and noise | Raise samples, stabilise light caches or denoise across frames; regenerate generated shots |
| Morphing in generated footage | Shorten the shot, strengthen the reference, regenerate, or repair frames by hand |
| Approving from one attractive still | Review in motion before scoring |

## 9. Scoring

Rate each category 0 to 5. Points = weight x rating / 5. Total out of 100.

| Rating | Level | Meaning |
| --- | --- | --- |
| 5 | World-class | Holds up beside the benchmark. Minor issues at most. |
| 4 | Professional | Broadcast and streaming standard. Minor issues only. |
| 3 | Competent | Works, with major issues. |
| 2 | Weak | Has a critical issue. |
| 1 | Poor | Fails the purpose of the category. |
| 0 | Absent | Missing or broken. |

Severity:

- **Critical:** a general viewer notices at normal speed, or it breaks story comprehension, character identity or the delivery specification. Blocks approval. Caps the category at 2.
- **Major:** a trained viewer notices at normal speed. Must be fixed or waived in writing. Caps the category at 3.
- **Minor:** seen only on close or repeated viewing. Polish.

Tag every issue **objective** (a measurable defect, a missed craft standard, a mismatch, or a break with the project's own stated rules) or **artistic** (a choice that could reasonably go another way). Artistic notes are options and are never critical, unless the choice contradicts the brief.

Verdict, taking the lower of what the score and the conditions allow:

| Verdict | Score | Conditions |
| --- | --- | --- |
| World-Class Quality | 90 to 100 | No critical or major issues open. No category below 4. |
| Production Ready | 80 to 89 | No critical issues open. No category below 3. Any open major issue waived in writing by the project owner. |
| Needs Revision | 60 to 79 | Also at any score while a fixable critical issue is open. |
| Reject | Below 60 | Also when storytelling or animation is rated 1 or 0, or the problems need a rebuild. |

Rules:

- When unsure between two ratings, give the lower. A 5 is rare.
- A category that does not apply by design is marked not applicable, and the score is rescaled: points earned divided by points available, times 100.
- A review without sound is provisional and picture-only. A final verdict needs the full mix.
- Scores change on re-review only when the fix has been seen in the new render.

## 10. Report format

Return every review in this structure. Keep it specific and short.

```markdown
# Review: [project] / [version] / [date]

**Verdict:** [Reject | Needs Revision | Production Ready | World-Class Quality]
**Overall score:** [n]/100 ([final | provisional, picture only])
**Reviewed from:** [file, resolution, frame rate, with or without sound, how evidence was gathered]
**Brief and benchmark used:** [links or "assumed"]

## First impression
[Two or three sentences: what a first-time viewer understands and feels.]

## Category scores
| # | Category | Rating (0-5) | Points | Main reason |
| --- | --- | --- | --- | --- |

## Critical issues (must fix)
| ID | Shot | Timecode | Category | Objective or artistic | What is wrong | Why it matters | Fix |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Major issues (important improvements)
| ID | Shot | Timecode | Category | Objective or artistic | What is wrong | Why it matters | Fix |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Mismatches
| ID | Shots or frames compared | Type (size, gaze, position, light, ...) | What differs | Fixed now, or fix required |
| --- | --- | --- | --- | --- |

## Minor polish
- [shot, timecode: note and fix]

## Artistic options
- [a choice that works but could go another way, the alternative, and what it would gain]

## Shot by shot
| Shot | Status (Approve / Fix / Redo) | Issue IDs | Note |
| --- | --- | --- | --- |

## What works
- [strengths to protect during revisions]

## Not reviewed
- [anything that could not be judged, and why]

## Next step
[The three fixes that would raise the score most, in order.]
```

For a single shot or a quick check, keep the verdict, the issues, the mismatches and the next step, and drop the sections that do not apply.

## 11. Definition of approved

Work is approved only when:

- A first-time viewer understands the story and feels what the brief intended.
- No critical issue is open, and every major issue is fixed or waived in writing.
- Every shot has been reviewed in motion and against its neighbours.
- No mismatch of size, position, gaze, contact, light or appearance is open in any shot.
- The final file, with final sound, has been checked against the delivery specification.
- Every claim in the report rests on something actually viewed, heard or measured.

The job is not to say whether an animation looks good. It is to find everything that separates it from an exceptional, emotionally powerful, cinematic film, to say exactly how to close that gap, and to withhold approval until it is closed.
