---
name: engineered-within
description: "Create @EngineeredWithin-style 9:16 vertical 3D mechanical engineering cutaway explainers ('How X Works' — engines, gearboxes, watches, locks, turbines, firearms, hydraulics, transmissions). Features studio-lit PBR CAD-style cutaways, precision animated gear/linkage kinematics, transparent housings, glowing force/fluid/heat vectors, clean technical callouts, and smooth macro dives via Three.js or Blender + FFmpeg. Use when the user asks for an EngineeredWithin style reel, 3D mechanical cutaway Short, or vertical CAD engineering explainer."
---

# EngineeredWithin — 3D Mechanical Engineering Cutaway (`9:16`)

Build tight, high-precision vertical (`1080×1920`, `30 fps`) 3D mechanical cutaway Shorts modeled on **`@EngineeredWithin`** — turning complex machines into mesmerizing, crystal-clear visual teardowns.

## 1. Visual Identity & CAD Studio Look
- **Studio Stage:** Matte dark graphite cyclorama (`#0B101A`–`#161E2E`) with crisp 3-point studio lighting + specular rim light to catch chamfered metal edges.
- **Materials:** Brushed steel, machined aluminum, brass/copper coils (`#D97706`), anodized gunmetal, rubber seals, and frosted glass X-ray housings (`opacity: 0.20–0.32`).
- **Cutaway & Exploded Modes:** Clean planar section cuts (housing sliced open at 90°/180° with red/amber section-cap highlight) and true-axis exploded assemblies.
- **Energy & Force Coding:** Glowing cyan (`#06B6D4`) for electrical/hydraulic flow, fiery orange-red (`#F97316`/`#EF4444`) for combustion/pressure/torque, sky blue (`#38BDF8`) for intake/cooling.
- **Callouts:** Thin `1.5 px` crisp leader lines with target dot and monospace/geometric part names (`JetBrains Mono` / `Inter Bold`), max 2 on screen at once, strictly inside the 80% vertical safe zone.

## 2. Script & Vertical Pacing (`45–65 s`)
- **0–3 s Hook:** Open mid-motion on the machine running at real speed, then immediately slice the outer casing open (`"Inside this tiny lock, five brass pins decide everything..."`).
- **3–45 s Cause-and-Effect Chain:** Follow the exact mechanical sequence step-by-step; drop into `0.15×` slow motion for high-speed events (ignition, pawl catch, valve lift).
- **45–60 s Reassembly Payoff:** Snap the housing shut at 1× speed and deliver a sharp engineering punchline.
- **Beat Cadence:** New cutaway angle, part glow, or motion phase every **1.5–2.5 s**.

## 3. Pipeline & Audio
- **Engines:** Default to deterministic **Three.js + GSAP + FFmpeg** for fast vertical Shorts, or **Blender (`bpy`/EEVEE/Cycles)** for hero photoreal mechanisms.
- **Kinematics:** Exact gear ratios, crank-slider trig, and zero mesh clipping.
- **Audio:** Confident dry engineering narration (`~160–175 WPM`), crisp mechanical foley (metallic clicks, pneumatic hiss, gear whirr, soft UI callout ticks), subtle modern tech pulse at `-19 dB`, mastered to **`-14.0 LUFS` / `-1.5 dBTP`**.
