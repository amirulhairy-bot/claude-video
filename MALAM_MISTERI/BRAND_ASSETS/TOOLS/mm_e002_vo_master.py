"""E002: assemble the VO master from the 7 section MP3s with fixed gaps.
Writes VOICEOVER/MM_E002_VOICEOVER.wav (24-bit mono 48 kHz), _PREVIEW.mp3 and MM_E002_VO_OFFSETS.json."""
import json, os, subprocess
VO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "EPISODE_002", "VOICEOVER"))
NAMES = ['01_HOOK', '02_KIMCHOL', '03_PAGI', '04_SIASATAN', '05_KRISIS', '06_PERBICARAAN', '07_PENUTUP']
GAPS = [4, 2.5, 1.5, 1.5, 1.5, 1.5]
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
src = [f'{VO}/SECTIONS/MM_E002_VO_{n}.mp3' for n in NAMES]
off = {}; t = 0
for i, n in enumerate(NAMES):
    d = dur(src[i]); off[n] = [round(t, 3), round(d, 3)]; t += d + (GAPS[i] if i < 6 else 0)
json.dump(off, open(f'{VO}/MM_E002_VO_OFFSETS.json', 'w'), indent=1)
inp, fl = [], []
for i, n in enumerate(NAMES):
    inp += ['-i', src[i]]; ms = int(off[n][0] * 1000)
    fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=mono,adelay={ms}[a{i}]')
fl.append(''.join(f'[a{i}]' for i in range(7)) + 'amix=inputs=7:normalize=0:duration=longest[m]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fl), '-map', '[m]', '-c:a', 'pcm_s24le', f'{VO}/MM_E002_VOICEOVER.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{VO}/MM_E002_VOICEOVER.wav', '-b:a', '192k', f'{VO}/MM_E002_VOICEOVER_PREVIEW.mp3'], check=True)
print(off, 'VO total', round(t, 2))
