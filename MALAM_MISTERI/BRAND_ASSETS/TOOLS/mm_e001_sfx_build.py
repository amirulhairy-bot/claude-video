import subprocess,numpy as np,wave
SR=48000
def load(f):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32).copy()
def fade(x,i=0.005,o=0.005):
    x=x.copy(); a=int(i*SR); b=int(o*SR)
    if a: x[:a]*=np.linspace(0,1,a)
    if b: x[-b:]*=np.linspace(1,0,b)
    return x
def norm_peak(x,db=-3.0):
    return x*(10**(db/20)/np.max(np.abs(x)))
def save(x,f):
    x=np.clip(x,-1,1); pcm=(x*8388607).astype(np.int32)
    b=b"".join(int(v).to_bytes(4,"little",signed=True)[:3] for v in pcm)  # 24-bit
    w=wave.open(f,"wb"); w.setnchannels(1); w.setsampwidth(3); w.setframerate(SR); w.writeframes(b); w.close()
T="TAKES/MM_E001_SFX_"
# 1) VW ENGINE: take T1, fade in/out, peak -3 dBFS
e=load(T+"004_VW_ENGINE_T1.mp3"); e=norm_peak(fade(e,0.5,1.5),-3.0); save(e,"MM_E001_SFX_004_VW_ENGINE.wav")
# 2) STING: reversed swell (reverse of T4's decay tail 0.3-2.2 s) -> hit T2
s2=load(T+"006_STING_T2.mp3"); s4=load(T+"006_STING_T4.mp3")
sw=s4[int(0.3*SR):int(2.2*SR)][::-1].copy()
sw*=np.linspace(0,1,len(sw))**1.5            # swelling envelope
sw=fade(sw,0.05,0.0)
gap=int(0.04*SR)
out=np.concatenate([sw,np.zeros(gap,np.float32),s2])
out=norm_peak(fade(out,0.01,0.3),-1.0); save(out,"MM_E001_SFX_006_STING.wav")
hit_at=(len(sw)+gap)/SR
# 3) RADIO KNOCKS: 3 knocks from T3 (onsets 1.08,1.56,2.04) over a looped static bed, ~0.9 s apart
k=load(T+"014_KNOCK_RADIO_T3.mp3")
knocks=[fade(k[int((o-0.02)*SR):int((o+0.19)*SR)],0.003,0.06) for o in (1.08,1.56,2.04)]
bedsrc=k[int(0.1*SR):int(1.0*SR)]
L=int(3.6*SR); bed=np.zeros(L,np.float32); seg=len(bedsrc); xf=int(0.1*SR); pos=0
while pos<L:
    piece=fade(bedsrc,0.1,0.1); n=min(len(piece),L-pos); bed[pos:pos+n]+=piece[:n]; pos+=seg-xf
bed=fade(bed,0.3,0.6)
starts=[0.45,1.35,2.25]
for st,kn in zip(starts,knocks):
    i=int(st*SR); n=min(len(kn),L-i); bed[i:i+n]+=kn[:n]
bed=norm_peak(bed,-3.0); save(bed,"MM_E001_SFX_014_KNOCK_RADIO.wav")
print("engine",len(e)/SR,"s | sting",round(len(out)/SR,2),"s, hit at",round(hit_at,2),"s | knocks",L/SR,"s at",starts)
