# MM_E001 EDITING PACKAGE: CapCut / DaVinci Resolve
**Status:** Timeline plan ready. The final MP4 **does not exist yet**; it needs VO, clips and SFX first.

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

## Section markers (re-time to the final VO)
| Marker | Est. TC | Notes |
|---|---|---|
| HOOK | 00:00:00 | measured 39.2 s, no logo until 0:35 |
| STING | 00:00:35 | 3–5 s logo |
| BACKGROUND | 00:00:42 | ~95 s; FAKTA labels; memorial shot 012 fully desaturated |
| DRAMATISASI CARD | 00:02:02 | hard cut to black |
| SUSPENSE | 00:02:14 | ~58 s |
| CLIMAX | 00:03:14 | ~74 s; silence at 3:14 and 4:18 |
| TWIST | 00:04:47 | ~40 s |
| ENDING | 00:05:20 | ~26 s |
| END SCREEN | 00:05:46 | 20 s end-screen elements (subscribe + 2 videos) |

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
