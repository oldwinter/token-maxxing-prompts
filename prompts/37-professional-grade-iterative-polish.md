> 🌐 [简体中文版](../zh-CN/prompts/37-professional-grade-iterative-polish.md) · [Back to README](../README.md)

# 37. Professional-grade iterative polish

> Source: [Alex Albert (@alexalbert__, Head of Claude Relations at Anthropic) on X](https://x.com/alexalbert__/status/2135109365401309225) (Dec 21, 2026 · 443K views · 7,835 bookmarks).

Push an autonomous agent past a passable first draft on visual, motion, or interactive work: study real-world references, render and inspect every detail, bring in a fresh subagent to critique it, and reserve time for a full-quality final render.

**Copy-paste:**

```
I want the work you produce to reach a level that would genuinely impress professionals who do this for a living. Take as much time as you need — I want you to polish it slowly and carefully. I will not be around to answer questions, so make all creative decisions yourself.

First, carefully study real-world reference material, then build a rough version that runs cleanly from start to finish. Next, spend most of your time reviewing and improving your own work. Render the output, zoom in closely, and compare it item by item against the reference material. Inspect consecutive adjacent frames to catch any flicker or unnatural motion. If this is an interactive piece, actually play through and use it the same way I would. Find the weakest visual area, fix it, and inspect again.

I will notice very subtle flaws — even a single tree in the background or a patch of water that looks slightly off. If something still feels wrong after several rounds of tweaks, feel free to scrap it and rebuild it from scratch.

When you think you are done, treat that as your first draft. Have a fresh subagent that was not involved in building it inspect the rendered output like a demanding professional and give a thorough critique. Then do a full end-to-end polish pass from start to finish.

Use fast previews while iterating, and reserve plenty of time for the full-quality final render. Once the final version is rendered, inspect it closely yourself, then tell me honestly what still falls short and what you were unable to verify.
```

**Notes**

- Best suited for visual, 3D, motion, shader, generative art, game, or interactive UI work where the agent can actually render frames or launch the artifact to inspect it.
- Treating the "finished" state as a first draft and bringing in a fresh, uninvolved subagent breaks the builder's blind spot and catches defects the original context rationalized away.
- **Practical Tip (blind critic isolation)**: When invoking the fresh picky-expert critic subagent, pass **only** the rendered final frames and reference images—**omit the creator's working notes, iteration history, and struggles**. As Alex Albert noted in the reply thread (corroborated by [@studio_yebisu](https://x.com/studio_yebisu/status/2135120465295474968)), seeing the builder's effort causes the critic subagent to empathize and grade too softly.
- Asking the agent to report what still falls short and what it could not verify gives you an honest punch list instead of a polished sales pitch.

**Origin**

- [Alex Albert (@alexalbert__, Head of Claude Relations at Anthropic) on X](https://x.com/alexalbert__/status/2135109365401309225), Dec 21, 2026 — 443K views, 7,835 bookmarks.
- Reply-thread blind-critic tip corroborated by [@studio_yebisu](https://x.com/studio_yebisu/status/2135120465295474968).
- Limit: not yet run and measured by this repo. Open a PR with your result.
