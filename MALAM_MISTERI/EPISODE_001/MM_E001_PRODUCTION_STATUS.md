# MM_E001 PRODUCTION STATUS (updated 2026-12-17)

## ElevenLabs account
Free tier · 10,000 credits/month · **≈5,383 used** (1,014 voice sample + 3,798 narration + 571 for 3 images) · **≈4,617 left**
- Speech: ~1 credit/char (eleven_v4)
- Image (gpt-image-2.5-sunburst): ~190 credits/image (estimate; 761 for 4)
- **Video generation: blocked on the free plan** ("video generation needs a paid plan")
- ⚠️ Licensing: the ElevenLabs free plan is generally **non-commercial and requires attribution**. Check the current ElevenLabs terms before monetising; a paid plan (Starter or higher) grants a commercial licence.

## ✅ Completed assets
| Asset | File |
|---|---|
| Brand bible | `../BRAND_ASSETS/MM_BRAND_BIBLE.md` |
| Brand asset prompts | `../BRAND_ASSETS/MM_BRAND_ASSET_PROMPTS.md` |
| Research report (10 sources) | `RESEARCH/MM_E001_RESEARCH.md` |
| Full script (606 words, 4,305 chars) | `SCRIPT/MM_E001_SCRIPT.md` |
| TTS-ready section texts (6) | `VOICEOVER/SECTIONS/MM_E001_VO_0X_*.txt` |
| **Voice sample: HOOK, take A (39.2 s)** | `VOICEOVER/MM_E001_VOICE_SAMPLE_TAKE_A.mp3` |
| **Voice sample: HOOK, take B (37.8 s, not used)** | `VOICEOVER/MM_E001_VOICE_SAMPLE_TAKE_B.mp3` |
| **Narration sections 01–06 (approved: Shahrul, Hook = take A)** | `VOICEOVER/SECTIONS/MM_E001_VO_0X_*.mp3` (39.2 / 93.7 / 60.8 / 75.0 / 45.3 / 24.0 s) |
| **VOICE-OVER MASTER: 5:48.8, 48 kHz/24-bit WAV, −16.4 LUFS** | `VOICEOVER/MM_E001_VOICEOVER.wav` (+ `_PREVIEW.mp3` 320k) |
| Section offsets in master | `VOICEOVER/MM_E001_VO_OFFSETS.json` |
| **Full subtitles, 85 cues** (sections 01, 03–06 from ElevenLabs word timestamps; 02 aligned to detected pauses) | `SUBTITLES/MM_E001_SUBTITLES.srt` (+ source `MM_E001_CUES.tsv`) |
| VO + subtitle sync-check video (black screen, 720p) | `FINAL_VIDEO/MM_E001_VO_SUBTITLE_PREVIEW.mp4` |
| **Reference sheet: CHR_FAIZAL (4 views, 1280×720)** | `IMAGES/MM_E001_REF_CHR_FAIZAL.png` |
| **Reference sheet: VEH_VW (4 views, 1280×720)** | `IMAGES/MM_E001_REF_VEH_VW.png` |
| **Thumbnail, final (1280×720, text "JANGAN POTONG DIA", Inter Display Black)** | `THUMBNAIL/MM_E001_THUMBNAIL.png` |
| Thumbnail base image (no text) | `THUMBNAIL/MM_E001_THUMBNAIL_BASE.png` |
| Thumbnail compositing script (reusable) | `../BRAND_ASSETS/TOOLS/mm_thumbnail_compose.py` |
| Storyboard, 39 scenes + continuity sheet | `STORYBOARD/MM_E001_STORYBOARD.md` |
| Sound design plan | `SOUND_EFFECTS/MM_E001_SOUND_DESIGN.md` |
| Editing timeline | `FINAL_VIDEO/MM_E001_EDIT_TIMELINE.md` |
| YouTube metadata + thumbnail concept and prompt | `YOUTUBE_METADATA/MM_E001_METADATA.md` |
| 3 Shorts plans | `SHORTS/MM_E001_SHORTS_PLAN.md` |

Voice: *Shahrul – Resonant Documentary Narrator* (`3wAdeKitQJn7okqCfJjb`), model `eleven_v4`, default voice settings (the MCP tool does not expose stability/similarity/style/speed sliders; adjust those in the ElevenLabs web app if needed).
Actual: **5:38 of speech, 5:48.8 master** (with 4 s sting gap + 2.5 s DRAMATISASI gap + 1.5 s section gaps), ≈ **6:09 with the 20 s end screen**. The timeline, chapters and storyboard are re-timed to it.

## ⏳ Awaiting your approval
1. **Listen-through QA:** the AI cannot hear audio. Please check pronunciation, especially *Titiwangsa*, *FRU* (read as letters?), *Bentong*, *Volkswagen*, *Tok... tok... tok*, *"Jangan laju, nak."* Any bad line can be regenerated alone (~50–150 credits).
2. **Next credit spend (≈4,617 left):** (a) 3 signature SFX (VW engine, sting, radio knocks), (b) the Shorts CTA line (~50), (c) key scene stills using the two reference sheets as image references (~190 each).

## 🛠️ Requires external software / paid plan
- Image-to-video clips (39 scenes): ElevenLabs paid plan, or Kling / Runway / Veo
- Most scene images: budget exceeds the free tier (39 × 190 ≈ 7,400 credits)
- Final assembly + export: CapCut / DaVinci Resolve (ffmpeg here can assemble a rough cut once assets exist)
- Logo wordmark: Canva/Figma with the Cinzel font

## ❌ Not yet generated
Scene images, video clips, SFX, music, final MP4, Shorts MP4s.
