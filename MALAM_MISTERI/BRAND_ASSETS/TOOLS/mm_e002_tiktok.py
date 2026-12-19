"""Cuts the 2 E002 TikTok clips (1080x1920, 24 fps) from the final cut's CLEAN picture + mix
(video.mp4, mix.wav in the temp folder mm_e002_roughcut.py prints). Captions come from the SRT.
    python3 mm_e002_tiktok.py /path/to/roughcut_tmp
Layout follows the E001 Shorts but is moved into TikTok's safe zone (top ~200 px and bottom ~400 px are
covered by the app UI): picture square at y=330..1410, captions at y=1500, opener title over the picture,
"KISAH BENAR · LAKONAN SEMULA" label, CTA "KISAH PENUH DI YOUTUBE" (a TikTok link isn't clickable)."""
import json, os, re, subprocess, sys, tempfile
EP = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "EPISODE_002"))
E1 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "EPISODE_001"))
SRC = sys.argv[1]; VID, MIX = f"{SRC}/video.mp4", f"{SRC}/mix.wav"
T = json.load(open(f"{EP}/STORYBOARD/MM_E002_SCENE_STARTS.json"))
OFF = json.load(open(f"{EP}/VOICEOVER/MM_E002_VO_OFFSETS.json"))
CTA_VO = f"{EP}/SHORTS/MM_E002_TIKTOK_CTA_VO.mp3"
KEY = {"klia2", "vx", "racun", "membunuh", "membunuhnya", "mati", "tiada", "disabitkan", "dilepaskan", "dibebaskan", "kim",
       "jong-nam", "saraf", "gurauan", "televisyen", "mandatori", "bersalah", "sebab", "wanita", "beberapa", "saat"}
PERB_END = OFF["06_PERBICARAAN"][0] + OFF["06_PERBICARAAN"][1] + 0.4
SHORTS = {
    "01": dict(title="KLIA2.\\N13 FEB 2017.", open_sfx=(f"{EP}/SOUND_EFFECTS/MM_E002_SFX_003_CCTV.mp3", -10),
               pieces=[(0.0, T["009"] + 0.1)], cta_vis=(T["041"], T["041"] + 6.4)),
    "02": dict(title="DIDAKWA MEMBUNUH.\\NTAPI...", open_sfx=(f"{EP}/SOUND_EFFECTS/MM_E002_SFX_008_GAVEL.mp3", -8),
               pieces=[(T["032"] + 0.3, PERB_END)], cta_vis=(T["042"], T["042"] + 6.4)),
}
LABEL = "KISAH BENAR · LAKONAN SEMULA"
def run(c): subprocess.run(c, check=True)

def srt_cues():
    out = []
    for blk in open(f"{EP}/SUBTITLES/MM_E002_SUBTITLES.srt").read().strip().split("\n\n"):
        l = blk.split("\n"); a, b = [sum(float(x) * m for x, m in zip(re.split("[:,]", s)[:3], (3600, 60, 1))) + int(re.split("[:,]", s)[3]) / 1000
                                     for s in l[1].split(" --> ")]
        out.append((a, b, " ".join(l[2:])))
    return out

def chunks(a, b, text):
    w = text.split(); groups = [w[i:i + 3] for i in range(0, len(w), 3)]
    if len(groups) > 1 and len(groups[-1]) == 1:
        last = groups.pop(); groups[-1] = groups[-1] + last
    tot = sum(len(" ".join(g)) for g in groups); t = a; res = []
    for g in groups:
        d = (b - a) * len(" ".join(g)) / tot; res.append((t, t + d, g)); t += d
    return res

def ts(t): h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60; return f"{h}:{m:02d}:{s:05.2f}"

def ass(path, events):
    hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Inter Display Black,84,&H00EAE8E6,&H00EAE8E6,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,6,2,5,70,140,0,1
Style: Title,Inter Display Black,96,&H00EAE8E6,&H00EAE8E6,&H00140F7A,&H00000000,0,0,0,0,100,100,2,0,1,8,0,5,60,60,0,1
Style: Tag,Inter Display,40,&H00EAE8E6,&H00EAE8E6,&H00000000,&H00000000,1,0,0,0,100,100,10,0,1,0,0,8,40,40,215,1
Style: Lbl,Inter,34,&H00EAE8E6,&H00EAE8E6,&H00140F7A,&H00140F7A,1,0,0,0,100,100,3,0,3,12,0,8,40,40,275,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    open(path, "w").write(hdr + "\n".join(events) + "\n")

def build(n, cfg, allcues, tmp):
    parts, aparts, evs, t = [], [], [], 0.0
    def vpart(a, b, name):
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{b - a}", "-i", VID, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-r", "24", f"{tmp}/{name}.mp4"])
        return f"{tmp}/{name}.mp4"
    keys = {k.strip(',."?') for k in KEY}
    for i, (a, b) in enumerate(cfg["pieces"]):
        parts.append(vpart(a, b, f"{n}_{i}"))
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{b - a}", "-i", MIX, "-af", f"afade=t=in:d=0.06,afade=t=out:st={b - a - 0.25}:d=0.25", "-ar", "48000", "-ac", "2", f"{tmp}/{n}_{i}.wav"])
        aparts.append(f"{tmp}/{n}_{i}.wav")
        for ca, cb, tx in allcues:
            if cb <= a or ca >= b: continue
            for x, y, g in chunks(max(ca, a), min(cb, b), tx):
                words = [("{\\c&H27A2C9&}" + w.upper() + "{\\c&HEAE8E6&}") if w.lower().strip(',.?:"') in keys else w.upper() for w in g]
                evs.append(f"Dialogue: 0,{ts(x - a + t)},{ts(y - a + t)},Cap,,0,0,0,,{{\\pos(520,1500)}}" + " ".join(words))
        t += b - a
    a, b = cfg["cta_vis"]; d = b - a; parts.append(vpart(a, b, f"{n}_c"))
    run(["ffmpeg", "-v", "error", "-y", "-i", CTA_VO, "-ss", "4", "-i", f"{E1}/MUSIC/MM_E001_MUSIC_03_OUTRO.wav", "-filter_complex",
         f"[0]adelay=400|400,apad[v];[1]volume=-16dB,afade=t=in:d=0.5[m];[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{d},afade=t=out:st={d - 0.8}:d=0.8",
         "-ar", "48000", "-ac", "2", f"{tmp}/{n}_c.wav"]); aparts.append(f"{tmp}/{n}_c.wav")
    evs.append(f"Dialogue: 1,{ts(t + 0.3)},{ts(t + d)},Title,,0,0,0,,{{\\pos(540,1500)\\fad(300,0)}}KISAH PENUH\\N{{\\c&H27A2C9&}}DI YOUTUBE")
    total = t + d
    evs.append(f"Dialogue: 2,{ts(0)},{ts(total)},Tag,,0,0,0,,MALAM MISTERI")
    evs.append(f"Dialogue: 2,{ts(0)},{ts(t)},Lbl,,0,0,0,,{LABEL}")
    evs.append(f"Dialogue: 3,{ts(0)},{ts(2.4)},Title,,0,0,0,,{{\\pos(540,870)\\fad(0,250)}}{cfg['title']}")
    ass(f"{tmp}/{n}.ass", evs)
    open(f"{tmp}/{n}_v.txt", "w").write("\n".join(f"file '{p}'" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/{n}_v.txt", "-c", "copy", f"{tmp}/{n}_v.mp4"])
    ains = sum((["-i", p] for p in aparts), [])
    run(["ffmpeg", "-v", "error", "-y", *ains, "-filter_complex", "".join(f"[{i}]" for i in range(len(aparts))) + f"concat=n={len(aparts)}:v=0:a=1[a]",
         "-map", "[a]", f"{tmp}/{n}_a.wav"])
    osfx = cfg["open_sfx"]
    amix = (f"[1:a]volume=0dB[x];[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:2.4,afade=t=out:st=1.9:d=0.5,volume={osfx[1]}dB[o];"
            "[x][o]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1:LRA=11[a]")
    vf = ("[0:v]split[b][f];[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.12[bg];"
          "[f]crop=ih:ih,scale=1080:1080:flags=lanczos[fg];[bg][fg]overlay=0:330,"
          f"subtitles={tmp}/{n}.ass:fontsdir=/usr/share/fonts/opentype/inter,format=yuv420p[v]")
    out = f"{EP}/SHORTS/MM_E002_TIKTOK_{n}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/{n}_v.mp4", "-i", f"{tmp}/{n}_a.wav", "-i", osfx[0], "-filter_complex", vf + ";" + amix,
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
         "-ar", "48000", "-shortest", "-movflags", "+faststart", out])
    print(n, f"{total:.1f}s", out)

if __name__ == "__main__":
    c = srt_cues(); tmp = tempfile.mkdtemp()
    for n, cfg in SHORTS.items(): build(n, cfg, c, tmp)
