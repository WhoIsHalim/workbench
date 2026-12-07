---
name: video-editing
description: >-
  Expert guidance for editing short-form and long-form video: story structure and pacing, cut rhythm,
  captions and typography, audio levels and mixing, colour and export settings, platform-specific
  deliverables, and an assembly and review workflow. Use when cutting a video, planning an edit,
  fixing a video that feels slow or amateur, or preparing deliverables for several platforms.
  Do NOT use for writing the script or caption copy (content-creation), posting cadence and community replies (social-media), or animated web interfaces (web-design).
license: MIT
version: 0.1.0
last_verified: 2026-12-05
depends_on: [content-creation]
---

# Video editing

Editing is rhythm and clarity. Everything else, codec, LUT, transition, is in service of a viewer who decides in the first two seconds whether to stay.

## Workflow

1. **Write the beat sheet before the timeline.** Each beat is one idea and one visual change. If a line needs two shots, it is two beats (`references/short-form-edit.md`).
2. **Cut the spine first.** Voice, then the picture that supports it. Do not decorate a structure that does not work yet.
3. **Fix audio before colour.** Viewers forgive a flat image; they leave over bad sound.
4. **Add captions and on-screen text last**, after the timing is locked, or you will retype them twice.
5. **Export per platform** from one master, not from a re-edited timeline per platform.
6. **Watch it once on a phone, with the sound off, at arm's length.** That is how most of the audience meets it.

## Wrong defaults, and when they are right

| Default | Why it is wrong | When it is right |
|---|---|---|
| Add music to fix the energy | Covers a pacing problem the cut should solve | The beat is silent by design and the silence is the point |
| Export one file for every placement | Letterboxes the vertical and scales the captions wrong | A single placement, with loudness chosen for it |
| Thin light captions over footage | Unreadable at phone size on a bright frame | Never for burned-in captions |
| Stretch a short script to hit a length | Pauses and slow motion read as padding | The platform's minimum is a hard requirement, and you add content, not silence |
| Pick the thumbnail after the edit | The first frame has to match the promise | The platform supports a separate cover, checked at thumbnail size |
| Mix on headphones and ship | Phone speakers roll off the low end, so the mix reads muddy | Headphones are a reference, not the target |

## Rules that survive every style

- **The first frame is the thumbnail and the hook at once.** No logos, no "in this video", no slow fade in. Writing the hook is `content-creation`'s job; cutting to it is this skill's.
- **Cut on motion or on a word.** Dead air between beats reads as a mistake.
- **One idea per beat, one visual change per idea.** Pacing comes from the script, not from the transition.
- **Captions are mandatory.** Sized for a phone, high contrast, one or two lines, and positioned clear of the platform's own UI.
- **Music sits under the voice** at a level where words are never in doubt; duck it under speech rather than turning the whole track down.
- **Keep a master.** Uncompressed or high-bitrate, with the edit decisions saved, so a new aspect ratio is a re-export and not a re-edit.
- **Never let a platform's compression decide your framing.** Keep text and faces inside the safe area for every aspect ratio you deliver.

## Deliverables matrix

| Platform | Aspect | Notes |
|---|---|---|
| Short-form vertical (Reels, Shorts, TikTok) | 9:16, 1080x1920 | Keep text inside the middle safe band; the UI covers the bottom and the right edge |
| Feed square | 1:1, 1080x1080 | Legacy but still used for carousels and some feeds |
| Landscape | 16:9, 1920x1080 | YouTube long-form, embeds, presentations |
| Story still | 9:16 PNG | Export the first beat as a still rather than screenshotting a frame |

Check each platform's current upload guidance before delivery: maximum length, file size, and codec support change, and a rejected export costs a re-render.

## Anti-patterns

- Transitions doing the work a cut should do: wipes, spins and zooms on every join.
- Music louder than the voice, or a track that changes mood mid-sentence.
- Captions in a thin light font over a bright background.
- A 40-second script stretched to 60 with pauses and slow motion.
- Re-exporting a compressed file instead of going back to the master.
- One export for every platform, letterboxed to fit.

## Done means

- Every beat lands within about 12 seconds of screen time, or has a visual change inside it.
- Audio peaks under the ceiling with no clipping, and the voice is intelligible on a phone speaker.
- Captions are accurate, in the right dialect or language, and readable at phone size.
- Safe areas checked on the actual platform preview, not in the editor.
- Master project saved with media consolidated, and every export named with platform, aspect and date.

## References

- `references/short-form-edit.md`: beat sheet, cut rhythm, hook timing, caption typography, per-platform deliverables, the review pass for short video.
- `references/long-form-and-delivery.md`: long-form structure and chapter seams, reading a retention graph, interview and multicam cutting, loudness targets with numbers, colour, the export ladder, and the three-way review before delivery.

## Scripts

- `scripts/audio_normalize.sh`: two-pass loudness normalisation with a true peak target, and the measured result printed back.
  `./scripts/audio_normalize.sh input.mp4 output.mp4`
