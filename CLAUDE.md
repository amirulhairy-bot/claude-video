# MALAM MISTERI: YouTube channel production repo
Malay-language Malaysian horror and true-crime documentary channel. Tagline: "Setiap Malam Ada Ceritanya".

## Read first, every session
1. `MALAM_MISTERI/BRAND_ASSETS/MM_VIDEO_STYLE_TEMPLATE.md`: **the locked house style.** The owner approved E001's final draft (`MALAM_MISTERI/EPISODE_001/FINAL_VIDEO/MM_E001_FINAL_DRAFT.mp4`). When asked to "make a video / episode", make it in this exact style.
2. `MALAM_MISTERI/BRAND_ASSETS/MM_BRAND_BIBLE.md`: brand, palette, narrator voice, labels.
3. The latest `EPISODE_###/MM_E###_PRODUCTION_STATUS.md`: what exists, what's pending.

## Working rules (from the owner)
- Use the ElevenLabs MCP tools for real assets. **Never claim an asset exists unless the tool confirmed it,** and report credits actually spent (`account_get_usage`).
- Ask before stages that spend significant credits (stills batch, music, video clips). Research, scripting, planning, local edits and re-cuts need no approval.
- Separate FAKTA / DAKWAAN / LEGENDA / DRAMATISASI. Never fabricate witnesses, evidence, statements or history. Cite sources.
- Two series: **KISAH SERAM** (legends, haunted places) and **KISAH JENAYAH** (real Malaysian murder/crime cases). The true-crime rules in the style template are mandatory: concluded cases only, no identifying child or sexual-offence victims, no AI likenesses of real people, no gore.
- The AI can't hear audio. Check it objectively (loudness, silence, onsets, waveforms) and ask the owner to listen.
- File layout: `MALAM_MISTERI/EPISODE_###/{RESEARCH,SCRIPT,STORYBOARD,VOICEOVER,IMAGES,VIDEO_CLIPS,SOUND_EFFECTS,MUSIC,SUBTITLES,THUMBNAIL,FINAL_VIDEO,YOUTUBE_METADATA,SHORTS}`. Name files `MM_E###_*`.
- Files over 100 MB (the final master, upload zip) stay out of git (see `.gitignore`); send them to the owner directly.
- Write in the language the owner writes in (Malay or English). Episode content is in natural Malaysian Malay.
