"""E002: derive scene start times from the VO word timestamps and write the SRT.
Inputs : VOICEOVER/MM_E002_VO_OFFSETS.json, VOICEOVER/SECTIONS/MM_E002_VO_WORDS.json
Outputs: STORYBOARD/MM_E002_SCENE_STARTS.json, SUBTITLES/MM_E002_SUBTITLES.srt"""
import json, os, re
EP = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "EPISODE_002"))
OFF = json.load(open(f"{EP}/VOICEOVER/MM_E002_VO_OFFSETS.json"))
WORDS = json.load(open(f"{EP}/VOICEOVER/SECTIONS/MM_E002_VO_WORDS.json"))
LEAD = 0.25  # cut slightly before the cue word

# scene -> (section, cue word, occurrence of that word in the section, 1-based)
CUES = {
 "001": ("01_HOOK", None, 0), "002": ("01_HOOK", "Kei-El-Ai-Ei", 1), "003": ("01_HOOK", "Seorang", 1),
 "004": ("01_HOOK", "Dari", 1), "005": ("01_HOOK", "Semuanya", 1), "006": ("01_HOOK", "Dirakam", 1),
 "007": ("01_HOOK", "Keesokan", 1), "008": ("01_HOOK", "Dan", 1), "009": ("01_HOOK", "Selamat", 1),
 "010": ("02_KIMCHOL", None, 0), "011": ("02_KIMCHOL", "Tapi", 1), "012": ("02_KIMCHOL", "Abang", 1),
 "013": ("02_KIMCHOL", "Dia", 1), "014": ("02_KIMCHOL", "Kisah", 1),
 "015": ("03_PAGI", None, 0), "016": ("03_PAGI", "Dia", 2), "017": ("03_PAGI", "Menurut", 1),
 "018": ("03_PAGI", "Kemudian", 1), "019": ("03_PAGI", "Kim", 2),
 "020": ("04_SIASATAN", None, 0), "021": ("04_SIASATAN", "Doan", 1), "022": ("04_SIASATAN", "Kemudian", 1),
 "023": ("04_SIASATAN", "Pada", 1), "024": ("04_SIASATAN", "Pakar", 1), "025": ("04_SIASATAN", "Polis", 1),
 "026": ("04_SIASATAN", "Dan", 2), "027": ("04_SIASATAN", "Seorang", 1),
 "028": ("05_KRISIS", None, 0), "029": ("05_KRISIS", "Pada", 1), "030": ("05_KRISIS", "Selepas", 1),
 "031": ("05_KRISIS", "Mayat", 1),
 "032": ("06_PERBICARAAN", None, 0), "033": ("06_PERBICARAAN", "Mereka", 1), "034": ("06_PERBICARAAN", "Pada", 1),
 "035": ("06_PERBICARAAN", "Tapi...", 1), "036": ("06_PERBICARAAN", "pulang", 1), "037": ("06_PERBICARAAN", "Tiga", 1),
 "038": ("07_PENUTUP", None, 0), "039": ("07_PENUTUP", "Malaysia", 1), "040": ("07_PENUTUP", "Empat", 1),
 "041": ("07_PENUTUP", "Tapi", 1), "042": ("07_PENUTUP", "Jadi", 1), "043": ("07_PENUTUP", "Ini", 1),
}
# Gap before a section start: the cut lands mid-gap (not right on the word)
SECTION_LEAD = {"02_KIMCHOL": 1.2, "03_PAGI": 0.8, "04_SIASATAN": 0.6, "05_KRISIS": 0.6, "06_PERBICARAAN": 0.6, "07_PENUTUP": 0.6}

def starts():
    out = {}
    for n, (sec, w, k) in CUES.items():
        base = OFF[sec][0]
        if w is None: out[n] = round(max(base - SECTION_LEAD.get(sec, 0), 0), 3); continue
        hits = [x for x in WORDS[sec] if x["text"].strip(",.:?") == w.strip(",.:?") or x["text"] == w]
        out[n] = round(base + hits[k - 1]["start"] - LEAD, 3)
    out["001"] = 0.0
    return dict(sorted(out.items()))

# Display fixes: TTS spelling -> on-screen spelling
MERGE = [(["KeiElAiEi", "dua"], "KLIA2"), (["K", "L", "I", "A", "dua"], "KLIA2"), (["V", "X"], "VX"), (["prima", "fasi"], "prima facie")]
def tokens(sec):
    ws = WORDS[sec]; out = []; i = 0
    while i < len(ws):
        for seq, rep in MERGE:
            got = [re.sub(r"[^\w]", "", x["text"]) for x in ws[i:i + len(seq)]]
            if got == seq:
                tail = re.sub(r"^[\w]+", "", ws[i + len(seq) - 1]["text"])  # keep trailing punctuation
                out.append({"text": rep + tail, "start": ws[i]["start"], "end": ws[i + len(seq) - 1]["end"]}); i += len(seq); break
        else:
            out.append(dict(ws[i])); i += 1
    for t in out: t["text"] = t["text"].replace("Kim Jong Nam", "Kim Jong-nam")
    return out

NOBREAK = {"Kim", "Jong", "ke", "di", "dan", "yang", "dari", "untuk", "atas", "dengan", "kepada", "agen", "Korea"}

def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def srt():
    cues = []
    for sec, (base, _) in OFF.items():
        cur = []
        for t in tokens(sec):
            cur.append(t); txt = " ".join(x["text"] for x in cur)
            hard = re.search(r"[.?!:]$|\.\.\.$", t["text"])
            soft = (len(txt) > 38 or (t["text"].endswith(",") and len(txt) > 22)) and t["text"] not in NOBREAK
            if hard or soft:
                cues.append([base + cur[0]["start"], base + cur[-1]["end"], txt]); cur = []
        if cur: cues.append([base + cur[0]["start"], base + cur[-1]["end"], " ".join(x["text"] for x in cur)])
    for i in range(len(cues)):  # hold each cue a little, never overlapping the next
        nxt = cues[i + 1][0] if i + 1 < len(cues) else cues[i][1] + 1
        cues[i][1] = min(cues[i][1] + 0.35, nxt - 0.05)
    # "Jong-nam" across tokens
    lines = []
    for i, (a, b, t) in enumerate(cues, 1):
        t = t.replace("Jong Nam", "Jong-nam")
        lines.append(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n")
    return "\n".join(lines), len(cues)

if __name__ == "__main__":
    s = starts(); json.dump(s, open(f"{EP}/STORYBOARD/MM_E002_SCENE_STARTS.json", "w"), indent=1)
    body, n = srt(); open(f"{EP}/SUBTITLES/MM_E002_SUBTITLES.srt", "w").write(body)
    print(s); print(n, "subtitle cues")
