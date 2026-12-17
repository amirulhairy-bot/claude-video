# MM_E001 SOUND DESIGN PLAN
Status: **3 signature SFX GENERATED** (ElevenLabs Sound Effects v3, 4 takes each, all takes in `TAKES/`). The other 16 are still prompts: use a licensed library or generate later.

## ✅ Generated signature SFX (finals: 48 kHz / 24-bit WAV)
| Final file | Built from | Notes | Timeline placement (master TC) |
|---|---|---|---|
| `MM_E001_SFX_004_VW_ENGINE.wav` (10.0 s, peak −3 dBFS) | Take T1 (strongest low end + putter rhythm of the 4) | 0.5 s fade-in, 1.5 s fade-out | Hook under "Kecil. Bulat. Berwarna kuning" from 0:14.0 at −16 dB; Twist "Enjin lama. Tersekat-sekat" from 5:13.8 (first 6 s) at −14 dB; also scenes 005, 021, 038 |
| `MM_E001_SFX_006_STING.wav` (4.94 s, peak −1 dBFS) | **Edited**: reversed decay tail of T4 as a swell + hit of T2 | All 4 raw takes hit at 0 s with no lead-in, so the "reversed whisper into hit" was built locally. The hit lands at 1.94 s. | Start at 0:38.0 so the hit lands at ≈0:39.9 in the VO gap after the Hook; reuse on the end card |
| `MM_E001_SFX_014_KNOCK_RADIO.wav` (3.6 s, peak −3 dBFS) | **Edited**: 3 single knocks sliced from T3 over a looped static bed from T3 | No raw take had 3 slow knocks (T1 = 3 fast; T2–T4 = 4–5 double-taps). Knocks are at 0.45 / 1.35 / 2.25 s. | Start at 4:00.23 so the knocks sit under the whispered "Tok... tok... tok..." (Climax) at −8 dB |

Rebuild script: `../../BRAND_ASSETS/TOOLS/mm_e001_sfx_build.py`. Context check: `MM_E001_VO_SFX_PREVIEW.mp3` (VO master + these 3 SFX at the placements above, −15.7 LUFS). **This is a placement preview, not the final mix.**

## Original plan
These are prompts for ElevenLabs Sound Effects (or a licensed library). Each is 1–3 s unless noted, which keeps credits low.

## Mix hierarchy (target loudness)
| Layer | Level | Notes |
|---|---|---|
| Voice-over | −16 LUFS integrated (YouTube norm ~−14) | always on top; light compression 3:1, de-ess, high-pass 80 Hz |
| Music bed | −30 to −26 dB under VO | sidechain-duck −6 dB when VO plays |
| SFX | −22 to −12 dB | impact hits may peak −6 dBFS |
| Silence | — | deliberate full silences at 3:14, 4:18, 5:10 (0.8–1.5 s) |

## SFX list → file names
| File | Prompt | Used in scenes |
|---|---|---|
| MM_E001_SFX_001_WIPERS.wav | slow car windscreen wipers on light rain, interior perspective, 6 s | 001 |
| MM_E001_SFX_002_MOUNTAIN_WIND.wav | cold mountain wind through rainforest at night, distant, loopable 20 s | 002–003, 026 |
| MM_E001_SFX_003_RADIO_STATIC.wav | old car FM radio losing signal, crackling static with faint warped music, 8 s | 004, 020 |
| MM_E001_SFX_004_VW_ENGINE.wav | vintage air-cooled Volkswagen Beetle engine idling and putting along slowly, distant, 10 s | 005, 021, 036, 038 |
| MM_E001_SFX_005_HEARTBEAT.wav | deep slow cinematic heartbeat, sub-bass, 8 s | 006, 023, 032 |
| MM_E001_SFX_006_STING.wav | dark cinematic logo sting, low boom with reversed whisper tail, 3 s | 007, 039 |
| MM_E001_SFX_007_CRICKETS.wav | tropical jungle insects and crickets at night, Malaysia, loopable 20 s | 011, 013 |
| MM_E001_SFX_008_WHISPERS.wav | layered unintelligible ghostly whispers, airy, 5 s | 014 |
| MM_E001_SFX_009_PHONE_VIBRATE.wav | mobile phone vibrating on car dashboard mount, 3 s | 018 |
| MM_E001_SFX_010_ENGINE_REV.wav | modern sedan engine accelerating on highway, interior, 4 s | 019 |
| MM_E001_SFX_011_HIGHBEAM.wav | car stalk click twice, 1 s | 022 |
| MM_E001_SFX_012_PASS_WHOOSH.wav | car overtaking at speed, wet road whoosh, 2 s | 024 |
| MM_E001_SFX_013_SUB_HIT.wav | horror sub-bass impact hit with short reverb, 2 s | 025, 030 |
| MM_E001_SFX_014_KNOCK_RADIO.wav | three slow knocks heard through a car radio speaker, muffled, eerie, 4 s | 029 |
| MM_E001_SFX_015_HORN.wav | long car horn blast, 2 s | 030 |
| MM_E001_SFX_016_TYRE_SKID.wav | tyres screeching and skidding on wet asphalt, car stops, 3 s | 031 |
| MM_E001_SFX_017_RAIN_ROOF.wav | light rain on car roof, fluorescent hum, loopable 15 s | 034 |
| MM_E001_SFX_018_WHISPER_LINE.wav | Use the **VO line "Jangan laju, nak."** with reverb and low-pass instead of a new generation | 036 |
| MM_E001_SFX_019_THUNDER.wav | distant rolling thunder over mountains, 6 s | 002, 033 |

## Music
| File | Prompt (ElevenLabs Music or a licensed library) | Length |
|---|---|---|
| MM_E001_MUSIC_01_DREAD_BED.mp3 | dark ambient horror drone, low cello, soft Malay gamelan-like metallic resonance, no percussion, slow, minor key, 70 BPM | 3:00 loopable |
| MM_E001_MUSIC_02_CLIMAX.mp3 | rising horror tension, pulsing low strings, building to a stop, cinematic | 1:15 |
| MM_E001_MUSIC_03_OUTRO.mp3 | melancholic soft piano and pad, haunting, sparse | 0:40 |

## Credit note
Actual cost of the 3 signature SFX × 4 takes: **≈116 credits** (sound effects are discounted 50% via MCP), so generating the remaining 16 SFX this way is affordable (≈5 credits/sec of audio).

## Original credit estimate (free tier = 10,000/month)
SFX are billed per generation length. Roughly 19 SFX × ~100–200 credits = **2,000–4,000 credits**, which competes with narration (about 4,300). On the free plan, use free/licensed SFX libraries (e.g. Pixabay SFX, YouTube Audio Library) for the generic sounds (rain, wind, crickets, horn, skid) and generate only the signature sounds with ElevenLabs: **004 VW engine, 006 sting, 014 radio knocks**.
