# Rigging and verification

## Parts and coordinate systems

1. Record each part's source canvas, origin, axis directions, pivot, parent, and visibility conditions. Use the character's left and right for anatomy. Record screen direction separately. Close-up faces, gesture references, and full figures often use different scales.
2. Add the crop origin to a local point, map it into body space, then apply bone and camera transforms. Use two shared landmarks to solve scale and rotation and a third to measure residual error. If a wrist lines up at only one zoom level, check for a second application of the device pixel ratio.
3. Alternate between the reference and the composite at rest. Inspect edges on dark, light, and checkerboard backgrounds. Clear gaps between hair strands selectively to preserve eye whites, lens reflections, and metal highlights.
4. Hide the occluding layer and overlay the silhouettes at the limits of motion. Fill the areas that become exposed, such as armholes, inner sleeves, collar backs, or skirt linings. Match line weight, light direction, and hardware placement. Keep lettering and symbols on separate layers or use verified source art.

### Example attachment plan

| Anchor | Parts | Check |
| --- | --- | --- |
| Torso | Inner top, jacket panels, zipper, shoulder straps, chest buckle | Hiding the jacket preserves the inner top and respects each accessory toggle. |
| Upper arm and forearm | Sleeve cap, fabric, pocket, cuff, bracer, glove | The cuff wraps the wrist through flexion. The glove follows the thumb. |
| Two endpoints | Sleeve chain, crossbody strap | Attach both ends, let the middle sag, and hide only the segment that passes behind the forearm. |
| Belt | Skirt panels, lining, camera, pouch, charm | Rigid accessories swing from their mounts without stretching as the torso moves. |

## Gesture transitions

- Measure the upper arm and forearm at rest. Drive the elbow from the shoulder, then compute `wrist = elbow + projectedLength × (cos θ, sin θ)`. Use that wrist for both cuff and palm. Foreshortening can reduce projected length. Check for abrupt changes at extreme angles and during the return.
- If multiple gestures share an arm, release the previous driver before handing it over or blend the joint targets with one solver. On rapid clicks, reverse from the current progress rather than restarting the pose.
- For folded arms, tuck the rear arm first. Project each rear fingertip onto the front forearm centerline. While the projection lies between elbow and wrist, compare signed distance with local sleeve width, fingertip radius, and the intended side of contact. Adjust curl or trajectory when a fingertip extends beyond the sleeve silhouette. Draw order alone cannot hide it there.
- Transform palm, thumb, and finger roots with the same wrist. Interpolate the finger joints when possible. With only two hand sprites, switch during occlusion or at the closest silhouette match. Check adjacent frames for duplicated fingers.

## Face, hair, and rendering

- At full closure, check iris clipping against the lid mask. Preserve lower lashes and makeup. Offset the crease from the upper lid. Combine speech and expression at shared mouth corners, then test closed, half-open, fully open, and returning states.
- If a rectangular outline near the glasses disappears with debugging off, inspect the overlay. If it appears only on transparent output, inspect premultiplication and blending. If it follows a crop boundary, inspect atlas padding, UVs, and minification. Preserve intentional highlights.
- Pin hair roots and give the tips more rotational inertia and wind response. Use fixed substeps or cap integration time. Check the first frame after returning from a background tab. Isolate wind and confirm clothing anchors stay fixed.
- Keep the solid pass active under the wireframe. Compare opaque pixel coverage with the overlay enabled and disabled. Retest reload, preset restore, and leaving the parameter panel. Record the browser and graphics backend and distinguish emulation from a physical device.

## Frame checks

Choose combinations relevant to the defect. For a shared folded-arm gesture, test each outfit with and without the jacket, then change outfits mid-motion. Sample normalized progress from 0 to 1 and back, increasing the sampling rate around contact.

| Phase | Automated check | Visual check |
| --- | --- | --- |
| Rest and return | Anchors return to baseline. Previous drivers release control. | No stray fingertips or stale sleeves. |
| Wrist and cuff | Sample alpha along the wrist axis, excluding intentional openings. | Continuous contours, natural bends, and correct palm orientation. |
| Expression and outfit switches | Compare zoom, pan, and framing before and after. | Glasses align with eyes and speech shows a single mouth. |
| Export and restore | Check dimensions, transparency, and restored presets. | No debug lines, mask borders, or missing character. |

## Part checker

`scripts/check_parts.py` runs with the Python 3 standard library. Pass a local HTML page containing a literal `const layers=[...]` JSON array, or a standalone JSON manifest. For a manifest, place each PNG next to it as `<id>.png` unless the item includes a `src` field.

```json
[{"id":"sleeveL","layer":"arms","x":320,"y":480,"w":144,"h":236}]
```

Use integers for the crop origin and positive integers for width and height. IDs must be unique ignoring case. The checker expects a Base64 PNG data URL for every HTML part and any explicit `src`. It never executes the page or requests remote resources.

Exit code `0` means all parts passed, `1` indicates part-level errors, and `2` indicates an input or usage error. The checker reads PNG headers and chunk checksums. It does not decode pixels or test visual alignment. Avoid assuming a single canvas boundary for parts from multiple sources.
