# Live2D Web Rig

A Codex skill for building and debugging layered 2D characters in WebGL and Canvas. Use it to bind an outfit, trace a slipping eyelid, or find the first frame where a hand passes through a sleeve.

[Install](#install) · [Skill instructions](skills/live2d-web-rig/SKILL.md) · [Rigging guide](skills/live2d-web-rig/references/rigging.md) · [Interactive demo](https://cryus-2000.github.io/live2d-web-rig/)

## Install

Ask Codex to install the skill from this repository.

```text
Install the Codex skill at https://github.com/cryus-2000/live2d-web-rig/tree/main/skills/live2d-web-rig
```

For a manual install, copy the entire [live2d-web-rig folder](skills/live2d-web-rig/) into `$CODEX_HOME/skills/` or `~/.codex/skills/` if `CODEX_HOME` is unset. Restart Codex, then open a workspace with the artwork or rig you want to work on.

## Try it on your character

**Start with layered art**

> Use $live2d-web-rig to map the head, hair, glasses, sleeves, and hands in my artwork. Match the resting pose first, then bind a glasses adjustment and check the wrist at full reach.

**Debug an existing gesture**

> Use $live2d-web-rig to find the first frame where the rear fingertips slip through the front sleeve. Check the return motion, reverse it halfway, and repeat with the jacket off.

**Check facial animation**

> Use $live2d-web-rig to fix double lashes during a blink. Preserve the lower lashes and eye makeup. Test half-closed eyes, a full blink, and speech while changing expressions.

The skill works with your project's renderer and editable inputs. It includes a [frame-by-frame review guide](skills/live2d-web-rig/references/rigging.md) and a [read-only PNG checker](skills/live2d-web-rig/scripts/check_parts.py). It does not require the example character.

## Showcase · COLAFAX

[![Silver Mist at a coastal crossing and Nightfall with arms folded in the studio](showcase/colafax.webp)](https://cryus-2000.github.io/live2d-web-rig/)

[**Silver Mist**](https://cryus-2000.github.io/live2d-web-rig/#silver) · [**Nightfall**](https://cryus-2000.github.io/live2d-web-rig/#night) · [**Blink study**](https://cryus-2000.github.io/live2d-web-rig/showcase/blink.html) · [**Skydeck at sunset**](https://cryus-2000.github.io/live2d-web-rig/?scene=deck#night) · [**Command Hall**](https://cryus-2000.github.io/live2d-web-rig/?scene=bridge#night) · [Download the standalone HTML](https://raw.githubusercontent.com/cryus-2000/live2d-web-rig/main/index.html)

The demo runs in a WebGL 2 browser, including offline. It opens in English. Choose **中文** or **EN** in the header to switch languages without interrupting a pose.

- COLAFAX opens in **Nightfall** with a straight vest, asymmetric culottes, light makeup and a fine ear chain. Open **Outfit** to switch to **Silver Mist** or change individual pieces. Both outfits share the same face, glasses, hair clip and earrings.
- To recreate the earlier Nightfall look, choose **Fitted**, **Skirt**, **Natural** and **Aperture**, then turn off **Hold strap**.
- Both outfits support all ten actions. Press **P** to fold or release the arms. Try switching jackets or outfits while holding a pose. **Settings → My presets** saves the clothing and appearance together.
- Use **[** and **]** to cycle through 28 expressions. Try **Brow lift** with **Mix → Blush**.
- Under **Scene**, choose **Command Hall** for an industrial operations room with a raised workstation platform, four camera views, and a route map synchronized with an elevation profile, or **Skydeck** for an industrial skyline at sunset. Both scenes were built in Blender. Use **More** to adjust the lighting or turn off motion.
- Drag to pan, scroll to zoom, or press **F** for focus mode. Export a transparent PNG, a PNG with scenery, or a silent WebM in supported browsers.

### Blink study

[Scrub through the blink](https://cryus-2000.github.io/live2d-web-rig/showcase/blink.html) or select **Closed eyes** to stop at 1.420 seconds. The study shows 17 frames rendered with Spine Canvas 4.2.121. Each eye switches between seven intermediate poses and a separate closed lid. Follow the ends of the lashes and the hair above the glasses as the eyes close.

The interactive COLAFAX demo is an example built with a custom browser renderer. The public demo includes its runtime images and scripts. Editable artwork, Spine data, Blender projects, and private build tools are excluded. This is an independent project with no Cubism SDK dependency.

## Check a parts manifest

From the repository root, run the checker with Python 3. It uses only the standard library.

```sh
python skills/live2d-web-rig/scripts/check_parts.py index.html
```

The demo uses one shared rig with 223 entries in its main layer list. The checker can also read a [compatible local manifest](skills/live2d-web-rig/references/rigging.md#part-checker). It reports duplicate IDs, invalid pixel fields, missing images, dimension mismatches, and corrupt PNG chunks without running the page. Check movement and occlusion in the rendered frames.
