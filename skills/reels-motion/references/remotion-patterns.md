# Remotion & FFmpeg Patterns for Reels

## Remotion Project Bootstrap

Scaffold a new project (non-interactive):
```bash
npx create-video@latest reel-project --template blank --tailwind
cd reel-project
npm install @remotion/transitions @remotion/google-fonts
```

Optionally install Remotion's official agent skills inside the project for deeper API reference:
```bash
npx skills add remotion-dev/skills
```

## Root Composition (`src/Root.tsx`)

```tsx
import { Composition } from "remotion";
import { ReelMain } from "./ReelMain";

export const RemotionRoot = () => {
  return (
    <Composition
      id="ReelMain"
      component={ReelMain}
      durationInFrames={30 * 15} // 15 seconds at 30fps
      fps={30}
      width={1080}
      height={1920}
    />
  );
};
```

## Safe-Zone Container Pattern

```tsx
export const SafeFrame: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <div
    style={{
      position: "absolute",
      inset: 0,
      paddingTop: 220,
      paddingBottom: 340,
      paddingLeft: 80,
      paddingRight: 140,
      display: "flex",
      flexDirection: "column",
      justifyContent: "center",
    }}
  >
    {children}
  </div>
);
```

## Spring Entrance & Kinetic Typography

```tsx
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export const KineticHeadline: React.FC<{ words: string[] }> = ({ words }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  return (
    <div style={{ display: "flex", flexWrap: "wrap", gap: 18 }}>
      {words.map((word, i) => {
        const progress = spring({
          frame: frame - i * 4,
          fps,
          config: { damping: 14, stiffness: 180, mass: 0.8 },
        });
        const y = interpolate(progress, [0, 1], [60, 0]);
        const opacity = interpolate(progress, [0, 0.4], [0, 1], {
          extrapolateRight: "clamp",
        });

        return (
          <span
            key={i}
            style={{
              fontSize: 92,
              fontWeight: 800,
              lineHeight: 1.05,
              transform: `translateY(${y}px)`,
              opacity,
            }}
          >
            {word}
          </span>
        );
      })}
    </div>
  );
};
```

## Scene Transitions (`@remotion/transitions`)

```tsx
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { slide } from "@remotion/transitions/slide";

<TransitionSeries>
  <TransitionSeries.Sequence durationInFrames={90}>
    <HookScene />
  </TransitionSeries.Sequence>
  <TransitionSeries.Transition
    presentation={slide({ direction: "from-bottom" })}
    timing={linearTiming({ durationInFrames: 12 })}
  />
  <TransitionSeries.Sequence durationInFrames={150}>
    <BodyScene />
  </TransitionSeries.Sequence>
</TransitionSeries>
```

## Still Frame Inspection (Visual Verification)

```bash
npx remotion still src/index.ts ReelMain out/check-hook.png --frame=20
npx remotion still src/index.ts ReelMain out/check-mid.png --frame=150
```

## FFmpeg Recipes

### Ken Burns Slow Zoom on a Still Image (9:16, 5s, 30fps)
```bash
ffmpeg -loop 1 -i input.jpg -vf "scale=2160:-2,zoompan=z='min(zoom+0.0012,1.15)':d=150:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30" -t 5 -c:v libx264 -pix_fmt yuv420p -movflags +faststart out_kenburns.mp4
```

### Center-Crop 16:9 Footage to 9:16 Reels
```bash
ffmpeg -i input.mp4 -vf "scale=-2:1920,crop=1080:1920" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out_vertical.mp4
```

### Mix Background Music with Voiceover (Auto-Ducked Volume)
```bash
ffmpeg -i reel_silent.mp4 -i music.mp3 -filter_complex "[1:a]volume=0.18,afade=t=in:st=0:d=0.5,afade=t=out:st=13.5:d=1.5[bg]" -map 0:v -map "[bg]" -c:v copy -c:a aac -shortest -movflags +faststart out_with_music.mp4
```
