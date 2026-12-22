---
name: "video-to-mocap-prompt"
description: "Use when writing an AI video prompt whose output will be motion-captured (SAM 3D Body, GVHMR, Rokoko Video, Move.ai, DeepMotion): locked camera, grid studio, full-body framing, timed beats."
---

# Video-to-mocap prompt

Convert the user's action beat into one AI video prompt whose output a monocular mocap solver can track (SAM 3D Body, GVHMR, Rokoko Video, Move.ai, DeepMotion). Trackable motion always beats cinematic style.

If the beat breaks a rule below (off-screen entrance, hidden hands, heavy effects), restage it to comply and say what changed in one line.

## Rules (every prompt)

**Camera.** Static tripod, one continuous take: no pan, tilt, zoom, dolly, shake or cuts. Lens 35–50 mm, level, 1.5–2.0 m high. 24 fps, fast shutter.

**Framing.** Every actor is visible head to toe in every frame, inside the central 75% of frame. No entrances or exits: actors start on their marks and run-ups happen in shot. Standing height is 45–55% of frame, or 35–40% only when a jump or hover needs headroom.

**Staging.** Play the main action 30–45° off camera, travelling across the frame, never straight toward or away from the lens. Crouches, bends and leans must read in three-quarter or side view.

**Set.** Matte white wall, thin grey horizon line, matte off-white floor with a thin grey 1 m grid. Even studio light, soft contact shadows only. No props, smoke, fire, sparks, thruster flames, debris, fog or reflections.

**Sound.** None: no music, dialogue, voice-over or sound effects. Turn audio generation off where the model has that setting.

**Actors.** One dark, distinct colour per actor. Fitted clothing, no capes or loose cloth. Proportions and armour bulk match the target 3D character as closely as possible. Face or visor clearly distinct from the back of the head. Hands open and clear of the torso unless gripping.

**Motion.** Real weight, planted feet that do not slide, clear anticipation and settle. Hands, feet and head crisp in every frame. Slow explosive beats (jump, throw, impact) to about 70% speed so limbs never smear. Lifts stay within 0.6–1.0 m.

**Contact.** Name which hand touches which body part, on which side. Both hands stay visible, thumb and fingers visibly wrap, the grip holds at least 1 s, and bodies never pass through each other. Avoid long limb crossings.

**Timing.** 0–1 s: neutral A-pose with a gap between actors. Then the action. End on a still pose held at least 1 s.

**Reference.**
- Start image: lock camera, grid and horizon to that frame and use no other image. Every actor must already be fully in it.
- Character sheet: state that it shows ONE character (no clones, no panels) and replace its background with the grid studio.

## Output

1. **Settings.** Model, duration 8–12 s, 16:9, 480p by default (720p or 1080p only when the user asks for a final mocap take), audio off, start image or image reference.
2. **One copy-paste prompt**, in this order:
   1. Reference and single-subject lock, if a reference is used
   2. Locked camera, grid studio, no effects
   3. Scale and safe zone
   4. Timed beats: calibration pose → action with body angle and contact points → held final pose
   5. Lens, 24 fps, sharp limbs, no sound
3. **Reject and regenerate if:** an actor is cropped or leaves frame, the camera drifts, limbs smear, feet slide, limbs swap or multiply, a contact hand is hidden, or body proportions change.