# Long-form, audio and delivery

Short-form is a hook and a payoff. Long-form is a promise to keep for ten minutes, and it fails in different places: retention drops where the structure sags, audio fatigue ends a session, and a bad export undoes the whole edit. This reference covers the parts the short-form notes do not.

## Long-form structure

- **Open with the promise and the proof.** The first 30 seconds name what the viewer gets and show a glimpse of the payoff. The wrong default is an intro: logo, name, "welcome back", a slow title sequence. Those are the seconds where the most people leave.
- **A chapter every 2 to 4 minutes.** Not necessarily visible chapters, but a change of subject, location, or visual mode. Retention sags where the topic continues and the picture does not.
- **Tease the next chapter at the end of the current one** ("the part that surprised me was the third one"). That is what carries a viewer over the seam where they would otherwise leave.
- **Cut the middle third first.** First assemblies are always long. Remove whole beats, not adjectives; the length problem is a structure problem.
- **One idea per chapter, stated in the first sentence of the chapter.** If you cannot write that sentence, the chapter is two chapters or none.

## Retention editing

Read the retention graph before you re-cut anything:

| Shape | Meaning | Fix |
|---|---|---|
| Cliff in the first 30 seconds | The promise was unclear or the intro was long | Cut the intro, restate the promise in the first line |
| Steady slope down | Normal; people leave as the value lands | Nothing, unless the drop is faster than usual |
| Sharp dip at one point | A specific beat lost people: a tangent, a slow section, an ad | Look at the frame, cut or shorten that beat |
| Spike then drop | Something worked; people came for it and left after | Move that beat earlier, or make it the spine |
| Flat then cliff | Boredom followed by a hard cut | Add a visual change before the cliff, shorten the segment |

The wrong default is to judge the edit by how it feels while you watch it for the fifth time. You are the worst viewer you will ever have: you know what happens. Watch it once, cold, on a phone, and mark the moment your attention went.

## Interview and multicam

- Cut for the answer, not for the question. Remove the interviewer's audio and keep the reaction shot if it helps.
- Never cut on a pause inside a sentence. Cut on the breath before a new thought, then hide the join with a cutaway or a small reframe.
- Vary the shot every 5 to 8 seconds in a talking-head section, even if the variation is a 5% punch-in. A static frame reads as a podcast with a face.
- Keep the audio continuous across a picture cut. A visible jump with continuous sound is invisible; a sound jump is not.

## Audio, with numbers

| Target | Value | Why |
|---|---|---|
| Integrated loudness, video platforms | around -14 LUFS | YouTube and similar services normalise toward this; louder gets turned down, quieter gets ignored |
| Integrated loudness, broadcast (EBU R128) | -23 LUFS | The standard for television delivery |
| Integrated loudness, podcast | around -16 LUFS stereo, -19 mono | Apple Podcasts' published guidance; check the current page before delivery |
| True peak ceiling | -1 dBTP | Leaves headroom for lossy encoding |
| Dialogue over music | music 15 to 20 dB under the voice | Duck it under speech rather than turning the whole track down |
| Noise floor | below -50 dB | Audible hiss under silence is what makes a video feel amateur |

- Normalise in two passes: measure the integrated loudness, then apply the gain with a true-peak limiter. `scripts/audio_normalize.sh` does both and prints the measurement back.
- Check the mix on a phone speaker. If the voice competes with the music there, it competes for most of the audience.
- Room tone under every cut keeps a dialogue edit from sounding stitched. Two seconds of silence recorded in the same room fixes more edits than any plugin.
- Fix the two worst noises (hum, a chair creak, a click) and leave the rest. Noise reduction applied broadly makes voices sound underwater.

## Colour

- Grade in a known space: Rec.709 for SDR delivery, and keep the log original as the master.
- Set exposure and white balance per shot, then match shots to each other. The wrong default is a LUT on the whole timeline: it looks graded and it flattens every shot to the same mistake.
- Protect skin tones and check the waveform for clipped highlights. A blown window cannot be recovered later.
- Check the final grade on a phone and on a laptop, not only on the calibrated monitor. Most viewers get neither of your references.

## Export and delivery

| Deliverable | Codec | Settings |
|---|---|---|
| Master | ProRes 422 HQ or DNxHR HQX | Full resolution, audio at 48 kHz 24-bit |
| YouTube and web long-form | H.264 High profile, 8-bit | 1080p at 12 to 16 Mbps, 4K at 40 to 60 Mbps, AAC 320 kbps |
| Vertical social | H.264 | 1080x1920, 8 to 12 Mbps, same audio rules |
| Archive | The master plus the project | Media consolidated, project file with the version that made it |

- Export from the master timeline, never re-export a compressed file. Generational loss is visible by the third round trip.
- Match the frame rate to the source. A 24 fps timeline exported at 30 fps produces judder that no player hides.
- Name files with the version, the aspect, and the date: `launch-cut-v3-9x16-2026-12-07.mp4`. The wrong default is `final_final.mp4`, which is how the wrong version gets published.
- Check the export, not the timeline: the first 10 seconds, the captions, and the last frame. Encoders fail at the edges.

## Captions and text

- Captions from a transcript, corrected by a human. Auto-captions get names, numbers, and dialects wrong, and those are exactly the parts viewers quote.
- Burned-in captions for social, a caption track for long-form and for accessibility. Both, not one.
- One or two lines, sized for a phone, inside the safe area, and off the platform's own interface.
- Correct the transcript before it becomes the description or the article. A wrong number in a caption is a correction you will have to publish.

## Review pass

Before delivery, watch it three ways:

1. **On a phone, sound off, at arm's length.** Does the text carry the story? Does anything look unreadable?
2. **On headphones at 1.5x.** Speed exposes padding: anything you want to skip is a cut.
3. **On a phone speaker.** This is where the mix either works or does not.

Then check the last frame, the first frame, and the captions against the export file itself. The wrong default is to sign off on the timeline and trust the render.
