"""E001 rough cut / animatic: Ken Burns on the 39 scene stills, timed to the locked VO
(scene starts = first subtitle cue of each scene), full audio mix with music ducked under VO,
burned-in subtitles and content labels. Output: FINAL_VIDEO/MM_E001_FINAL.mp4 (1080p24).
Run from anywhere: python3 mm_e001_roughcut.py"""
import os, subprocess, tempfile
EP = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "EPISODE_001"))
SC, S, M = f"{EP}/IMAGES/SCENES", f"{EP}/SOUND_EFFECTS", f"{EP}/MUSIC"
END = 366.0  # VO ends 348.8; outro music + end screen run to ~6:06
# scene: start (master TC, s), motion
STARTS = {
 "001": 0.0, "002": 2.88, "003": 6.16, "004": 12.0, "005": 15.12, "006": 23.52, "007": 34.0,
 "008": 43.2, "009": 49.34, "010": 54.68, "011": 59.8, "012": 69.28, "013": 89.36, "014": 103.27,
 "015": 111.22, "016": 128.25, "017": 139.46, "018": 149.54, "019": 154.74, "020": 159.3,
 "021": 164.58, "022": 177.62, "023": 181.86, "024": 190.5, "025": 195.3, "026": 201.72,
 "027": 216.6, "028": 220.04, "029": 230.52, "030": 242.92, "031": 249.08, "032": 254.67,
 "033": 262.84, "034": 278.22, "035": 284.3, "036": 308.78, "037": 325.04, "038": 329.76, "039": 344.0}
STATIC = {"007", "015", "016", "039"}          # graphic cards: gentle fade only
PANS = {"002": "down", "009": "right", "011": "right", "008": "right", "027": "left", "024": "left"}
LABELS = [("FAKTA", 43.2, 49.0), ("FAKTA", 69.28, 89.0), ("LEGENDA", 89.36, 103.0), ("DRAMATISASI", 139.46, 145.0)]
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

def run(cmd): subprocess.run(cmd, check=True)

VC = f"{EP}/VIDEO_CLIPS"
CLIPS = {"005", "024", "025", "030", "031", "038"}   # AI image-to-video hero clips
HOLD_AFTER = {"038"}   # hold the clip's last frame after it (others: hold the still before it)

def probe(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)

def hero(n, dur, out):
    src = f"{VC}/MM_E001_CLIP_{n}.mp4"; L = probe(src) - 0.05
    k = min(max(dur / L, 1.0), 1.3); used = min(dur, L * k); rest = round(dur - used, 3)
    base = f"{os.path.dirname(out)}/{n}"
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", f"setpts=PTS*{k},scale=1920:1080:flags=lanczos,fps=24,format=yuv420p",
         "-t", f"{used}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", f"{base}_m.mp4"])
    parts = [f"{base}_m.mp4"]
    if rest > 0.04:
        fr = round(rest * 24)
        if n in HOLD_AFTER:
            run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", src, "-frames:v", "1", "-update", "1", f"{base}_last.png"])
            vf = (f"scale=3840:2160:flags=lanczos,zoompan=z='1+0.06*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1920x1080:fps=24,format=yuv420p")
            run(["ffmpeg", "-v", "error", "-y", "-i", f"{base}_last.png", "-vf", vf, "-frames:v", str(fr), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", f"{base}_h.mp4"])
            parts = parts + [f"{base}_h.mp4"]
        else:
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{SC}/MM_E001_SC_{n}.png", "-frames:v", str(fr), "-r", "24",
                 "-vf", "scale=1920:1080:flags=lanczos,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", f"{base}_h.mp4"])
            parts = [f"{base}_h.mp4"] + parts
    open(f"{base}_l.txt", "w").write("\n".join(f"file '{x}'" for x in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{base}_l.txt", "-c", "copy", out])

def clip(n, dur, out):
    if n in CLIPS and os.path.exists(f"{VC}/MM_E001_CLIP_{n}.mp4"): return hero(n, dur, out)
    src = f"{SC}/MM_E001_SC_{n}.png"; fr = round(dur * 24)
    if n in STATIC:
        vf = f"scale=1920:1080,format=yuv420p,fade=in:0:12,fade=out:{max(fr-12,0)}:12"
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", src, "-t", f"{dur}", "-r", "24", "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out]); return
    p = PANS.get(n)
    if p == "right": z, x, y = "1.12", f"(iw-iw/zoom)*on/{fr}", "(ih-ih/zoom)/2"
    elif p == "left": z, x, y = "1.12", f"(iw-iw/zoom)*(1-on/{fr})", "(ih-ih/zoom)/2"
    elif p == "down": z, x, y = "1.12", "(iw-iw/zoom)/2", f"(ih-ih/zoom)*on/{fr}"
    else: z, x, y = f"1+0.10*on/{fr}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"   # slow push-in
    vf = (f"scale=3840:2160:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={fr}:s=1920x1080:fps=24,"
          f"format=yuv420p")
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", str(fr), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", out])

def audio(out):
    fc = """[0]asplit=2[vo][k0];[k0]apad=whole_dur=366[key];
[1]volume=-14dB,adelay=21700|21700[m1];[2]volume=-15dB,adelay=201700|201700[m2];[3]volume=-11dB,adelay=325000|325000[m3];
[m1][m2][m3]amix=inputs=3:normalize=0:duration=longest[mus];
[mus][key]sidechaincompress=threshold=0.03:ratio=4:attack=40:release=600[musd];
[4]volume=-4dB,adelay=38000|38000[s1];[5]volume=-16dB,adelay=14000|14000[s2];
[6]atrim=0:6,afade=t=out:st=4.5:d=1.5,volume=-14dB,adelay=313800|313800[s3];
[7]volume=-8dB,adelay=240230|240230[s4];[8]afade=t=in:d=2,afade=t=out:st=16:d=4,volume=-20dB[s5];
[9]volume=-14dB,adelay=1500|1500[s6];[10]volume=-20dB,adelay=150|150[s7];
[11]volume=-14dB,adelay=154600|154600[s8];[12]volume=-20dB,adelay=159300|159300[s9];
[13]volume=-10dB,adelay=199000|199000[s10];[14]volume=-10dB,adelay=242900|242900[s11];
[15]volume=-10dB,adelay=250500|250500[s12];[16]volume=-12dB,adelay=184000|184000[s13];
[17]volume=-12dB,adelay=193000|193000[s14];[18]afade=t=in:d=1,afade=t=out:st=12:d=3,volume=-22dB,adelay=278200|278200[s15];
[19]volume=-12dB,adelay=151000|151000[s16];[20]volume=-6dB,adelay=344000|344000[s17];
[vo][musd][s1][s2][s3][s4][s5][s6][s7][s8][s9][s10][s11][s12][s13][s14][s15][s16][s17]amix=inputs=19:normalize=0:duration=longest,
atrim=0:366,afade=t=out:st=362:d=4,loudnorm=I=-14:TP=-1.0:LRA=11"""
    ins = [f"{EP}/VOICEOVER/MM_E001_VOICEOVER.wav", f"{M}/MM_E001_MUSIC_01_DREAD_BED.wav", f"{M}/MM_E001_MUSIC_02_CLIMAX.wav",
           f"{M}/MM_E001_MUSIC_03_OUTRO.wav", f"{S}/MM_E001_SFX_006_STING.wav", f"{S}/MM_E001_SFX_004_VW_ENGINE.wav",
           f"{S}/MM_E001_SFX_004_VW_ENGINE.wav", f"{S}/MM_E001_SFX_014_KNOCK_RADIO.wav", f"{S}/MM_E001_SFX_002_MOUNTAIN_WIND.wav",
           f"{S}/MM_E001_SFX_019_THUNDER.wav", f"{S}/MM_E001_SFX_001_WIPERS.wav", f"{S}/MM_E001_SFX_010_ENGINE_REV.wav",
           f"{S}/MM_E001_SFX_003_RADIO_STATIC.wav", f"{S}/MM_E001_SFX_013_SUB_HIT.wav", f"{S}/MM_E001_SFX_015_HORN.wav",
           f"{S}/MM_E001_SFX_016_TYRE_SKID.wav", f"{S}/MM_E001_SFX_005_HEARTBEAT.wav", f"{S}/MM_E001_SFX_012_PASS_WHOOSH.wav",
           f"{S}/MM_E001_SFX_017_RAIN_ROOF.wav", f"{S}/MM_E001_SFX_009_PHONE_VIBRATE.wav", f"{S}/MM_E001_SFX_006_STING.wav"]
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for i in ins: cmd += ["-i", i]
    run(cmd + ["-filter_complex", fc.replace("\n", ""), "-ar", "48000", "-c:a", "pcm_s16le", out])

def main():
    tmp = tempfile.mkdtemp(); keys = sorted(STARTS); lst = []
    for i, n in enumerate(keys):
        end = STARTS[keys[i + 1]] if i + 1 < len(keys) else END
        out = f"{tmp}/{n}.mp4"; clip(n, round(end - STARTS[n], 3), out); lst.append(f"file '{out}'")
    open(f"{tmp}/list.txt", "w").write("\n".join(lst))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy", f"{tmp}/video.mp4"])
    audio(f"{tmp}/mix.wav")
    lab = ",".join(f"drawbox=x=96:y=80:w={len(t)*24+48}:h=56:color=0x7A0F14@1:t=fill:enable='between(t,{a},{b})',"
                   f"drawtext=fontfile={FONT}:text='{t}':x=120:y=92:fontsize=32:fontcolor=0xE6E8EA:enable='between(t,{a},{b})'"
                   for t, a, b in LABELS)
    srt = f"{EP}/SUBTITLES/MM_E001_SUBTITLES.srt"
    style = "FontName=Inter,FontSize=20,PrimaryColour=&H00EAE8E6,OutlineColour=&H00000000,BackColour=&H80000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=40"
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/video.mp4", "-i", f"{tmp}/mix.wav",
         "-vf", f"{lab},subtitles={srt}:force_style='{style}'", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high", "-g", "12", "-bf", "2",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", "-shortest",
         f"{EP}/FINAL_VIDEO/MM_E001_FINAL.mp4"])
    print("wrote", f"{EP}/FINAL_VIDEO/MM_E001_FINAL.mp4")

if __name__ == "__main__": main()
