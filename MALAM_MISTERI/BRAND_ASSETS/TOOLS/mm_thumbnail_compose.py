from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
D="/home/user/claude-video/MALAM_MISTERI/EPISODE_001/THUMBNAIL/"
img=Image.open(D+"MM_E001_THUMBNAIL_BASE.png").convert("RGB")
W,H=img.size
fdir="/usr/share/fonts/opentype/inter/"
fb=fdir+("InterDisplay-Black.otf" if os.path.exists(fdir+"InterDisplay-Black.otf") else "InterDisplay-ExtraBold.otf")
# vignette: darken left + edges toward navy
v=Image.new("L",(W,H),0); dv=ImageDraw.Draw(v)
for x in range(W):
    a=int(max(0,170*(1-x/(W*0.62)))) 
    dv.line([(x,0),(x,H)],fill=a)
navy=Image.new("RGB",(W,H),(7,9,13))
img=Image.composite(navy,img,v)
ev=Image.new("L",(W,H),0); de=ImageDraw.Draw(ev); de.ellipse([-W*0.25,-H*0.35,W*1.25,H*1.35],fill=255)
ev=ev.filter(ImageFilter.GaussianBlur(120)); 
img=Image.composite(img,Image.blend(img,navy,0.75),ev)
lines=[("JANGAN",(230,232,234)),("POTONG",(230,232,234)),("DIA",(201,162,39))]
x0=60; y=150; gap=8
txt=Image.new("RGBA",(W,H),(0,0,0,0)); dt=ImageDraw.Draw(txt)
for t,c in lines:
    size=150 if t!="DIA" else 190
    f=ImageFont.truetype(fb,size)
    bb=dt.textbbox((0,0),t,font=f)
    dt.text((x0-bb[0],y-bb[1]),t,font=f,fill=c+(255,))
    y+= (bb[3]-bb[1])+gap+12
sh=Image.new("RGBA",(W,H),(0,0,0,0)); sh.paste((0,0,0,230),mask=txt.split()[3])
sh=sh.filter(ImageFilter.GaussianBlur(10))
glow=Image.new("RGBA",(W,H),(0,0,0,0)); glow.paste((122,15,20,140),mask=txt.split()[3]); glow=glow.filter(ImageFilter.GaussianBlur(28))
base=img.convert("RGBA")
for layer,off in ((glow,(0,0)),(sh,(6,8))):
    tmp=Image.new("RGBA",(W,H),(0,0,0,0)); tmp.paste(layer,off); base=Image.alpha_composite(base,tmp)
base=Image.alpha_composite(base,txt)
# red underline scratch + MM mark
d=ImageDraw.Draw(base)
d.rectangle([x0,y+4,x0+300,y+10],fill=(122,15,20,255))
fm=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",34)
d.text((x0,H-70),"MM",font=fm,fill=(230,232,234,200))
mmw=d.textbbox((0,0),"MM",font=fm)[2]; d.text((x0+mmw+14,H-60),"MALAM MISTERI",font=ImageFont.truetype(fdir+"Inter-SemiBold.otf",20),fill=(230,232,234,170))
out=base.convert("RGB")
out.save(D+"MM_E001_THUMBNAIL.png",optimize=True)
print(fb, os.path.getsize(D+"MM_E001_THUMBNAIL.png"), out.size, "text bottom y", y)
