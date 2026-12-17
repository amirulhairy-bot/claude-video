"""Cuts the 3 E001 Shorts (1080x1920, 24 fps) from the final-draft picture and mix.
Inputs: a CLEAN (no subtitles/labels) copy of the final-draft picture and its audio mix, as
written by mm_e001_roughcut.py into its temp folder (video.mp4, mix.wav). Pass that folder:
    python3 mm_e001_shorts.py /path/to/folder_with_video_mp4_and_mix_wav
Layout: blurred full-bleed background + centre-square crop of the 16:9 picture, big captions
(2-3 words, keywords in gold) below it, "MALAM MISTERI" tag on top, opener text, CTA card."""
import json, os, subprocess, sys, tempfile
EP = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "EPISODE_001"))
SRC = sys.argv[1]; VID, MIX = f"{SRC}/video.mp4", f"{SRC}/mix.wav"
SFX, MUS = f"{EP}/SOUND_EFFECTS", f"{EP}/MUSIC"
CTA_VO = f"{EP}/SHORTS/MM_E001_SHORTS_CTA_VO.mp3"
KEY = {"volkswagen", "kuning", "kosong", "karak", "hantu", "kuning.", "kosong.", "berhenti.", "merempuh.", "nak.\"",
       "tiada", "rakaman", "merah.", "malap.", "seorang", "sendiri.", "tok...", "lori", "balak", "jangan"}
SHORTS = {
    "01": dict(title="JAM 2:47 PAGI.\\NKARAK.", teaser=None, open_sfx=(f"{SFX}/MM_E001_SFX_003_RADIO_STATIC.wav", -10),
               pieces=[(0.0, 40.6)], cta_vis=(329.8, 336.4), label=None),
    "02": dict(title="SIAPA YANG\\NMEMANDU?", teaser=((198.0, 200.0), f"{SFX}/MM_E001_SFX_013_SUB_HIT.wav"), open_sfx=None,
               pieces=[(164.58, 201.7), (220.04, 230.45)], cta_vis=(345.0, 351.6), label="DRAMATISASI"),
    "03": dict(title="DASHCAM TAK RAKAM\\NKERETA ITU", teaser=((290.0, 292.0), f"{SFX}/MM_E001_SFX_003_RADIO_STATIC.wav"), open_sfx=None,
               pieces=[(245.24, 278.0), (284.30, 325.0)], cta_vis=(329.8, 336.4), label="DRAMATISASI"),
}
def run(c): subprocess.run(c, check=True)

def cues():
    off = json.load(open(f"{EP}/VOICEOVER/MM_E001_VO_OFFSETS.json")); out = []
    for l in open(f"{EP}/SUBTITLES/MM_E001_CUES.tsv"):
        p = l.rstrip("\n").split("\t")
        if p[0] in off: out.append((off[p[0]][0] + float(p[1]), off[p[0]][0] + float(p[2]), p[3]))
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
Style: Cap,Inter Display Black,86,&H00EAE8E6,&H00EAE8E6,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,6,2,5,60,60,0,1
Style: Title,Inter Display Black,92,&H00EAE8E6,&H00EAE8E6,&H00140F7A,&H00000000,0,0,0,0,100,100,2,0,1,7,0,5,40,40,0,1
Style: Tag,Inter Display,40,&H00EAE8E6,&H00EAE8E6,&H00000000,&H00000000,1,0,0,0,100,100,10,0,1,0,0,8,40,40,110,1
Style: Lbl,Inter,38,&H00EAE8E6,&H00EAE8E6,&H00140F7A,&H00140F7A,1,0,0,0,100,100,4,0,3,14,0,8,40,40,190,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    open(path, "w").write(hdr + "\n".join(events) + "\n")

def build(n, cfg, allcues, tmp):
    parts, evs, t = [], [], 0.0
    def vpart(a, b, name):
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{b - a}", "-i", VID, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-r", "24", f"{tmp}/{name}.mp4"])
        return f"{tmp}/{name}.mp4"
    aparts = []
    if cfg["teaser"]:
        (a, b), sfx = cfg["teaser"]; parts.append(vpart(a, b, f"{n}_t"))
        run(["ffmpeg", "-v", "error", "-y", "-i", sfx, "-af", f"apad,atrim=0:{b - a},volume=-6dB,afade=t=out:st={b - a - 0.3}:d=0.3", "-ar", "48000", "-ac", "2", f"{tmp}/{n}_t.wav"])
        aparts.append(f"{tmp}/{n}_t.wav"); t += b - a
    lab_start = t
    for i, (a, b) in enumerate(cfg["pieces"]):
        parts.append(vpart(a, b, f"{n}_{i}"))
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a}", "-t", f"{b - a}", "-i", MIX, "-af", f"afade=t=in:d=0.06,afade=t=out:st={b - a - 0.12}:d=0.12", "-ar", "48000", "-ac", "2", f"{tmp}/{n}_{i}.wav"])
        aparts.append(f"{tmp}/{n}_{i}.wav")
        for ca, cb, tx in allcues:
            if cb <= a or ca >= b: continue
            for x, y, g in chunks(max(ca, a), min(cb, b), tx):
                words = [("{\\c&H27A2C9&}" + w.upper() + "{\\c&HEAE8E6&}") if w.lower().strip(',."') in {k.strip(',."') for k in KEY} else w.upper() for w in g]
                evs.append(f"Dialogue: 0,{ts(x - a + t)},{ts(y - a + t)},Cap,,0,0,0,,{{\\pos(540,1640)}}" + " ".join(words))
        t += b - a
    # CTA
    a, b = cfg["cta_vis"]; d = b - a; parts.append(vpart(a, b, f"{n}_c"))
    run(["ffmpeg", "-v", "error", "-y", "-i", CTA_VO, "-ss", "4", "-i", f"{MUS}/MM_E001_MUSIC_03_OUTRO.wav", "-filter_complex",
         f"[0]adelay=400|400,apad[v];[1]volume=-16dB,afade=t=in:d=0.5[m];[v][m]amix=inputs=2:normalize=0:duration=longest,atrim=0:{d},afade=t=out:st={d - 0.8}:d=0.8",
         "-ar", "48000", "-ac", "2", f"{tmp}/{n}_c.wav"]); aparts.append(f"{tmp}/{n}_c.wav")
    evs.append(f"Dialogue: 1,{ts(t + 0.3)},{ts(t + d)},Title,,0,0,0,,{{\\pos(540,1610)\\fad(300,0)}}TONTON\\NKISAH PENUH")
    total = t + d
    # overlays: channel tag, opener, label
    evs.append(f"Dialogue: 2,{ts(0)},{ts(total)},Tag,,0,0,0,,MALAM MISTERI")
    evs.append(f"Dialogue: 3,{ts(0)},{ts(2.4)},Title,,0,0,0,,{{\\pos(540,300)\\fad(0,250)}}{cfg['title']}")
    if cfg["label"]: evs.append(f"Dialogue: 3,{ts(lab_start + 0.2)},{ts(lab_start + 2.4)},Lbl,,0,0,0,,{cfg['label']}")
    ass(f"{tmp}/{n}.ass", evs)
    open(f"{tmp}/{n}_v.txt", "w").write("\n".join(f"file '{p}'" for p in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/{n}_v.txt", "-c", "copy", f"{tmp}/{n}_v.mp4"])
    ains = sum((["-i", p] for p in aparts), [])
    run(["ffmpeg", "-v", "error", "-y", *ains, "-filter_complex", "".join(f"[{i}]" for i in range(len(aparts))) + f"concat=n={len(aparts)}:v=0:a=1[a]",
         "-map", "[a]", f"{tmp}/{n}_a.wav"])
    osfx = cfg["open_sfx"]
    amix = (f"[1:a]volume=0dB[x];[2:a]atrim=0:2.4,afade=t=out:st=1.9:d=0.5,volume={osfx[1]}dB[o];[x][o]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1:LRA=11[a]"
            if osfx else "[1:a]loudnorm=I=-14:TP=-1:LRA=11[a]")
    extra = ["-i", osfx[0]] if osfx else []
    vf = ("[0:v]split[b][f];[b]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.12[bg];"
          "[f]crop=ih:ih,scale=1080:1080:flags=lanczos[fg];[bg][fg]overlay=0:420,"
          f"subtitles={tmp}/{n}.ass:fontsdir=/usr/share/fonts/opentype/inter,format=yuv420p[v]")
    out = f"{EP}/SHORTS/MM_E001_SHORT_{n}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/{n}_v.mp4", "-i", f"{tmp}/{n}_a.wav", *extra, "-filter_complex", vf + ";" + amix,
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
         "-ar", "48000", "-shortest", "-movflags", "+faststart", out])
    print(n, f"{total:.1f}s", out)

if __name__ == "__main__":
    c = cues(); tmp = tempfile.mkdtemp()
    for n, cfg in SHORTS.items(): build(n, cfg, c, tmp)
