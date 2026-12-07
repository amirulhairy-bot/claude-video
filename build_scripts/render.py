import os, sys, json, subprocess, math
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
sys.path.insert(0, os.path.dirname(__file__))
import edl
W,H,FPS=1920,1080,30
B="/tmp/claude-0/s/783875094753/scratchpad/build"
F="/tmp/claude-0/s/783875094753/scratchpad/fonts"
os.makedirs(f"{B}/seg",exist_ok=True); os.makedirs(f"{B}/ovl",exist_ok=True); os.makedirs(f"{B}/aud",exist_ok=True)
GOLD=(232,194,122,255)
def font(name, size, wght=None):
    path={'mont':f"{F}/Montserrat%5Bwght%5D.ttf",'play':f"{F}/PlayfairDisplay%5Bwght%5D.ttf"}[name]
    f=ImageFont.truetype(path,size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception as e: print(e)
    return f
def spaced(d, xy, text, f, fill, spacing, anchor_center=True):
    # draw letter-spaced text centered at xy
    widths=[d.textlength(ch,font=f) for ch in text]
    total=sum(widths)+spacing*(len(text)-1)
    x=xy[0]-total/2 if anchor_center else xy[0]
    for ch,w in zip(text,widths):
        d.text((x,xy[1]),ch,font=f,fill=fill,anchor='ls'); x+=w+spacing
def shadow_layer(img, radius=8, alpha=200):
    a=img.split()[3]
    sh=Image.new('RGBA',img.size,(0,0,0,0)); blk=Image.new('RGBA',img.size,(0,0,0,alpha))
    sh.paste(blk,(0,0),a.filter(ImageFilter.GaussianBlur(radius)))
    out=Image.alpha_composite(sh,img); return out
def wrap(d,text,f,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def caption_png(text, path):
    img=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(img)
    f=font('mont',44,600); lines=wrap(d,text,f,1400)
    lh=58; th=lh*len(lines); y0=H-70-th
    maxw=max(d.textlength(l,font=f) for l in lines)
    box=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(box)
    bd.rounded_rectangle((W/2-maxw/2-34,y0-22,W/2+maxw/2+34,y0+th+14),radius=18,fill=(0,0,0,135))
    t=Image.new('RGBA',(W,H),(0,0,0,0)); td=ImageDraw.Draw(t)
    for i,l in enumerate(lines): td.text((W/2,y0+i*lh+lh/2-4),l,font=f,fill=(255,255,255,255),anchor='mm')
    # small gold accent bar
    bd.rectangle((W/2-maxw/2-34,y0-22,W/2-maxw/2-28,y0+th+14),fill=GOLD)
    img=Image.alpha_composite(box,shadow_layer(t,4,160)); img.save(path)
def vignette(alpha=150):
    v=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(v)
    d.rectangle((0,0,W,H),fill=(0,0,0,alpha)); return v
def chapter_png(num,title,sub,path):
    img=vignette(120); t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t)
    spaced(d,(W/2,420),f"CHAPTER {num}",font('mont',34,600),GOLD,10)
    ft=font('play',118,700)
    if d.textlength(title,font=ft)>1700: ft=font('play',96,700)
    d.text((W/2,535),title,font=ft,fill=(255,255,255,255),anchor='mm')
    d.rectangle((W/2-70,622,W/2+70,625),fill=GOLD)
    d.text((W/2,680),sub,font=font('mont',38,500),fill=(240,240,240,255),anchor='mm')
    img=Image.alpha_composite(img,shadow_layer(t,10,220)); img.save(path)
def open_png(path):
    img=vignette(95); t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t)
    spaced(d,(W/2,350),"A FAMILY JOURNEY THROUGH",font('mont',36,600),GOLD,12)
    spaced(d,(W/2,600),"OMAN",font('play',250,800),(255,255,255,255),40)
    d.rectangle((W/2-90,650,W/2+90,654),fill=GOLD)
    d.text((W/2,715),"Muscat  ·  Nizwa  ·  Wahiba Sands  ·  Mountains & Sea",font=font('mont',40,500),fill=(245,245,245,255),anchor='mm')
    d.text((W/2,780),"December 2025",font=font('mont',32,400),fill=(230,230,230,255),anchor='mm')
    img=Image.alpha_composite(img,shadow_layer(t,12,230)); img.save(path)
def thanks_png(path):
    img=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(img)
    for y in range(H//2,H): g.line((0,y,W,y),fill=(0,0,0,int(200*(y-H/2)/(H/2))))
    t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t)
    d.text((W/2,880),"Thank you, Oman",font=font('play',110,700),fill=(255,255,255,255),anchor='mm')
    d.text((W/2,975),"for the warmest welcome a family could ask for",font=font('mont',40,500),fill=GOLD,anchor='mm')
    img=Image.alpha_composite(img,shadow_layer(t,10,220)); img.save(path)
def end_png(path):
    img=vignette(110); t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t)
    spaced(d,(W/2,380),"UNTIL WE MEET AGAIN",font('mont',36,600),GOLD,12)
    d.text((W/2,500),"Shukran, Oman",font=font('play',150,700),fill=(255,255,255,255),anchor='mm')
    d.rectangle((W/2-90,600,W/2+90,604),fill=GOLD)
    d.text((W/2,665),"Mountains, sea, desert and the kindest people.",font=font('mont',40,500),fill=(245,245,245,255),anchor='mm')
    d.text((W/2,725),"Oman, you have our hearts.",font=font('mont',40,500),fill=(245,245,245,255),anchor='mm')
    d.text((W/2,860),"Thanks for travelling with our family  —  subscribe for our next adventure",font=font('mont',30,500),fill=(225,225,225,255),anchor='mm')
    img=Image.alpha_composite(img,shadow_layer(t,10,220)); img.save(path)

# build job list
jobs=[]; t=0.0; timeline=[]
for c in edl.CHAPTERS:
    n=len(c['clips'])
    for i,(src,ss,dur,o) in enumerate(c['clips']):
        nf=round(dur*FPS); d=nf/FPS; idx=len(jobs)
        j=dict(idx=idx,src=src,ss=ss,dur=d,nf=nf,o=o,start=t,chap=c['num'],
               fadein=(i==0), fadeout=(i==n-1), ovl=None, ovl_kind=None)
        if c['num']==0: j['fadein']=(i==0); j['fadeout']=(i==n-1)
        p=f"{B}/ovl/{idx:03d}.png"
        if o.get('title')=='OPEN': open_png(p); j['ovl']=p; j['ovl_kind']='title'
        elif o.get('title')=='THANKS': thanks_png(p); j['ovl']=p; j['ovl_kind']='title'
        elif o.get('title')=='END': end_png(p); j['ovl']=p; j['ovl_kind']='end'
        elif i==0 and c['title']: chapter_png(c['num'],c['title'],c['sub'],p); j['ovl']=p; j['ovl_kind']='chapter'
        elif o.get('cap'): caption_png(o['cap'],p); j['ovl']=p; j['ovl_kind']='cap'
        jobs.append(j); t+=d
json.dump([{k:v for k,v in j.items()} for j in jobs],open(f"{B}/timeline.json",'w'),indent=1)
print("total",t, "clips",len(jobs))

def fg_chain(j):
    o=j['o']; sp=o.get('speed',1.0)
    pts=f"setpts=PTS/{sp}," if sp!=1 else ""
    if o.get('photo'):
        return None
    if o.get('mode')=='wide':
        y=o.get('y',0.5)
        return f"[0:v]{pts}crop=1080:608:0:(ih-608)*{y},scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5,fps={FPS},eq=contrast=1.05:saturation=1.15[v]"
    return (f"[0:v]{pts}fps={FPS},split[a][b];"
            f"[a]scale=270:480,crop=270:152,boxblur=12:3,scale={W}:{H},eq=brightness=-0.10:saturation=1.1[bg];"
            f"[b]scale=-2:{H}:flags=lanczos,eq=contrast=1.05:saturation=1.15[fg];"
            f"[bg][fg]overlay=(W-w)/2:0[v]")

def render(j):
    out=f"{B}/seg/{j['idx']:03d}.mp4"
    if os.path.exists(out) and os.path.getsize(out)>1000 and not os.environ.get('FORCE'): return
    o=j['o']; d=j['dur']; sp=o.get('speed',1.0)
    cmd=['ffmpeg','-v','error','-y']
    if o.get('photo'):
        im=ImageOps.exif_transpose(Image.open(j['src'])).convert('RGB')
        ph=f"{B}/ovl/photo_{j['idx']}.jpg"; im.save(ph,quality=95)
        cmd+=['-loop','1','-framerate',str(FPS),'-t',f"{d}",'-i',ph]
        nf=j['nf']
        fc=(f"[0:v]split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:152,boxblur=12:3,scale={W}:{H},eq=brightness=-0.10[bg];"
            f"[b]scale=1620:2160,zoompan=z='1+0.10*on/{nf}':x='iw/2-(iw/zoom/2)':y='ih/3-(ih/zoom/3)':d=1:s=810x1080:fps={FPS}[fg];"
            f"[bg][fg]overlay=(W-w)/2:0[v]")
    else:
        cmd+=['-ss',f"{j['ss']}",'-t',f"{d*sp+0.1}",'-i',j['src']]
        fc=fg_chain(j)
    last='v'
    if j['ovl']:
        cmd+=['-i',j['ovl']]
        k=j['ovl_kind']
        if k=='cap': a,b=0.35,max(d-0.55,1.0)
        elif k=='chapter': a,b=0.25,max(d-0.7,1.5)
        elif k=='end': a,b=0.6,d+5
        else: a,b=0.5,d-0.8
        fo=f",fade=t=out:st={b}:d=0.45:alpha=1" if b<d else ""
        fc+=f";[1:v]format=rgba,loop=loop={j['nf']+5}:size=1:start=0,setpts=N/{FPS}/TB,fade=t=in:st={a}:d=0.5:alpha=1{fo}[o];[{last}][o]overlay=0:0[v2]"; last='v2'
    fades=[]
    if j['fadein']: fades.append(f"fade=t=in:st=0:d=0.5")
    if j['fadeout']: fades.append(f"fade=t=out:st={d-(1.2 if j['ovl_kind']=='end' else 0.5)}:d={1.2 if j['ovl_kind']=='end' else 0.5}")
    fc+=f";[{last}]"+",".join(["tpad=stop_mode=clone:stop_duration=1"]+fades+["format=yuv420p"])+"[out]"
    cmd+=['-filter_complex',fc,'-map','[out]','-frames:v',str(j['nf']),'-r',str(FPS),
          '-c:v','libx264','-preset','medium','-crf','18','-profile:v','high','-pix_fmt','yuv420p','-an','-threads','3',out]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print("FAIL",j['idx'],r.stderr[-1500:]); return
    if o.get('audio'):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',f"{j['ss']}",'-t',f"{d}",'-i',j['src'],'-vn','-ac','2','-ar','48000',f"{B}/aud/{j['idx']:03d}.wav"])
    print("ok",j['idx'],flush=True)

if __name__=='__main__':
    only=[int(x) for x in sys.argv[1:]] if len(sys.argv)>1 else None
    todo=[j for j in jobs if only is None or j['idx'] in only]
    with ThreadPoolExecutor(2) as ex: list(ex.map(render,todo))
