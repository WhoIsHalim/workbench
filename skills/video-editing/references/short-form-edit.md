# Short-form edit: the mechanics

Short form means a viewer with a thumb on the screen and no patience. Structure carries it; polish is second. Every number below is a starting point to tune against your own retention curve, not a rule handed down.

## Contents

1. Structure that holds attention
2. Cut rhythm and the diagnostics that find the slow part
3. Captions and on-screen text
4. Audio
5. Picture, colour and the first frame
6. Delivery per placement
7. The wrong defaults, in one table
8. Review checklist

## 1. Structure that holds attention

| Beat | Length | Job |
|---|---|---|
| Hook | 0-2 s | State the promise or the surprise. No greeting, no logo, no fade |
| Setup | 2-6 s | Just enough context for the promise to land |
| Payoff | middle | Deliver what the hook promised, in steps |
| Turn | optional | The part worth sharing: a twist, a number, a mistake |
| Close | 2-4 s | One line. A question, an instruction, or a reason to rewatch |

Cut the script to fit the beats, never the beats to fit the script. If a beat has no visual change available, it is a voiceover beat and it belongs in a longer format.

The wrong default: opening with a logo animation or "in this video". It costs the first second, which is the only second you cannot buy back. The condition that makes an intro right: a series where the intro is the brand promise the audience came for, and even then it goes after the hook, not before.

## 2. Cut rhythm and the diagnostics that find the slow part

- Average shot length in short form sits around 1.5-3 seconds. Hold longer only when the content earns it, and know which beat you are holding.
- Change something at every cut: angle, scale, text, or motion. A cut with no change reads as a glitch.
- Trim the head and tail of every clip. Half a second of stillness at the start of a shot is where attention dies.
- Cut on the consonant, not on silence, when editing speech. Cutting on silence leaves a hole the ear notices before the eye does.

Three diagnostics that turn "it feels slow" into a fix:

| Symptom | What it usually is | The fix |
|---|---|---|
| Retention drops in one specific place | A beat with no visual change, or a setup that runs past 6 seconds | Add a change inside the beat, or cut the beat in two |
| Retention drops steadily from the start | The hook promised something the first 10 seconds did not deliver | Rewrite the opening, not the middle |
| Comments say "too long" but retention is fine | The close is repeating the payoff | Cut the last line |

The wrong default: adding B-roll to a beat that is slow because the writing is slow. B-roll decorates a working beat; it cannot rescue a beat with two ideas in it. The condition that makes B-roll right: the beat is a single idea that needs a second angle to stay interesting.

## 3. Captions and on-screen text

- Two lines maximum, 6-8 words per line, sized to read at arm's length on a phone.
- High contrast: white with a dark plate or a strong outline. Never thin grey over a mid-tone.
- Highlight the key word with colour or weight, not by bolding everything.
- Place in the upper-middle third: the bottom of a vertical frame is covered by captions, handles and buttons, and the right edge by the action rail.
- Check the automatic transcript for names, numbers and dialect before export. Auto-captions mangle proper nouns and dialect consistently, and a wrong name in a caption is the mistake people screenshot.
- One idea per caption card. A card that holds a full sentence is a card nobody finishes.

The wrong default: burning one caption style into every aspect ratio. A 15 pt caption with a 180 px bottom margin is right for 1080x1920 and wrong for 1920x1080. Set font size and margin per frame.

## 4. Audio

- Voice: about -14 LUFS integrated for phone and streaming playback, true peak below -1 dBTP. Embeds and some desktop players want quieter, around -16 LUFS.
- Music: 15-20 dB below the voice, ducked under speech with a sidechain or manual keyframes. Duck the track, do not turn the whole mix down.
- Room tone under cuts prevents the hole that makes edits sound abrupt.
- One audio repair pass (noise, plosives, sibilance) is worth more than a second colour pass, because viewers forgive a flat image and leave over bad sound.
- Two-pass loudness normalisation beats a one-pass limiter when the master is uneven. Measure, then normalise to the measured values.

The wrong default: mixing on headphones and shipping. A phone speaker rolls off low frequencies, so a mix that sounds full in headphones reads as muddy and quiet on a phone. Check every deliverable on a phone speaker at arm's length.

## 5. Picture, colour and the first frame

- Grade for consistency, not for a look. A flat but consistent image reads as professional; a stylised grade applied unevenly reads as amateur.
- Skin tones are the reference. If faces are wrong, nothing else can fix it.
- The first frame is the thumbnail and the hook at once: it must work as a still, with the subject identifiable at thumbnail size.
- Keep faces and text inside the safe area for every aspect ratio you deliver. A face cropped by the platform's UI is the most common delivery mistake.

The wrong default: choosing the thumbnail after the edit, from whatever frame is free. The thumbnail is a design decision made before the cut, because the first frame and the promise have to match. The condition that makes a later pick fine: the platform lets you choose a cover frame that differs from the first frame, and you still check it at thumbnail size.

## 6. Delivery per placement

| Placement | Aspect | Notes |
|---|---|---|
| Vertical feed | 9:16, 1080x1920 | Crop, do not letterbox. Text inside the middle safe band |
| Square grid | 1:1, 1080x1080 | Reframe per shot if the subject sits off-centre |
| Widescreen embed | 16:9, 1920x1080 | Quieter loudness target, and the caption style is smaller |
| Story still | 9:16 PNG | Export a frame, do not screenshot the player |

Always: `yuv420p` (some players refuse anything else), `+faststart` (playback starts before the full download), and one master kept uncompressed with the edit decisions saved so a new aspect is a re-export, not a re-edit.

The wrong default: one export resized for every platform. It letterboxes the vertical, scales the captions wrong, and keeps a loudness target that is too hot for an embed. The condition that makes one export right: a single placement, and even then the loudness target is chosen for it.

## 7. The wrong defaults, in one table

| Default | Why it is wrong | When it is right |
|---|---|---|
| Logo or "in this video" first | Spends the one second you cannot buy back | A series whose intro is the promise |
| B-roll for a slow beat | Decorates a writing problem | The beat is one idea that needs a second angle |
| One caption style for all aspects | Wrong size and margin per frame | Single placement only |
| One export resized everywhere | Letterboxing, wrong captions, wrong loudness | Single placement only |
| Mix on headphones, ship | Phone speakers roll off the low end | Never for phone-first content |
| Pick the thumbnail last | The first frame must match the promise | Platform supports a separate cover, checked at thumbnail size |
| Stretch a 40 s script to 60 s | Pauses and slow motion read as padding | Never |

## 8. Review checklist

- Watched once on a phone, sound off, at arm's length.
- Watched once with sound only, no picture, to hear the audio mix.
- Every beat has a visual change inside it, or is under about 12 seconds.
- Captions accurate for names, numbers and dialect; two lines maximum.
- Audio peaks below the ceiling, voice intelligible on a phone speaker.
- Safe areas checked in the platform's own preview, not the editor.
- Each deliverable named with placement, aspect and date; the master saved with media consolidated.
