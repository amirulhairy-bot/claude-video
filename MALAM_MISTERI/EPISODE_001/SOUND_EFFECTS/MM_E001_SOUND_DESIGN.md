# MM_E001 SOUND DESIGN PLAN
Status: **ALL 19 SFX + 3 MUSIC CUES DONE.** 3 signature SFX (4 takes each, `TAKES/`), 15 generic SFX (1 take each, raw MP3s in `RAW/`), SFX 018 built from the VO, 3 music cues (4 takes each, `../MUSIC/TAKES/`). All finals are 48 kHz / 24-bit WAV. **Checked by analysis only. Nobody has listened to them yet.**

## ✅ Generated signature SFX (finals: 48 kHz / 24-bit WAV)
| Final file | Built from | Notes | Timeline placement (master TC) |
|---|---|---|---|
| `MM_E001_SFX_004_VW_ENGINE.wav` (10.0 s, peak −3 dBFS) | Take T1 (strongest low end + putter rhythm of the 4) | 0.5 s fade-in, 1.5 s fade-out | Hook under "Kecil. Bulat. Berwarna kuning" from 0:14.0 at −16 dB; Twist "Enjin lama. Tersekat-sekat" from 5:13.8 (first 6 s) at −14 dB; also scenes 005, 021, 038 |
| `MM_E001_SFX_006_STING.wav` (4.94 s, peak −1 dBFS) | **Edited**: reversed decay tail of T4 as a swell + hit of T2 | All 4 raw takes hit at 0 s with no lead-in, so the "reversed whisper into hit" was built locally. The hit lands at 1.94 s. | Start at 0:38.0 so the hit lands at ≈0:39.9 in the VO gap after the Hook; reuse on the end card |
| `MM_E001_SFX_014_KNOCK_RADIO.wav` (3.6 s, peak −3 dBFS) | **Edited**: 3 single knocks sliced from T3 over a looped static bed from T3 | No raw take had 3 slow knocks (T1 = 3 fast; T2–T4 = 4–5 double-taps). Knocks are at 0.45 / 1.35 / 2.25 s. | Start at 4:00.23 so the knocks sit under the whispered "Tok... tok... tok..." (Climax) at −8 dB |

Rebuild script: `../../BRAND_ASSETS/TOOLS/mm_e001_sfx_build.py`. Context check: `MM_E001_VO_SFX_PREVIEW.mp3` (VO master + these 3 SFX at the placements above, −15.7 LUFS). **This is a placement preview, not the final mix.**

## ✅ Generic SFX finals (ElevenLabs Sound Effects v3, 1 take each)
Processing: one-shots have trailing silence below −60 dB trimmed and a 5 ms fade-in; the loops (002, 007, 017) are left untouched so the loop seam survives; everything is peak-normalised to −3 dBFS. Set the final level in the edit (see Mix hierarchy).
| File | Length | Notes from analysis |
|---|---|---|
| SFX_001_WIPERS | 5.8 s | regular transients ≈ wiper strokes |
| SFX_002_MOUNTAIN_WIND (loop) | 20.0 s | steady, no gaps |
| SFX_003_RADIO_STATIC | 7.6 s | quiet body (−34 LUFS) with crackle peaks; raise it in the edit |
| SFX_005_HEARTBEAT | 8.0 s | strong periodic beats (raw clipped slightly at +1 dBFS, now −3) |
| SFX_007_CRICKETS (loop) | 20.0 s | steady |
| SFX_008_WHISPERS | 4.4 s | swells in the middle |
| SFX_009_PHONE_VIBRATE | 2.9 s | buzz pulses |
| SFX_010_ENGINE_REV | 4.0 s | continuous rise |
| SFX_011_HIGHBEAM | 1.0 s | ⚠️ check by ear that there are two clicks |
| SFX_012_PASS_WHOOSH | 2.0 s | single peak at ≈0.5–1 s |
| SFX_013_SUB_HIT | 1.7 s | hit at 0 s, clean decay |
| SFX_015_HORN | 1.8 s | ⚠️ the blast is ≈1 s, shorter than the 2 s asked for |
| SFX_016_TYRE_SKID | 2.5 s | skid peaks at ≈0.6–1.2 s |
| SFX_017_RAIN_ROOF (loop) | 15.0 s | steady; very quiet raw (−46 dB RMS), so normalising raised its noise too |
| SFX_018_WHISPER_LINE | 5.6 s | **built locally, no credits**: VO 05 at 43.72–45.27 s ("Jangan laju, nak."), 350 Hz–3.2 kHz band-pass, multi-tap echo/reverb, peak −6 dBFS |
| SFX_019_THUNDER | 5.9 s | main roll at ≈1.5–3 s |

## ✅ Music finals (ElevenLabs Music v2.5, instrumental, 4 takes per cue)
Loudness-normalised to about −18 LUFS (true peak −1.5) with a 1.5 s fade-in. Level them under the VO in the edit.
| Final | Picked take | Why (objective analysis) | Alternatives |
|---|---|---|---|
| `../MUSIC/MM_E001_MUSIC_01_DREAD_BED.wav` (3:00) | **T1** | most even level across the 3 minutes, fewest transients (best under narration), no clipping. 4 s fade-out added because the take doesn't end. | T3 (steady but louder); T2 has a raw peak over 0 dBFS; T4 drops out in the last 45 s |
| `../MUSIC/MM_E001_MUSIC_02_CLIMAX.wav` (1:15) | **T3** | clearest build-and-stop arc (−26 → −14 → −27 dB by quarter) | T2 is strongly percussive (≈100 hits/min), which could suit a harder climax; T1 has a softer build |
| `../MUSIC/MM_E001_MUSIC_03_OUTRO.wav` (0:40) | **T1** | fullest and most even, natural decay at the end | T2–T4 start very quietly (−38 to −47 dB in the first 10 s) |

Placements used in `../FINAL_VIDEO/MM_E001_PREVIEW_MIX.mp3`:
- Dread bed from 0:21.7 to 3:21.7 at −14 dB.
- Climax from 3:21.7 (the Klimaks section) at −15 dB.
- Silence through the Twist, apart from the SFX.
- Outro from 5:25.0 at −12 dB.
- All music is sidechain-ducked under the VO.
- SFX in that mix: sting, both VW engine spots, radio knocks, wind under the Hook, thunder at 0:01.5.
- Result: −14.8 LUFS, peak −1.0 dBFS, 5:48.8.
- In VO gaps the music sits ≈−19 to −24 dB.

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
| MM_E001_MUSIC_01_DREAD_BED.wav ✅ | dark ambient horror drone, low cello, soft Malay gamelan-like metallic resonance, no percussion, slow, minor key, 70 BPM | 3:00 loopable |
| MM_E001_MUSIC_02_CLIMAX.wav ✅ | rising horror tension, pulsing low strings, building to a stop, cinematic | 1:15 |
| MM_E001_MUSIC_03_OUTRO.wav ✅ | melancholic soft piano and pad, haunting, sparse | 0:40 |

## Credit note
Actual cost of the 3 signature SFX × 4 takes: **≈116 credits** (sound effects are discounted 50% via MCP), so generating the remaining 16 SFX this way is affordable (≈5 credits/sec of audio).
Music + generic SFX run: **8,989 credits** (account went from 116 to 9,105 of 125,618). Music was ≈8,816 of that (3 cues × 4 takes); the 15 generic SFX were ≈173.

## Original credit estimate (free tier = 10,000/month)
SFX are billed per generation length. Roughly 19 SFX × ~100–200 credits = **2,000–4,000 credits**, which competes with narration (about 4,300). On the free plan, use free/licensed SFX libraries (e.g. Pixabay SFX, YouTube Audio Library) for the generic sounds (rain, wind, crickets, horn, skid) and generate only the signature sounds with ElevenLabs: **004 VW engine, 006 sting, 014 radio knocks**.
