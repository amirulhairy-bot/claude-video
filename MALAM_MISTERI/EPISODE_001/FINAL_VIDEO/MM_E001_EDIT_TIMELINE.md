# MM_E001 EDITING PACKAGE: CapCut / DaVinci Resolve
**Status:** VO master and subtitles are locked, and the timeline is re-timed to them. The final MP4 **does not exist yet** because it still needs the scene clips (SFX and music finals now exist; see `MM_E001_PREVIEW_MIX.mp3` for the full audio). `MM_E001_VO_SUBTITLE_PREVIEW.mp4` is only a sync check (black screen + VO + subtitles).

## Project settings
1920×1080 · 24 fps · Rec.709 · audio 48 kHz/24-bit · export H.264 MP4, 16–20 Mbps VBR, AAC 320 kbps · `MM_E001_FINAL.mp4`

## Track layout
| Track | Content |
|---|---|
| V1 | Scene clips `VIDEO_CLIPS/MM_E001_SCENE_001…039.mp4` |
| V2 | Overlays: fog layer (screen blend 30%), film grain 10%, vignette |
| V3 | Labels (FAKTA / LEGENDA / DRAMATISASI), source captions |
| V4 | Subtitles `SUBTITLES/MM_E001_SUBTITLES.srt` (Montserrat SemiBold 54px, bottom 12% safe) |
| V5 | Corner bug "MM" 40% opacity, bottom-right (off during sting/end card) |
| A1 | VO master `VOICEOVER/MM_E001_VOICEOVER.wav` |
| A2 | Music bed (ducked) |
| A3–A4 | SFX (per `SOUND_EFFECTS/MM_E001_SOUND_DESIGN.md`) |
| A5 | Ambience loops (wind, crickets, rain) |

## Section markers (ACTUAL, from VOICEOVER/MM_E001_VOICEOVER.wav)
| Marker | Master TC | Length | Notes |
|---|---|---|---|
| HOOK | 00:00:00.00 | 39.2 s | no logo until VO ends |
| STING (gap) | 00:00:39.24 | 4.0 s | logo sting sits in the VO gap |
| BACKGROUND | 00:00:43.24 | 93.7 s | FAKTA labels; memorial shot 012 fully desaturated |
| DRAMATISASI CARD (gap) | 00:02:16.96 | 2.5 s | card appears under "Kisah... dramatisasi" (≈2:11) and holds through the gap |
| SUSPENSE | 00:02:19.46 | 60.8 s | |
| CLIMAX | 00:03:21.72 | 75.0 s | key silence after "Lalu... senyap" ≈ 4:16 |
| TWIST | 00:04:38.22 | 45.3 s | whisper "Jangan laju, nak" ≈ 5:22 |
| ENDING | 00:05:25.04 | 24.0 s | |
| VO END | 00:05:48.76 | | |
| END SCREEN | 00:05:49 | 20 s | total runtime ≈ 6:09 |

Exact per-line timings: `SUBTITLES/MM_E001_SUBTITLES.srt` (85 cues). Section start offsets: `VOICEOVER/MM_E001_VO_OFFSETS.json`.

## Transitions & grade
- Default: straight cuts or 12-frame cross-dissolve. Use dip-to-black only at section changes.
- Grade: lift shadows toward navy (#0E1A2B), keep highlights warm sodium orange, saturation −15%, subtle red only in tail-lights.
- Never cut on a VO word; cut on the pauses ("...").

## Assembly checklist
1. Import VO master; drop markers at each section start (from the final VO timestamps).
2. Lay V1 clips to markers; trim to pauses.
3. Add ambience, then SFX, then music; duck music −6 dB under VO.
4. Import SRT; check line breaks ≤ 42 chars/line.
5. Labels and disclaimer card at 2:02.
6. Loudness: −14 LUFS integrated, true peak −1 dBTP.
7. Export, watch in full on a phone, then upload as Unlisted to check.
