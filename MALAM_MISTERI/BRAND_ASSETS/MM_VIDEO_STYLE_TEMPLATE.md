# MALAM MISTERI: LOCKED VIDEO STYLE (house style for every episode)
**Reference episode:** `EPISODE_001/FINAL_VIDEO/MM_E001_FINAL_DRAFT.mp4` (the owner approved this look on 2026-12-17).
When the owner asks for "a video", "an episode" or "buat video", produce **this exact style** unless they ask for something else.

## 1. Look
- **Format:** 16:9, 1920×1080, 24 fps, about 5–8 min (E001 = 6:05).
- **Picture:** photoreal cinematic stills (gpt-image-2.5-sunburst, 16:9, 1 take each). Every shot gets a slow Ken Burns move: push-in by default, slow pans on wide shots.
- **Hero clips:** **about 6 animated clips** per episode (Seedance 2.5 image-to-video, 5 s, 720p), started from the approved still of the same scene. Use them only on the key story beats. Slow them by up to 1.3× to fill their scene. Strip the clip's own AI audio.
- **Style prefix for every image prompt:** *photorealistic cinematic film still, Malaysian night, shot on ARRI Alexa, anamorphic 35mm lens, deep navy and charcoal shadows, sodium-orange practical light, fog, wet asphalt reflections, subtle dark-red accent, film grain, high dynamic range, moody horror documentary, 16:9.* Plus: *no text, no watermark, unreadable plates/signs, not cartoon, no snow.*
- **Continuity:** generate reference sheets first (main character + key vehicle/object/location, 4 views). Wire them in (`connect_from`) for every shot of that subject, with the line *"use the reference sheet only for the look … show ONE single scene, not a reference sheet"*.
- **Cards (made locally, no credits):** logo sting card (crescent moon + MALAM MISTERI + tagline), FAKTA source card(s), DRAMATISASI card, end card ("Pandu dengan selamat"-style safety or respect line; lower half left empty for the YouTube end screen). Keep card text above y≈780 so it never collides with subtitles.
- **On-screen labels:** red box, top-left: FAKTA / DAKWAAN / LEGENDA / DRAMATISASI, for about 3–6 s at each segment start.
- **Subtitles:** burned in. Inter (or Montserrat), white with outline, bottom, 1–2 lines. Timed from ElevenLabs word timestamps.

## 2. Sound
- **Narrator:** Zain – Powerful Game Character (`mPe1DSKUjbs1HQLfCR9S`), `eleven_v4`. **Locked (owner approved after E002, both series).** Start every section with `[low, gravelly]`, then the v4 tags ([whispering], [pause], [low], [serious]). One take per section. Follow the TTS pronunciation rules at the end of this file. (E001 used Shahrul `3wAdeKitQJn7okqCfJjb`.)
- **VO master:** sections joined with gaps: 4 s after the hook (for the sting), 2.5 s before the dramatisation, 1.5 s between the rest. 48 kHz/24-bit, about −16 LUFS.
- **Music** (ElevenLabs Music v2.5, instrumental, 4 takes; pick by analysis):
  - dread bed about 3:00 under the background and suspense sections;
  - climax cue about 1:15 under the climax;
  - silence under the twist;
  - outro about 0:40 under the ending and end card.
  - Music sits about −14 dB and is sidechain-ducked under the VO.
- **SFX** (Sound Effects v3, 1 take each, about 15–20 per episode): 3 signature SFX get 4 takes each (episode-specific, e.g. engine/sting/knocks). Logo sting at the hook-to-sting gap and again on the end card. Whisper lines are made from the VO (band-pass + echo) instead of generated.
- **Final mix:** −14 LUFS integrated, true peak −1 dBFS.

## 3. Structure (fixed)
1. Cold-open hook (about 30–40 s), story-first, no logo
2. Sting: "Selamat datang ke Malam Misteri. Setiap malam... ada ceritanya."
3. Background: **verified facts with sources** (FAKTA label + source card)
4. DRAMATISASI card ("Watak dan peristiwa dalam kisah ini adalah rekaan." for fiction, or the true-crime version in §5)
5. Story: suspense → climax → twist
6. Ending + signature close "Ini Malam Misteri. Setiap malam... ada ceritanya." + 20 s end card

## 4. Deliverables per episode (same as E001)
Research report · script · VO master + offsets · SRT + cue table · storyboard · stills · 6 hero clips · music + SFX finals · thumbnail (AI base + text composited) · **FINAL.mp4** · 3 Shorts (1080×1920, 45–90 s, blurred-background layout, 3-word gold-keyword captions, CTA "Kisah penuh... di Malam Misteri. Tonton sekarang.") · metadata · **upload sheet** · zip upload package.
Build scripts to copy and adapt: `TOOLS/mm_e001_roughcut.py`, `TOOLS/mm_e001_shorts.py`, `TOOLS/mm_e001_cards.py`, `TOOLS/mm_e001_sfx_build.py`, `TOOLS/mm_thumbnail_compose.py`.

## 5. Two content series
| Series | What | Label for the story part |
|---|---|---|
| **KISAH SERAM** | Malaysian legends, haunted places, urban myths (e.g. E001 VW Kuning Karak, Orang Minyak, Villa Nabila) | DRAMATISASI: fictional characters inside a real setting |
| **KISAH JENAYAH** | Real, notorious Malaysian murder / crime cases, told as a documentary | FAKTA for every claim. Reconstructed scenes are labelled **"LAKONAN SEMULA"** (re-enactment) and contain only what the sources say happened |

### True-crime rules (KISAH JENAYAH): mandatory
- **Facts only from sources:** court judgments, official police/court statements, and established news outlets (Berita Harian, Utusan, The Star, NST, Malaysiakini, Bernama, FMT). Cite them in the video and the description. Never invent dialogue, motives, evidence or witnesses. If sources disagree, say so.
- **Legal (Malaysia):**
  - Only cover cases that are **concluded** (final verdict) or clearly historical. No cases still before the court (sub judice / contempt risk).
  - Describe convicted people by what the court found. Describe acquitted or uncharged people as such. Never imply guilt beyond the verdict (defamation).
  - **Never identify child victims or child offenders (Child Act 2001), or victims of sexual offences (Penal Code s.228A).** Use no names, photos or identifying details.
- **Respect:**
  - Never use real victims' faces. Never generate AI likenesses of real victims, accused people or police officers. Show silhouettes, empty places, objects, maps, documents and weather instead.
  - Never make a real victim a "ghost" or a horror device.
  - Include a respectful line (e.g. Al-Fatihah / "Ingatan buat mangsa") and, where relevant, a help line at the end.
- **YouTube / advertiser-friendly:**
  - No gore, no blood close-ups, no depiction of the act itself.
  - Describe violence verbally and briefly. Visuals cut away.
  - Thumbnail: no blood, weapons on bodies, or real victim photos.
  - Mark "Altered or synthetic content" = YES.
- **Before scripting a crime episode,** produce the research report with a "legal and sensitivity check" section and get the owner's approval of the case choice.

## TTS pronunciation rules (from owner feedback)
Write acronyms and foreign terms in the TTS text **the way a Malaysian says them**; subtitles keep the normal spelling.
| On screen | TTS text | Note |
|---|---|---|
| KLIA / KLIA2 | `Kei-El-Ai-Ei` / `Kei-El-Ai-Ei dua` | Owner (E002): "K L I A" was read as "klea". Spell acronyms with letter names joined by hyphens. |
| VX | `V X` | accepted in E002 |
| prima facie | `prima fasi` | |
| Macau | `Makau` | Malay spelling |
| Kim Jong-nam | `Kim Jong Nam` | no hyphen in TTS |
Rule: any other acronym read letter by letter (PDRM, KLCC, MACC…) → hyphenated letter names, e.g. `Pi-Di-Ar-Em`. Ask the owner to listen to the first one in each episode.
