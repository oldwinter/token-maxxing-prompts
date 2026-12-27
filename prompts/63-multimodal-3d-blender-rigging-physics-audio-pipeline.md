> 🌐 [简体中文原版](../zh-CN/prompts/63-multimodal-3d-blender-rigging-physics-audio-pipeline.md) · [Back to README](../README.md)

# 63. End-to-end 7-step multimodal 3D modeling, rigging, physics, VFX & audio pipeline

> Source: [歸藏 (@op7418) on X](https://x.com/op7418/status/2136314128528740462) (Dec 25, 2026 · 46.4K views · 497 likes · 496 bookmarks; originally published in Simplified Chinese).

Drive **GPT-6.3 Astra + Blender + GPT-Image + Codex sound generation** end-to-end—with zero dedicated 3D SaaS platforms like Tripo—to take a character or prop from concept reference images all the way to a rigged, textured, physically simulated, dust-VFX-lit, and foley-scored 3D animation, verified frame by frame at every stage.

**The Verified 7-Step Pipeline (Translated from `@op7418`)**

1. **Reference → 360° video → frame extraction → 3D modeling**: Generate concept reference images, turn them into a 360° turnaround video, extract multi-angle keyframes, and build the 3D mesh in Blender.
2. **Texture repainting & dual-UV unwrapping**: Use **GPT-Image** to repaint/refine PBR textures, unwrap cleanly into **two UV sets**, and map textures onto the model.
3. **Full skeletal rigging**: Rig the entire articulated asset cleanly *(benchmark achieved in `@op7418`'s real run: **2,968 editable objects, 1.31M triangles, 167 bones**)*.
4. **Video-driven animation & motion polish**: Retarget/bind motion from reference video, tuning center of gravity, footwork/stride contact, and joint trajectories.
5. **Physics simulation**: Simulate physical interactions (e.g., tuning realistic impact response on a target dummy/object).
6. **Volumetric VFX polish**: Enhance atmosphere and impact feedback (e.g., volumetric scattering dust clouds kicked up by strikes).
7. **Procedural / AI sound design**: Use **Codex sound generation** to synthesize synchronized footsteps, impact hits, and mechanical/robot servo audio, then mux with the final render.

**Copy-paste (7-Stage Multimodal 3D Pipeline Prompt — English Translation):**

```
Drive an end-to-end 7-stage 3D production pipeline in Blender using only local Blender scripting (Python `bpy`), GPT-Image, and Codex audio generation (no external 3D SaaS like Tripo) to create <subject & action scene, e.g. an articulated mech performing a strike on a target dummy>.

Work in a dedicated project folder with versioned `.blend` checkpoints (`stage01_model.blend` through `stage07_final.blend`), and render multi-angle / frame-by-frame visual previews after EVERY stage to verify quality before advancing:

Stage 1 — Concept, 360° Turnaround & 3D Modeling
- Generate multi-view reference images and a 360° turnaround video; extract clean orthographic/turntable frames and script modular, editable Blender geometry matching proportions and silhouette from every angle.

Stage 2 — GPT-Image Texture Repainting & Dual-UV Mapping
- Unwrap cleanly with two UV sets (e.g., primary albedo/material detail + secondary decal/wear/lightmap UV), use GPT-Image to generate/repaint crisp textures aligned to the UV layout, and verify zero stretching or seam artifacts in rendered close-ups.

Stage 3 — Articulated Skeletal Rigging
- Build a clean hierarchical armature with proper naming, bone roll, constraints/IK, and weight painting / mechanical parenting so all sub-parts deform or articulate without clipping or detachment.

Stage 4 — Video-Guided Motion & Trajectory Polish
- Bind and refine the target motion sequence from reference footage; inspect adjacent frames closely to dial in center of gravity, foot planting (no sliding), anticipation, follow-through, and smooth joint arcs.

Stage 5 — Physics Simulation
- Add and bake physically grounded secondary interaction (e.g., rigid-body/soft-body impact reaction on the struck target), tuning mass, damping, and impulse timing so hits feel weighty.

Stage 6 — Lighting & Volumetric VFX
- Tune cinematography, materials, and volumetric scattering VFX (such as floating dust plumes triggered on impact) using fast preview renders while iterating, then lock exposure and contrast.

Stage 7 — Codex Audio Generation & Final Composite
- Generate frame-accurate audio layers via Codex sound generation (footsteps, strike impacts, mechanical/motor servos, room tone), align them to animation keyframes, render the full-quality final video with muxed audio, and inspect the finished export end-to-end.

After each stage, inspect the rendered frames like a demanding 3D supervisor—fix any clipping, UV distortion, floating feet, or awkward timing before checkpointing and moving on. At the end, report object/triangle/bone counts, checkpoint files, final render path, and any remaining imperfections.
```

**Notes**

- **Why stage checkpoints + frame inspection are essential**: 3D errors compound brutally—a bad UV seam in Stage 2 or flipped bone axis in Stage 3 ruins Stages 4–6. Saving numbered `.blend` checkpoints and inspecting multi-angle renders after every stage keeps the agent grounded in real visual feedback.
- **Scale demonstrated in the wild**: `@op7418`'s run proved a coding agent driving Blender directly can manage film/game-grade complexity (**2,968 editable objects, 1.31 million triangles, 167 bones**) without relying on black-box mesh generators that output uneditable fused blobs.
- Pairs directly with [Prompt 37 (Professional-grade iterative polish + blind critic subagent)](37-professional-grade-iterative-polish.md) for final frame-by-frame visual QA.

**Origin**

- [歸藏 (@op7418) on X](https://x.com/op7418/status/2136314128528740462), Dec 25, 2026 — 46.4K views, 497 likes, 496 bookmarks.
- Verbatim 7-step Chinese workflow preserved in the [Simplified Chinese edition](../zh-CN/prompts/63-multimodal-3d-blender-rigging-physics-audio-pipeline.md).
- Limit: requires a local Blender installation with Python (`bpy`) CLI access, image/video generation tooling, and GPU headroom for Cycles/EEVEE preview and final renders.
