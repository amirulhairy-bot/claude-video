"""E002 final cut, in the locked E001 house style: Ken Burns on the stills, 6 hero clips,
content labels, burned-in subtitles, music ducked under the VO, SFX, loudnorm -14 LUFS.
Scene starts come from mm_e002_timing.py (STORYBOARD/MM_E002_SCENE_STARTS.json).
Output: FINAL_VIDEO/MM_E002_FINAL.mp4 (1080p24). Run: python3 mm_e002_timing.py && python3 mm_e002_roughcut.py"""
import json, os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.abspath(os.path.join(HERE, "..", "..", "EPISODE_002"))
E1 = os.path.abspath(os.path.join(HERE, "..", "..", "EPISODE_001"))
SC, S, M, VC = f"{EP}/IMAGES/SCENES", f"{EP}/SOUND_EFFECTS", f"{EP}/MUSIC", f"{EP}/VIDEO_CLIPS"
T = json.load(open(f"{EP}/STORYBOARD/MM_E002_SCENE_STARTS.json"))
END = round(T["043"] + 24.5, 2)   # end card holds ~24 s (VO sign-off + YouTube end screen)
STATIC = {"009", "014", "043"}
PANS = {"002": "right", "011": "right", "013": "left", "025": "right", "027": "left", "029": "left", "039": "right", "031": "left"}
CLIPS = {"003", "004", "019", "026", "034", "041"}
HOLD_AFTER = {"034", "041"}
LABELS = [("FAKTA", T["010"], T["010"] + 5), ("LAKONAN SEMULA", T["015"], T["015"] + 6), ("FAKTA", T["020"], T["020"] + 5),
          ("FAKTA", T["028"], T["028"] + 5), ("FAKTA", T["032"], T["032"] + 5)]
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

def run(cmd): subprocess.run(cmd, check=True)
def probe(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18"]

def hero(n, dur, out):
    src = f"{VC}/MM_E002_CLIP_{n}.mp4"; L = probe(src) - 0.05
    k = min(max(dur / L, 1.0), 1.3); used = min(dur, L * k); rest = round(dur - used, 3)
    base = f"{os.path.dirname(out)}/{n}"
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", f"setpts=PTS*{k},scale=1920:1080:flags=lanczos,fps=24,format=yuv420p",
         "-t", f"{used}", *ENC, f"{base}_m.mp4"])
    parts = [f"{base}_m.mp4"]
    if rest > 0.04:
        fr = round(rest * 24)
        if n in HOLD_AFTER:
            run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", src, "-frames:v", "1", "-update", "1", f"{base}_last.png"])
            vf = f"scale=3840:2160:flags=lanczos,zoompan=z='1+0.05*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1920x1080:fps=24,format=yuv420p"
            run(["ffmpeg", "-v", "error", "-y", "-i", f"{base}_last.png", "-vf", vf, "-frames:v", str(fr), *ENC, f"{base}_h.mp4"])
            parts = parts + [f"{base}_h.mp4"]
        else:
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{SC}/MM_E002_SC_{n}.png", "-frames:v", str(fr), "-r", "24",
                 "-vf", "scale=1920:1080:flags=lanczos,format=yuv420p", *ENC, f"{base}_h.mp4"])
            parts = [f"{base}_h.mp4"] + parts
    open(f"{base}_l.txt", "w").write("\n".join(f"file '{x}'" for x in parts))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{base}_l.txt", "-c", "copy", out])

def clip(n, dur, out):
    if n in CLIPS and os.path.exists(f"{VC}/MM_E002_CLIP_{n}.mp4"): return hero(n, dur, out)
    src = f"{SC}/MM_E002_SC_{n}.png"; fr = round(dur * 24)
    if n in STATIC:
        vf = f"scale=1920:1080,format=yuv420p,fade=in:0:12" + ("" if n == "043" else f",fade=out:{max(fr-12,0)}:12")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", src, "-frames:v", str(fr), "-r", "24", "-vf", vf, *ENC, out]); return
    p = PANS.get(n)
    if p == "right": z, x, y = "1.12", f"(iw-iw/zoom)*on/{fr}", "(ih-ih/zoom)/2"
    elif p == "left": z, x, y = "1.12", f"(iw-iw/zoom)*(1-on/{fr})", "(ih-ih/zoom)/2"
    else: z, x, y = f"1+0.10*on/{fr}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"   # slow push-in
    vf = f"scale=3840:2160:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={fr}:s=1920x1080:fps=24,format=yuv420p"
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-frames:v", str(fr), *ENC, out])

def audio(out):
    t = T
    music = [  # file, start, gain dB, src offset, length, fade in, fade out
        (f"{M}/TAKES/MM_E002_MUSIC_01_DREAD_T2.mp3", 0.0, -20, 0, t["009"], 2, 3),            # hook bed
        (f"{M}/MM_E002_MUSIC_01_DREAD.wav", t["010"] - 3.5, -14, 0, t["035"] - 67.1 - t["010"] + 7.5, 1.5, 4),  # main bed
        (f"{M}/MM_E002_MUSIC_02_CRISIS.wav", t["035"] - 67.1, -15, 0, 67.1, 3, 0),           # hard stop on the twist
        (f"{M}/TAKES/MM_E002_MUSIC_01_DREAD_T2.mp3", t["037"], -15, 40, t["042"] - t["037"] + 2, 4, 3),
        (f"{E1}/MUSIC/MM_E001_MUSIC_03_OUTRO.wav", t["042"] - 1.5, -12, 0, END - t["042"] + 1.5, 2, 4),
    ]
    E1S = f"{E1}/SOUND_EFFECTS"
    sfx = [
        (f"{S}/MM_E002_SFX_001_AIRPORT_AMB.mp3", 0.0, -17, 0, 22, 1, 4),
        (f"{S}/MM_E002_SFX_002_PA_CHIME.mp3", t["002"] + 0.3, -15, 0, 4, 0, 1),
        (f"{E1S}/MM_E001_SFX_005_HEARTBEAT.wav", t["004"], -11, 0, 6, 0.3, 1.5),
        (f"{S}/MM_E002_SFX_003_CCTV.mp3", t["005"], -15, 0, 5, 0.2, 1),
        (f"{E1S}/MM_E001_SFX_013_SUB_HIT.wav", t["008"] + 0.2, -10, 0, 5, 0, 1),
        (f"{E1S}/MM_E001_SFX_006_STING.wav", t["009"], -4, 0, 8, 0, 1),
        (f"{E1S}/MM_E001_SFX_012_PASS_WHOOSH.wav", t["014"] - 0.4, -13, 0, 3, 0, 0.5),
        (f"{S}/MM_E002_SFX_011_FOOTSTEPS.mp3", t["016"], -17, 0, 4, 0.3, 1),
        (f"{S}/MM_E002_SFX_004_MONITOR.mp3", t["017"], -19, 0, 10, 0.5, 1.5),
        (f"{S}/MM_E002_SFX_005_SIREN.mp3", t["019"], -15, 0, 9, 0.5, 3),
        (f"{E1S}/MM_E001_SFX_017_RAIN_ROOF.wav", t["019"], -23, 0, 6, 1, 2),
        (f"{S}/MM_E002_SFX_006_GLASS.mp3", t["022"] + 0.5, -15, 0, 4, 0, 1),
        (f"{E1S}/MM_E001_SFX_013_SUB_HIT.wav", t["023"] + 1.6, -9, 0, 5, 0, 1),
        (f"{S}/MM_E002_SFX_010_STAMP.mp3", t["024"] + 1.5, -13, 0, 4, 0, 1),
        (f"{S}/MM_E002_SFX_007_JET.mp3", t["026"], -12, 0, 6, 0.5, 2),
        (f"{E1S}/MM_E001_SFX_017_RAIN_ROOF.wav", t["028"], -23, 0, 6, 1, 2),
        (f"{S}/MM_E002_SFX_008_GAVEL.mp3", t["034"] + 1.0, -9, 0, 4, 0, 1),
        (f"{S}/MM_E002_SFX_009_CELL_DOOR.mp3", t["037"] + 0.5, -12, 0, 5, 0, 1),
        (f"{S}/MM_E002_SFX_012_LIGHTS_OFF.mp3", t["041"], -13, 0, 6, 0, 1.5),
        (f"{E1S}/MM_E001_SFX_006_STING.wav", t["043"], -7, 0, 8, 0, 2),
    ]
    ins = [f"{EP}/VOICEOVER/MM_E002_VOICEOVER.wav"]; fc = [f"[0]aresample=48000,aformat=channel_layouts=stereo,asplit=2[vo][k0];[k0]apad=whole_dur={END}[key]"]
    def chain(i, f, st, g, off, ln, fi, fo):
        ins.append(f); ms = int(st * 1000)
        c = f"[{i}]aresample=48000,aformat=channel_layouts=stereo,atrim={off}:{off+ln},asetpts=PTS-STARTPTS"
        if fi: c += f",afade=t=in:d={fi}"
        if fo: c += f",afade=t=out:st={max(ln-fo,0)}:d={fo}"
        return c + f",volume={g}dB,adelay={ms}|{ms}"
    i = 1; mus = []
    for m in music: fc.append(chain(i, *m) + f"[m{i}]"); mus.append(f"[m{i}]"); i += 1
    fc.append("".join(mus) + f"amix=inputs={len(mus)}:normalize=0:duration=longest[mus]")
    fc.append("[mus][key]sidechaincompress=threshold=0.03:ratio=4:attack=40:release=600[musd]")
    sx = []
    for s in sfx: fc.append(chain(i, *s) + f"[s{i}]"); sx.append(f"[s{i}]"); i += 1
    fc.append(f"[vo][musd]{''.join(sx)}amix=inputs={2+len(sx)}:normalize=0:duration=longest,"
              f"atrim=0:{END},afade=t=out:st={END-4}:d=4,loudnorm=I=-14:TP=-1.0:LRA=11")
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for f in ins: cmd += ["-i", f]
    run(cmd + ["-filter_complex", ";".join(fc), "-ar", "48000", "-c:a", "pcm_s16le", out])

def main():
    tmp = tempfile.mkdtemp(); keys = sorted(T); lst = []
    for i, n in enumerate(keys):
        end = T[keys[i + 1]] if i + 1 < len(keys) else END
        out = f"{tmp}/{n}.mp4"; clip(n, round(end - T[n], 3), out); lst.append(f"file '{out}'")
    open(f"{tmp}/list.txt", "w").write("\n".join(lst))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt", "-c", "copy", f"{tmp}/video.mp4"])
    audio(f"{tmp}/mix.wav")
    lab = ",".join(f"drawbox=x=96:y=80:w={len(t)*24+48}:h=56:color=0x7A0F14@1:t=fill:enable='between(t,{a},{b})',"
                   f"drawtext=fontfile={FONT}:text='{t}':x=120:y=92:fontsize=32:fontcolor=0xE6E8EA:enable='between(t,{a},{b})'"
                   for t, a, b in LABELS)
    srt = f"{EP}/SUBTITLES/MM_E002_SUBTITLES.srt"
    style = "FontName=Inter,FontSize=20,PrimaryColour=&H00EAE8E6,OutlineColour=&H00000000,BackColour=&H80000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=40"
    final = f"{EP}/FINAL_VIDEO/MM_E002_FINAL.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/video.mp4", "-i", f"{tmp}/mix.wav",
         "-vf", f"{lab},subtitles={srt}:force_style='{style}'", "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-profile:v", "high", "-g", "12", "-bf", "2",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", "-shortest", final])
    print("wrote", final, "tmp", tmp)

if __name__ == "__main__": main()
