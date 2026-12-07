import numpy as np, json, sys
from scipy.signal import lfilter, fftconvolve, butter, sosfilt
SR=44100
rng_global=np.random.default_rng(7)
def mtof(m): return 440*2**((m-69)/12)
def lp(x,fc,order=2):
    sos=butter(order,fc/(SR/2),'low',output='sos'); return sosfilt(sos,x)
def hp(x,fc,order=2):
    sos=butter(order,fc/(SR/2),'high',output='sos'); return sosfilt(sos,x)
def bp(x,lo,hi,order=2):
    sos=butter(order,[lo/(SR/2),hi/(SR/2)],'band',output='sos'); return sosfilt(sos,x)

def ks(freq,dur,bright=0.6,decay=0.996,rng=None):
    rng=rng or rng_global
    n=int(dur*SR); Nf=SR/freq-0.5; N=int(Nf); fr=Nf-N
    exc=rng.uniform(-1,1,N)
    exc=lp(exc,1500+bright*6000) if bright<1 else exc
    x=np.zeros(n); x[:N]=exc
    a=np.zeros(N+3); a[0]=1; a[N]=-decay*0.5*(1-fr); a[N+1]=-decay*0.5; a[N+2]=-decay*0.5*fr
    y=lfilter([1],a,x)
    env=np.ones(n); r=int(0.03*SR); env[-r:]=np.linspace(1,0,r)
    return y*env
_CACHE={}
def _cached(kind,freq,dur,maker,maxdur=3.0):
    key=(kind,round(freq,2),int(rng_global.integers(3)))
    if key not in _CACHE: _CACHE[key]=maker()
    y=_CACHE[key]; n=min(len(y),int(dur*SR))
    out=y[:n].copy(); r=min(int(0.03*SR),n); out[-r:]*=np.linspace(1,0,r); return out
def oud(freq,dur,vel=1.0,rng=None):
    def mk():
        y=ks(freq,3.0,bright=0.55,decay=0.9965)
        y=y+bp(y,180,900)*0.6
        return y/(np.max(np.abs(y))+1e-9)*0.5
    return _cached('oud',freq,dur+0.6,mk)*vel
def qanun(freq,dur,vel=1.0,rng=None):
    def mk():
        y=ks(freq,3.5,bright=0.9,decay=0.998)
        return y/(np.max(np.abs(y))+1e-9)*0.4
    return _cached('qanun',freq,dur+0.8,mk)*vel
def pianoish(freq,dur,vel=1.0):
    n=int((dur+1.5)*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for k,(amp,dec) in enumerate([(1,1.2),(0.5,0.9),(0.3,0.6),(0.15,0.45),(0.08,0.3),(0.05,0.2)],1):
        y+=amp*np.sin(2*np.pi*freq*k*t*(1+0.0004*k*k))*np.exp(-t/(dec*(1.8 if freq<300 else 1.0)))
    att=np.minimum(1,t/0.004); y*=att
    return y*vel*0.25
_PC={}
def pad(freqs,dur,bright=1200,att=1.5,rel=1.5,amp=0.12):
    key=(tuple(round(f,2) for f in freqs),round(dur,3),bright,att,rel)
    if key not in _PC: _PC[key]=_pad(freqs,dur,bright,att,rel,1.0)
    return _PC[key]*amp
def _pad(freqs,dur,bright=1200,att=1.5,rel=1.5,amp=0.12):
    n=int((dur+rel)*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for f in freqs:
        for det in (-0.12,0,0.11):
            ff=f*2**(det/12)
            ph=rng_global.uniform(0,1)
            for k in range(1,10):
                y+=np.sin(2*np.pi*(ff*k*t+ph*k))/k*(0.8 if k>1 else 1)
    y=lp(y,bright,2)
    env=np.minimum(1,t/att)*np.where(t>dur, np.maximum(0,1-(t-dur)/rel),1)
    lfo=1+0.08*np.sin(2*np.pi*0.2*t)
    y=y*env*lfo; return y/ (np.max(np.abs(y))+1e-9)*amp
def bass(freq,dur,vel=1.0):
    n=int((dur+0.2)*SR); t=np.arange(n)/SR
    y=np.sin(2*np.pi*freq*t)+0.35*np.sin(2*np.pi*2*freq*t)+0.1*np.sin(2*np.pi*3*freq*t)
    env=np.exp(-t/max(dur*0.9,0.15))*np.minimum(1,t/0.006)
    r=int(0.05*SR); env[-r:]*=np.linspace(1,0,r)
    return lp(y*env,900)*vel*0.38
def doum(vel=1.0):
    n=int(0.5*SR); t=np.arange(n)/SR
    f=55+45*np.exp(-t/0.03)
    y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.22)
    y+=lp(rng_global.uniform(-1,1,n),600)*np.exp(-t/0.02)*0.3
    return y*vel*0.75
def tek(vel=1.0,bright=1.0):
    n=int(0.15*SR); t=np.arange(n)/SR
    y=bp(rng_global.uniform(-1,1,n),1800,7000*bright)*np.exp(-t/0.025)
    y+=np.sin(2*np.pi*420*t)*np.exp(-t/0.015)*0.4
    return y*vel*0.55
def riq(vel=1.0):
    n=int(0.25*SR); t=np.arange(n)/SR
    y=hp(rng_global.uniform(-1,1,n),6000)*np.exp(-t/0.06)
    return y*vel*0.22
def shaker(vel=1.0):
    n=int(0.09*SR); t=np.arange(n)/SR
    y=hp(rng_global.uniform(-1,1,n),5000)*np.sin(np.pi*t/0.09)
    return y*vel*0.12
def make_ir(sec=2.4,seed=3):
    r=np.random.default_rng(seed); n=int(sec*SR); t=np.arange(n)/SR
    L=r.uniform(-1,1,n)*np.exp(-t/(sec/6.5)); R=r.uniform(-1,1,n)*np.exp(-t/(sec/6.5))
    L=lp(L,5000); R=lp(R,5000); L[:int(0.012*SR)]=0; R[:int(0.017*SR)]=0
    return L/np.sqrt(np.sum(L**2)), R/np.sqrt(np.sum(R**2))
IR=make_ir()

SCALES={'hijaz':[0,1,4,5,7,8,10],'nahawand':[0,2,3,5,7,8,10],'kurd':[0,1,3,5,7,8,10],'ajam':[0,2,4,5,7,9,11]}
def deg2midi(root,scale,d):
    s=SCALES[scale]; o,i=divmod(d,7); return root+12*o+s[i]

class Track:
    def __init__(s,dur):
        s.n=int((dur+4)*SR); s.L=np.zeros(s.n); s.R=np.zeros(s.n); s.wetL=np.zeros(s.n); s.wetR=np.zeros(s.n)
    def add(s,y,t,pan=0.0,gain=1.0,wet=0.25):
        i=int(t*SR)
        if i>=s.n: return
        y=y[:s.n-i]*gain; l=np.sqrt(0.5*(1-pan)); r=np.sqrt(0.5*(1+pan))
        s.L[i:i+len(y)]+=y*l; s.R[i:i+len(y)]+=y*r
        s.wetL[i:i+len(y)]+=y*l*wet; s.wetR[i:i+len(y)]+=y*r*wet
    def mix(s):
        L=s.L+fftconvolve(s.wetL,IR[0])[:s.n]*0.9; R=s.R+fftconvolve(s.wetR,IR[1])[:s.n]*0.9
        return np.stack([L,R])

RHY=[ [(0,1),(1,0.5),(1.5,0.5),(2,1.5),(3.5,0.5)],
      [(0,0.5),(0.5,0.5),(1,1),(2,0.5),(2.5,0.5),(3,1)],
      [(0,1.5),(1.5,0.5),(2,0.5),(2.5,0.5),(3,1)],
      [(0,0.75),(0.75,0.25),(1,1),(2,1),(3,0.5),(3.5,0.5)],
      [(0,2),(2,1),(3,1)],
      [(0,0.5),(0.5,0.5),(1,0.5),(1.5,0.5),(2,2)] ]
def motif(rng,start_deg,bars=2,rhy_ids=None,rng_lo=0,rng_hi=9):
    notes=[]; d=start_deg
    for b in range(bars):
        r=RHY[rng.choice(rhy_ids) if rhy_ids else rng.integers(len(RHY))]
        for (p,du) in r:
            step=rng.choice([-2,-1,-1,0,1,1,2],p=[.08,.25,.12,.1,.25,.12,.08])
            d=int(np.clip(d+step,rng_lo,rng_hi)); notes.append((b*4+p,du,d))
    notes[-1]=(notes[-1][0],notes[-1][1],start_deg if rng.random()<0.5 else max(rng_lo,start_deg-2))
    return notes

def cue(dur,bpm,scale,root,energy,seed,style,ducks=(),hits=()):
    rng=np.random.default_rng(seed); tr=Track(dur); beat=60/bpm; bar=4*beat
    nb=int(np.ceil(dur/bar))+1
    # motifs: A, A', B
    A=motif(rng,4,2,rng_lo=0,rng_hi=9); B=motif(rng,6,2,rng_lo=2,rng_hi=10)
    A2=[(p,du,(d+(1 if rng.random()<0.3 else 0))) for p,du,d in A]; A2[-1]=(A2[-1][0],A2[-1][1],0)
    form=[A,A2,B,A2]
    prog={'hijaz':[0,0,6-7,0, 3,3,6-7,0],'nahawand':[0,5-7,3,4, 0,5-7,6-7,4],'kurd':[0,6-7,5-7,6-7, 0,3,6-7,0],'ajam':[0,5-7,3,4, 0,3,4,0]}[scale]
    for b in range(nb):
        t0=b*bar; sec=b//8
        if t0>dur+1: break
        ramp=min(1,(t0+0.01)/max(1e-3,energy.get('build',0.001)))
        rootdeg=prog[b%len(prog)]
        # pad
        if style in ('pad','all','soft'):
            chord=[mtof(deg2midi(root-12,scale,rootdeg+k)) for k in (0,2,4)]
            tr.add(pad(chord,bar,bright=energy.get('padbright',1400),att=0.8,rel=1.2,amp=0.10*energy.get('pad',1)),t0,0,1,0.5)
        # drone
        if energy.get('drone',0):
            tr.add(pad([mtof(root-24),mtof(root-17)],bar,bright=500,att=1.0,rel=1.0,amp=0.07*energy['drone']),t0,0,1,0.3)
        # bass
        if energy.get('bass',0):
            bf=mtof(deg2midi(root-24,scale,rootdeg))
            pat=energy.get('basspat',[(0,1),(1.5,0.5),(2,1),(3,0.5),(3.5,0.5)])
            for p,du in pat: tr.add(bass(bf,du*beat),t0+p*beat,0,energy['bass']*ramp,0.05)
        # percussion
        if energy.get('perc',0):
            pv=energy['perc']*ramp
            pat=energy.get('drum','maqsum')
            if pat=='maqsum': hitsD=[0,2]; hitsT=[0.5,1.5,3]; ka=[1,2.5,3.5]
            elif pat=='baladi': hitsD=[0,0.5,2]; hitsT=[1.5,3]; ka=[1,2.5,3.5]
            elif pat=='ayoub': hitsD=[0,1.5,2,3.5]; hitsT=[1,3]; ka=[0.5,2.5]
            elif pat=='soft': hitsD=[0]; hitsT=[2]; ka=[]
            for p in hitsD: tr.add(doum(0.9*pv),t0+p*beat,-0.1,1,0.15)
            for p in hitsT: tr.add(tek(0.7*pv),t0+p*beat,0.2,1,0.2)
            for p in ka: tr.add(tek(0.35*pv,0.7),t0+p*beat,-0.25,1,0.2)
            if energy.get('riq',0):
                for k in range(8): tr.add(riq((0.5 if k%2 else 0.9)*energy['riq']*ramp),t0+k*0.5*beat,0.35,1,0.2)
            if energy.get('shaker',0):
                for k in range(16): tr.add(shaker((1 if k%4==2 else 0.5)*energy['shaker']*ramp),t0+k*0.25*beat,0.4,1,0.1)
            if b%8==7 and energy.get('fill',1):
                for k in range(4): tr.add(tek(0.5*pv),t0+(3+k*0.25)*beat,0,1,0.2)
        # melody
        if energy.get('mel',0) and b>=energy.get('melstart',2):
            ph=form[(b//2)%4]; half=b%2
            inst=energy.get('inst','oud')
            for p,du,d in ph:
                if half*4<=p<half*4+4:
                    m=deg2midi(root,scale,d)
                    if inst=='piano':
                        tr.add(pianoish(mtof(m),du*beat,0.9),t0+(p-half*4)*beat,0.1,energy['mel'],0.35)
                    elif inst=='qanun':
                        tr.add(qanun(mtof(m+12),du*beat),t0+(p-half*4)*beat,0.2,energy['mel'],0.35)
                    else:
                        tst=t0+(p-half*4)*beat
                        if du>=1.5 and energy.get('trem',1):  # oud tremolo
                            k=0
                            while k*0.25<du-0.1:
                                tr.add(oud(mtof(m),0.25*beat,0.75 if k else 1),tst+k*0.25*beat,-0.15,energy['mel'],0.3); k+=1
                        else:
                            tr.add(oud(mtof(m),du*beat),tst,-0.15,energy['mel'],0.3)
            # counter line (qanun) octave above on B sections
            if energy.get('counter',0) and (b//2)%4==2:
                for p,du,d in ph:
                    if half*4<=p<half*4+4:
                        tr.add(qanun(mtof(deg2midi(root,scale,d+2)+12),du*beat),t0+(p-half*4)*beat+0.02,0.35,energy['counter'],0.4)
    for (t,kind) in hits:
        if kind=='boom':
            n=int(3*SR); tt=np.arange(n)/SR
            y=np.sin(2*np.pi*np.cumsum(40+60*np.exp(-tt/0.08))/SR)*np.exp(-tt/0.9)
            tr.add(y*0.9,t,0,1,0.4)
            tr.add(pad([mtof(root-12),mtof(root-5),mtof(root)],2.5,bright=3000,att=0.01,rel=2,amp=0.18),t,0,1,0.6)
        if kind=='riser':
            n=int(2*SR); tt=np.arange(n)/SR
            y=hp(rng_global.uniform(-1,1,n),2000)*(tt/2)**2*0.25
            tr.add(y,t-2,0,1,0.5)
    out=tr.mix()[:, :int(dur*SR)]
    # fade in/out
    fi=int(0.6*SR); fo=int(2.0*SR)
    out[:,:fi]*=np.linspace(0,1,fi); out[:,-fo:]*=np.linspace(1,0,fo)**1.5
    return out

def build(timeline_path,outwav):
    import soundfile as sf
    T=json.load(open(timeline_path))
    chap_start={}; chap_end={}
    for j in T:
        c=j['chap']; chap_start.setdefault(c,j['start']); chap_end[c]=j['start']+j['dur']
    total=max(chap_end.values())
    title_t=[j['start'] for j in T if j['ovl_kind']=='title'][0]
    live=[(j['start'],j['start']+j['dur']) for j in T if j['o'].get('audio')]
    def span(a,b): return chap_start[a], chap_end[b]
    D='D'
    cues=[
     # (chap_from, chap_to, params)
     (0,0, dict(bpm=104,scale='hijaz',root=62,seed=11,style='all',energy=dict(build=6,pad=0.6,bass=1,perc=1,riq=0.8,mel=1.0,counter=0.6,drone=0.8,drum='maqsum',melstart=1), hits=[(title_t,'boom'),(title_t,'riser')])),
     (1,2, dict(bpm=96,scale='nahawand',root=62,seed=21,style='all',energy=dict(build=4,pad=0.8,bass=0.9,perc=0.75,shaker=0.8,mel=0.85,counter=0.5,drum='baladi'))),
     (3,3, dict(bpm=92,scale='kurd',root=62,seed=31,style='all',energy=dict(build=4,pad=0.8,bass=0.8,perc=0.7,riq=0.5,mel=0.85,counter=0.5,drone=0.5,drum='maqsum'))),
     (4,4, dict(bpm=84,scale='hijaz',root=62,seed=41,style='all',energy=dict(build=10,pad=0.9,drone=1.0,bass=0.7,perc=0.6,mel=0.9,drum='ayoub',counter=0.4,melstart=2))),
     (5,5, dict(bpm=118,scale='hijaz',root=64,seed=51,style='all',energy=dict(build=3,pad=0.7,bass=1.1,perc=1.1,riq=1.0,shaker=0.8,mel=1.0,counter=0.7,drum='maqsum',melstart=1))),
     (6,6, dict(bpm=80,scale='kurd',root=62,seed=61,style='soft',energy=dict(build=4,pad=1.0,drone=0.8,bass=0.5,perc=0.45,drum='soft',mel=0.8,counter=0.3,padbright=900))),
     (7,7, dict(bpm=100,scale='ajam',root=62,seed=71,style='all',energy=dict(build=5,pad=0.8,bass=0.8,perc=0.65,shaker=0.9,mel=0.8,inst='qanun',counter=0.0,drum='baladi'))),
     (8,8, dict(bpm=66,scale='nahawand',root=62,seed=81,style='pad',energy=dict(pad=1.3,drone=0.9,mel=0.55,inst='qanun',padbright=1000,melstart=2))),
     (9,10, dict(bpm=78,scale='nahawand',root=62,seed=91,style='all',energy=dict(build=8,pad=1.1,bass=0.6,perc=0.4,drum='soft',mel=0.9,inst='piano',counter=0.4,padbright=1600,melstart=1))),
    ]
    mix=np.zeros((2,int((total+1)*SR)))
    XF=1.5
    for a,b,p in cues:
        s,e=span(a,b); s0=max(0,s-XF/2); e0=min(total,e+XF/2) if b!=10 else total
        hits=[(t-s0,k) for t,k in p.get('hits',[])]
        y=cue(e0-s0,p['bpm'],p['scale'],p['root'],p['energy'],p['seed'],p['style'],hits=hits)
        i=int(s0*SR); mix[:,i:i+y.shape[1]]+=y
        print('cue',a,b,round(s0,1),round(e0,1),flush=True)
    # ducking for live audio
    g=np.ones(mix.shape[1])
    for s,e in live:
        i0=int((s-0.8)*SR); i1=int((e+0.8)*SR); g[i0:i1]=np.minimum(g[i0:i1],0.0)
    # smooth gain
    k=int(0.8*SR); g=np.convolve(g,np.ones(k)/k,mode='same')
    mix*=g
    # end fade
    fo=int(2.5*SR); endi=int(total*SR); mix[:,endi-fo:endi]*=np.linspace(1,0,fo); mix[:,endi:]=0
    mix=mix[:,:int(total*SR)]
    pk=np.max(np.abs(mix)); mix=mix/pk*0.89
    sf.write(outwav,mix.T,SR,subtype='PCM_24')
    print('total',total)
if __name__=='__main__':
    build(sys.argv[1],sys.argv[2])
