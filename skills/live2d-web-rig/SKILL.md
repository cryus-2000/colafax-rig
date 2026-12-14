---
name: live2d-web-rig
description: Create or debug Live2D-style interactive portraits in WebGL or Canvas. Use for layered artwork, outfit swaps, joint and sleeve binding, facial animation, hair physics, gesture clipping, and mobile rendering issues in browser-based 2D character rigs.
---

# Live2D Web Rig

Find the editable inputs and the first frame where the rig deviates from the intended pose. Keep changes scoped to the requested character, motion, or rendering path. Distinguish browser behavior from what the user can edit in Spine or Cubism.

## Establish a baseline

- Trace the path from the texture manifest through coordinate transforms, draw order, animation state, and the build entry point. With only a bundled page, inspect its embedded data and interactions. Identify which source assets are actually available.
- For a new rig, match one outfit to the reference at rest. Test one gesture that crosses layers to verify the relationship between shoulder, elbow, wrist, hand, and clothing before extending the rig to other outfits.
- For a compatible manifest or a page with an inline JSON layer array, run `python <skill-dir>/scripts/check_parts.py <path-to-file>`. The read-only checker validates IDs, origin fields, dimensions, image references, and PNG structure. For other data formats, use the project's own checks.
- To reproduce a defect, record the outfit, jacket, accessories, expression, camera, motion progress, and device. Fix the timestep, suspend idle motion and pointer tracking, and save the last good frame and the first bad frame.

## Isolate the fault

| Symptom | First check | Repair strategy |
| --- | --- | --- |
| Duplicate arms, gaps, or missing straps after hiding a jacket | Start with the inner outfit. Reveal shoulders, sleeves, straps, and props in order. | Separate replacement layers from attached accessories. Use the area swept by each limb to identify missing artwork. |
| Ghost lashes or a drifting mouth | Freeze the head. Test half and full blinks and maximum mouth opening across expressions. | Remove duplicate features from the base. Drive eyeliner and eyelids with a shared curve, and mouth corners and interior in one local frame. |
| Head stretching or clothing moving in the wind | Disable breathing. Test head rotation and wind separately. | Apply a rigid head transform, weight the hair tips independently, and anchor the collar to the torso. |
| Fingers clipping through sleeves or two hands adjusting glasses | Slow down the crossing, hand swap, and return. Reveal layers individually. | Give each wrist one active driver. Anchor cuff and palm to the wrist and mask local intersections. |
| Only a mesh on mobile or a box around glasses | Compare the normal canvas, debug overlay, transparent export, and restored presets. | Identify the affected render pass before changing visibility, texture sampling, or alpha blending. |

For geometry, occlusion, and frame-level checks, consult the relevant section of [Rigging and verification](references/rigging.md).

## Verify the result

1. In each affected outfit, test entry, hold, return, mid-motion reversal, and wardrobe changes. Inspect adjacent frames around maximum bend, first contact, and separation.
2. Restore blinking, breathing, and tracking. Repeat the gesture. Confirm expression changes preserve framing and outfit changes release drivers for hidden parts.
3. Test the actual deliverable. Report the repair, combinations tested, and untested devices. Distinguish data checks from visual evidence and retain representative frames.
4. If the user requests publication, review the diff, publish only the authorized files, and verify the deployed version. Keep working art and test captures local unless requested.
