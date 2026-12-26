# Official Google Flow, Veo 3.1 & Omni Prompt Grammar

Use this reference after storyboard planning (`scripts/plan_edu_storyboard.py` or `scripts/translate_classical_brief.py`) and when compiling prompts via `scripts/compile_flow_prompts.py`. Grounded in official Google Flow & Veo 3.1 prompting guidance across both `16:9` and `9:16` formats.

## 1. Core 6-Part Formula (Front-Loaded)

Veo and Omni weight opening words most heavily. Write like a film director's shot list using active verbs—never a comma-separated keyword cloud:

```text
[Shot Type & Single-Axis Camera Move] + [Subject / Apparatus / Character Anchors] + [Single Continuous Action & Physics] + [Context / Environment] + [Lighting & Optical Grounding] + [Audio: Concrete Foley & Ambience]
```

## 2. Mode-Specific Prompt Split (`t2i`/`i2i` vs. `i2v` vs. `start_end_frames` vs. `r2v` vs. `t2v`)

| Flow Mode | What to include | What to omit |
| --- | --- | --- |
| **Storyboard Still (`t2i` / `i2i`)** | Full visual blueprint: shot scale, angle, character/apparatus anchors, exact lighting/time of day, 35mm optical grounding, and genre-appropriate negative space (`left`/`right` third for `classical-poetry`, `lower-third` for `16:9` horizontal captions, or `15%–62%` vertical upper-center sweet spot for `9:16` safe zones). | Multi-beat motion stories, floating formulas, signage, or any rendered text/watermarks. |
| **Single Start-Frame (`i2v`, default)** | **Focus 100% on WHAT MOVES**: one active-verb camera move, one continuous physical/optical action (`entry_state_from_prev` → `exit_state_to_next`), environmental physics, and `Audio: ...`. | **Do NOT re-describe static background, wardrobe, or face details already visible in the start image.** |
| **Start + End Frames (`i2v -i start -e end`)** | Same camera viewpoint/lens across both frames; describe the smooth physical state transition between State A and State B (e.g., prism dispersion, chemical color change, slow same-axis push-in). | Angle changes or reverse-shot cuts between start and end frames (causes geometric morph warping). |
| **Reference-to-Video (`r2v` / Ingredients)** | Explicitly name the role of each `--ref` image and/or inline `@Character` entity (`@Alex`, `@Lin`), establish spatial framing (e.g. 180-degree conversational axis), one camera move, one action, and `Audio: ...`. | Unsupported ref counts (`veo-lite`/`veo-fast` max 3; `omni-1.2-flash` max 7; `veo-quality` 0). |
| **Text-to-Video (`t2v`)** | Complete front-loaded 6-part visual + motion + negative-space + `Audio:` blueprint. | Conflicting multi-axis camera moves or multiple scene cuts in a single clip. |

## 3. Single-Axis Camera Vocabulary

Choose **at most ONE** camera behavior per clip:

- **Locked / Workbench**: `Static locked-off camera`, `Locked 45-degree overhead workbench shot`
- **Push / Pull**: `Camera slowly pushes in`, `Camera gently pulls back`
- **Pan / Tilt**: `Camera executes a slow horizontal pan right`, `Subtle slow tilt upward`
- **Track / Arc**: `Camera tracks smoothly alongside the subject`, `Gentle slow arc left`
- **Crane / Aerial**: `Slow crane rise revealing the valley`
- **Conversational Realism**: `Subtle handheld documentary micro-movement`

## 4. Native Audio & Foley Syntax (`Audio:`)

- Separate visual action from sound explicitly with `Audio: ...` at the end of every video prompt.
- Name concrete physical sound textures (`crisp glass dropper click, gentle water ripple`, `quiet Taipei MRT station chime in the distance`, `mountain wind through wet pine needles`).
- **External TTS + BGM (`--external-audio`, default)**: always end with `no dialogue, no speech, no background music` so Flow does not hallucinate competing voices or music under your post-production mix.
- **Flow-native sound/dialogue (`--no-external-audio`)**: omit the suppression suffix and specify exact ambient or spoken cues cleanly.

## 5. Unsupported Parameters & Start+End Frame Criteria

- **No `--negative-prompt` or `--seed`**: Google Flow (`https://flow.google.com/`) and `gflow-cli 0.117.0` do not accept separate negative-prompt or deterministic seed parameters. Keep prompts affirmative and front-loaded, place concise visual/audio exclusions inline (never as a trailing keyword dump), and achieve cross-shot repeatability through start frames (`-i`), reference ingredients (`--ref`), and saved Character entities (`--reference-entity` + `@Name`).
- **Never write `"reserved for subtitles"` or `"for captions"` inside video prompts**: Veo and Omni attend to the noun `"subtitles"` / `"captions"` and can hallucinate fake burnt-in caption boxes or gibberish lettering at the bottom of the moving clip. Always describe negative space optically (`"calm uncluttered lower-third negative space, no on-screen text"`).
- **When to use Start + End Frames (`-i` + `-e`) vs. Single Start Frame (`-i` only)**:
  - Use **`-i` + `-e`** ONLY when the camera stays on the **same optical axis/location** while the subject or diagram transitions smoothly from State A to State B (e.g., unlit prism → dispersed rainbow spectrum; empty slide → stained wet mount; note `omni-1.2-flash` caps `--duration <= 10` whenever `-e` is supplied).
  - Use **single start-frame `-i` (or `r2v`)** whenever cutting to a new camera angle, shot scale, or reverse eyeline.
