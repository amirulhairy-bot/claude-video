# MALAM MISTERI — BRAND BIBLE v1.0
**Tagline:** *"Setiap Malam Ada Ceritanya."*
**Positioning:** Malaysia's cinematic horror and true-crime documentary channel. Two series: **KISAH SERAM** (legends, haunted places) and **KISAH JENAYAH** (real, concluded Malaysian murder/crime cases). The locked video style and the true-crime rules are in `MM_VIDEO_STYLE_TEMPLATE.md`. We tell the legend, show the real history and say clearly where fact ends and story begins. That honesty is the brand's edge.

---

## 1. Brand pillars
| Pillar | Meaning in practice |
|---|---|
| **Sinematik** | Photoreal visuals, slow camera, film-grade sound. No cartoon jump-scares. |
| **Jujur** | Every episode labels FAKTA / DAKWAAN / LEGENDA / DRAMATISASI. Sources go in the description. |
| **Tempatan** | Real Malaysian places, Malaysian Malay speech, local textures: Proton dashboards, R&R stalls, kampung lamps, rain on zinc roofs. |
| **Menghormati** | Real tragedies are told with dignity. Real victims are never fictionalised and never used as "ghosts". |

## 2. Voice of the narrator (Pencerita Malam Misteri)
- Male, mature, deep, slightly raspy, measured. Talks *to* one listener ("kau") during the story and uses a formal-documentary "anda" in the fact segments.
- Signature open: "Selamat datang ke Malam Misteri. Setiap malam... ada ceritanya."
- Signature close: "Ini Malam Misteri. Setiap malam... ada ceritanya." (whispered last 3 words)
- **ElevenLabs voice (APPROVED by the owner after E002, locked for every episode from now on):** *Zain – Powerful Game Character* (`mPe1DSKUjbs1HQLfCR9S`), model `eleven_v4`, every section prefixed with `[low, gravelly]`. Deep "garau" voice, median pitch ≈111 Hz.
- Previous voice (E001 only): *Shahrul – Resonant Documentary Narrator* (`3wAdeKitQJn7okqCfJjb`). Use only if the owner asks.
- Baseline settings: Stability 40% · Similarity 75% · Style 40% · Speed 0.90. Adjust per section only within ±10%.

## 3. Visual identity
**Palette**
| Role | Name | HEX |
|---|---|---|
| Primary background | Malam Hitam | `#07090D` |
| Primary | Biru Tengah Malam (navy) | `#0E1A2B` |
| Secondary | Arang (charcoal) | `#22262B` |
| Accent (sparingly, <5% of frame) | Merah Darah Kering | `#7A0F14` |
| Text | Putih Kabus | `#E6E8EA` |
| Episode highlight (E001 only) | Kuning Pudar | `#C9A227` |

**Typography**
- Titles: *Cinzel* or *Trajan*-style serif in uppercase, wide tracking. Free alternative: Cinzel (Google Fonts, OFL).
- Subtitles/body: *Montserrat SemiBold* (OFL), white with a 60% black box or a 3px shadow.

**Logo concept:** "MALAM MISTERI" in Cinzel, white, with a thin crescent moon cutting through the second "M". A faint red horizontal scratch sits under the wordmark. Corner bug: "MM" monogram at 40% opacity, bottom right.

**Cinematography rules:** 2.39:1 letterbox bars optional for story segments (1080p frame kept). Teal-navy shadows, sodium-orange practical lights, fog in every exterior. Film grain 8–12%. Never fully saturated.

## 4. Episode format (fixed)
1. Cold-open hook (≤30s), with no logo before the hook lands
2. 3-second sting: logo + tagline (sound: low boom + reversed whisper)
3. Background (facts, sourced)
4. On-screen **"DRAMATISASI"** label before the fictional segment
5. Story: suspense → climax → twist
6. Signature close + end screen (20s) with a safety or respect line where relevant

## 5. Content labels (on screen, top-left, 3s)
`FAKTA` (white) · `DAKWAAN` (grey) · `LEGENDA` (yellow-grey) · `DRAMATISASI` (dark red) · `LAKONAN SEMULA` (dark red, true-crime re-enactments only)

## 6. Naming convention
`MM_E###_<ASSET>_<NNN>.<ext>` e.g. `MM_E001_SCENE_001.mp4`, `MM_E001_VOICEOVER.wav`, `MM_E001_SUBTITLES.srt`, `MM_E001_THUMBNAIL.png`, `MM_E001_FINAL.mp4`, `MM_E001_SHORT_01.mp4`

## 7. Brand assets still to produce
- [ ] Logo (PNG transparent, 3000px) needs an image tool or a designer
- [ ] Channel banner 2560×1440 (safe area 1546×423)
- [ ] Profile icon 800×800
- [ ] 3s intro sting (video + SFX)
- [ ] End-screen template 20s
- [ ] Lower-third + content-label templates

Prompts for these are in `MM_BRAND_ASSET_PROMPTS.md`.
