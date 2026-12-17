# MM_E001 PRODUCTION STATUS (updated 2026-12-17)

## ElevenLabs account (re-checked after the hero-clips run)
- **Creator tier, active: 38,159 of 125,618 credits used. ≈87,460 left.** Hero clips = 6 × 3,959 = 23,754. Before that: Scene-stills run + Shorts CTA = 5,300 (16 stills with a reference sheet × 216, 19 without × 95, CTA 39). Music + generic SFX run = 8,989. 15 discounted image slots and 4 discounted video slots left. Earlier generations (voice, images) were made while it reported the free tier (~5,383 of 10,000 used).
- Speech ~1 credit/char · image ~190 (full price; 50% MCP launch discount on the next 50) · SFX ≈5 credits/sec (discounted)
- **Video generation is now available** (estimate, not run): ~7,919 credits per default Seedance 2.5 clip at full price, ~3,960 with the 50% discount (10 discounted slots left). 39 clips at that rate would exceed the monthly allowance, so it needs a cheaper model, shorter clips or fewer animated shots (the rest as Ken Burns stills).
- ⚠️ Licensing: paid plans generally include a commercial licence. Confirm in the ElevenLabs terms whether assets generated **while on the free tier** (the narration, reference images and thumbnail base) are covered, or regenerate them on the paid plan before monetising.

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
| **SFX: VW engine (T1), 10.0 s WAV** | `SOUND_EFFECTS/MM_E001_SFX_004_VW_ENGINE.wav` |
| **SFX: logo sting (edited: reversed swell + T2 hit), 4.94 s WAV** | `SOUND_EFFECTS/MM_E001_SFX_006_STING.wav` |
| **SFX: 3 radio knocks (edited from T3), 3.6 s WAV** | `SOUND_EFFECTS/MM_E001_SFX_014_KNOCK_RADIO.wav` |
| All 12 raw SFX takes | `SOUND_EFFECTS/TAKES/` |
| **15 generic SFX finals (WAV, 1 take each)** + raw MP3s | `SOUND_EFFECTS/MM_E001_SFX_0XX_*.wav`, `SOUND_EFFECTS/RAW/` |
| **SFX 018 whisper line (built from the VO, no credits)** | `SOUND_EFFECTS/MM_E001_SFX_018_WHISPER_LINE.wav` |
| **Music: dread bed 3:00 (T1), climax 1:15 (T3), outro 0:40 (T1), WAV** | `MUSIC/MM_E001_MUSIC_0X_*.wav` (all 12 takes in `MUSIC/TAKES/`) |
| **Full audio preview mix: VO + music (ducked) + SFX, −14.8 LUFS, 5:48.8** | `FINAL_VIDEO/MM_E001_PREVIEW_MIX.mp3` |
| **39 scene stills**: 35 AI stills, 1280×720, 1 take each (Faizal/VW scenes made with the reference sheets wired in), plus 4 cards built locally at 1920×1080 (007 sting, 015 FAKTA 2015, 016 DRAMATISASI, 039 end card) | `IMAGES/SCENES/MM_E001_SC_001–039.png` |
| Card builder script | `../BRAND_ASSETS/TOOLS/mm_e001_cards.py` |
| ~~Rough cut / animatic~~ (superseded by the final draft; still in git history): slow pans and zooms on the stills, cut to the locked VO; music ducked, 19 SFX placements, burned-in subtitles, FAKTA/LEGENDA/DRAMATISASI labels; −14.9 LUFS | `FINAL_VIDEO/MM_E001_ROUGH_CUT.mp4` |
| Rough-cut build script (scene start times live here; it also drops in the hero clips) | `../BRAND_ASSETS/TOOLS/mm_e001_roughcut.py` |
| **6 hero video clips** (Seedance 2.5 image-to-video, 5.06 s, 720p24, 1 take each, started from the approved stills): 005 VW reveal, 024 overtake, 025 empty seat, 030 brake lights, 031 skid, 038 VW fades into fog | `VIDEO_CLIPS/MM_E001_CLIP_0XX.mp4` |
| **FINAL DRAFT, 6:05, 1080p24, −14.9 LUFS**: the rough cut with the 6 clips cut in (clips slowed by up to 1.3× to fill their scene; 005/025/030/031 open on the still, and 038 holds on the empty fog after the car vanishes; the clips' own AI audio is stripped) | `FINAL_VIDEO/MM_E001_FINAL_DRAFT.mp4` |
| **UPLOAD MASTER, 6:05, 1080p24, H.264 High, CRF 17, AAC 320k, −14.9 LUFS (312 MB; not in git because it's over GitHub's 100 MB limit; rebuild with the rough-cut script)** | `FINAL_VIDEO/MM_E001_FINAL.mp4` |
| **YouTube upload package** (master + 3 Shorts + thumbnail + metadata + upload sheet; zip, not in git) | `MM_E001_YOUTUBE_UPLOAD.zip` |
| **Upload sheet**: settings, titles and descriptions for all 4 uploads, end screen, schedule, AI-content disclosure | `YOUTUBE_METADATA/MM_E001_UPLOAD_SHEET.md` |
| **3 Shorts, 1080×1920: 01 Hook 47 s · 02 Empty seat 56 s · 03 Dashcam twist 82 s, −14 LUFS** (no credits used) | `SHORTS/MM_E001_SHORT_0X.mp4`, script `../BRAND_ASSETS/TOOLS/mm_e001_shorts.py` |
| **Shorts CTA VO "Kisah penuh... di Malam Misteri. Tonton sekarang." (5.6 s)** | `SHORTS/MM_E001_SHORTS_CTA_VO.mp3` |
| VO + SFX placement preview (−15.7 LUFS) | `SOUND_EFFECTS/MM_E001_VO_SFX_PREVIEW.mp3` |
| Storyboard, 39 scenes + continuity sheet | `STORYBOARD/MM_E001_STORYBOARD.md` |
| Sound design plan | `SOUND_EFFECTS/MM_E001_SOUND_DESIGN.md` |
| Editing timeline | `FINAL_VIDEO/MM_E001_EDIT_TIMELINE.md` |
| YouTube metadata + thumbnail concept and prompt | `YOUTUBE_METADATA/MM_E001_METADATA.md` |
| 3 Shorts plans | `SHORTS/MM_E001_SHORTS_PLAN.md` |

Voice: *Shahrul – Resonant Documentary Narrator* (`3wAdeKitQJn7okqCfJjb`), model `eleven_v4`, default voice settings (the MCP tool does not expose stability/similarity/style/speed sliders; adjust those in the ElevenLabs web app if needed).
Actual: **5:38 of speech, 5:48.8 master** (with 4 s sting gap + 2.5 s DRAMATISASI gap + 1.5 s section gaps), ≈ **6:09 with the 20 s end screen**. The timeline, chapters and storyboard are re-timed to it.

## ⏳ Awaiting your approval
1. **Listen-through QA:** the AI cannot hear audio. Please check pronunciation, especially *Titiwangsa*, *FRU* (read as letters?), *Bentong*, *Volkswagen*, *Tok... tok... tok*, *"Jangan laju, nak."* Any bad line can be regenerated alone (~50–150 credits).
2. **Listen-check the SFX and music** (`FINAL_VIDEO/MM_E001_PREVIEW_MIX.mp3`, plus the alternative music takes in `MUSIC/TAKES/`). The AI picked by analysis only. Flagged: SFX 011 (two clicks?) and SFX 015 (blast ≈1 s).
3. **Review the stills / rough cut.** Any single still can be regenerated (~95, or ~216 with a reference sheet). Notes from the visual check:
   - 014: the "glowing eyes" panel is very faint.
   - 022: the high-beam flash isn't obvious.
   - 027: the hero car reads reddish, not dark grey.
   - Stills are 1280×720 and are upscaled to 1080p in the cut (slightly soft); a 2K/4K model costs more.
4. **Review the final draft.** Clip notes from the frame check:
   - 031: the car mostly drives forward and stops rather than skidding sideways; regenerate if it matters (~3,959).
   - 025: the steering-wheel movement is very subtle.
   - 024, 005, 030, 038: work as intended (038 is the strongest).

## 🛠️ Requires external software / paid plan
- Image-to-video clips (39 scenes): ElevenLabs paid plan, or Kling / Runway / Veo
- Final assembly + export: CapCut / DaVinci Resolve (ffmpeg here can assemble a rough cut once assets exist)
- Logo wordmark: Canva/Figma with the Cinzel font

## ❌ Not yet generated
Nothing new to generate. **Ready to upload**, pending your listen-through sign-off (Shorts are cut from the final draft, so any fix there needs a re-cut, which costs no credits).
