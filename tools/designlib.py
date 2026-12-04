import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
import os as _o; BASE=_o.path.dirname(_o.path.dirname(_o.path.abspath(__file__))); R=BASE+'/posts/'; O=BASE+'/posts/gbp-4k/'; LG=BASE+'/assets/'
import os; os.makedirs(O,exist_ok=True)
S=3; W,H=1280*S,960*S
BLUE=(2,117,198); BR=(30,165,245); LIGHT=(228,243,255); WHITE=(255,255,255); YEL=(255,194,14); NAVY=(8,60,130)
FB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def U(x): return int(round(x*S))
def F(s): return ImageFont.truetype(FB,U(s))
FOOT=54
def fit(im,w,h,cx=0.5,cy=0.5):
    o=ImageOps.fit(im,(w,h),Image.LANCZOS,centering=(cx,cy))
    return o.filter(ImageFilter.UnsharpMask(radius=3,percent=45,threshold=2))
LC=Image.open(LG+'color_crop.png'); LW=Image.open(LG+'white_crop.png')
def logo(kind,wunits):
    src=LC if kind=='c' else LW; w=U(wunits); return src.resize((w,int(w*src.height/src.width)),Image.LANCZOS)
def bggrad(c1=BLUE,c2=BR,diag=True):
    a=Image.linear_gradient('L').resize((W,H)).rotate(0)
    if diag: a=Image.linear_gradient('L').resize((W,H)); a=a.rotate(35,expand=False,fillcolor=128)
    return Image.composite(Image.new('RGB',(W,H),c2),Image.new('RGB',(W,H),c1),a)
def bubbles(im,seed=1):
    import random; r=random.Random(seed); ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for _ in range(14):
        x,y,rad=r.randint(0,W),r.randint(0,H),U(r.randint(20,90)); d.ellipse((x-rad,y-rad,x+rad,y+rad),outline=(255,255,255,60),width=U(3),fill=(255,255,255,18))
    im.paste(ov,(0,0),ov); return im
def txt(d,xy,s,size,fill=WHITE,anchor='la',stroke=0,sf=(0,40,100),spacing=0.0):
    d.text((U(xy[0]),U(xy[1])),s,font=F(size),fill=fill,anchor=anchor,stroke_width=U(stroke),stroke_fill=sf,spacing=U(size*spacing))
def pill(im,cx,cy,s,size,bg,fg):
    d=ImageDraw.Draw(im); f=F(size); b=d.textbbox((0,0),s,font=f); w=b[2]-b[0]+U(size*1.1); h=U(size*1.75)
    sh=Image.new('RGBA',(w+U(40),h+U(40)),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((U(20),U(24),U(20)+w,U(24)+h),h//2,fill=(0,30,80,110)); sh=sh.filter(ImageFilter.GaussianBlur(U(7)))
    im.paste(sh,(U(cx)-w//2-U(20),U(cy)-h//2-U(20)),sh)
    d.rounded_rectangle((U(cx)-w//2,U(cy)-h//2,U(cx)+w//2,U(cy)+h//2),h//2,fill=bg); d.text((U(cx),U(cy)),s,font=f,fill=fg,anchor='mm')
def tagB(im,cx,cy): pill(im,cx,cy,'BEFORE',30,WHITE,BLUE)
def tagA(im,cx,cy): pill(im,cx,cy,'AFTER',30,YEL,NAVY)
def chip(im,x,y,wu=250):
    l=logo('c',wu); sh=Image.new('RGBA',(l.width+U(60),l.height+U(60)),(0,0,0,0))
    sh.paste((255,255,255,150),(U(30),U(30)),l.getchannel('A')); sh=sh.filter(ImageFilter.GaussianBlur(U(10)))
    sh2=Image.new('RGBA',sh.size,(0,0,0,0)); sh2.paste((0,30,80,170),(U(30),U(38)),l.getchannel('A')); sh2=sh2.filter(ImageFilter.GaussianBlur(U(7)))
    im.paste(sh,(U(x)-U(30),U(y)-U(30)),sh); im.paste(sh2,(U(x)-U(30),U(y)-U(30)),sh2); im.paste(l,(U(x),U(y)),l)
def wlogo(im,x,y,wu=250,anchor='l'):
    l=logo('w',wu); X=U(x) if anchor=='l' else (U(x)-l.width//2 if anchor=='c' else U(x)-l.width); im.paste(l,(X,U(y)),l)
def clogo(im,x,y,wu=250,anchor='l'):
    l=logo('c',wu); X=U(x) if anchor=='l' else (U(x)-l.width//2 if anchor=='c' else U(x)-l.width); im.paste(l,(X,U(y)),l)
def footer(im):
    d=ImageDraw.Draw(im); d.rectangle((0,H-U(FOOT),W,H),fill=BLUE); d.rectangle((0,H-U(FOOT),W,H-U(FOOT)+U(4)),fill=YEL)
    d.text((U(36),H-U(FOOT/2)+U(2)),'jetstreampressurewashing.au',font=F(24),fill=WHITE,anchor='lm')
    d.text((W-U(36),H-U(FOOT/2)+U(2)),'1300 983 918',font=F(30),fill=WHITE,anchor='rm'); return im
def card(img,w,h,r=26,bw=10):
    w,h=U(w),U(h); c=Image.new('RGBA',(w+U(bw)*2,h+U(bw)*2),(0,0,0,0)); m=Image.new('L',c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.size[0]-1,c.size[1]-1),U(r),fill=255)
    base=Image.new('RGBA',c.size,WHITE+(255,)); base.paste(fit(img,w,h),(U(bw),U(bw)))
    # inner round
    inner=Image.new('L',c.size,0); ImageDraw.Draw(inner).rounded_rectangle((U(bw),U(bw),U(bw)+w,U(bw)+h),U(r-bw/2),fill=255)
    out=Image.new('RGBA',c.size,(0,0,0,0)); out.paste(base,(0,0),m); return out
def put(im,c,x,y,ang=0,shadow=True):
    if ang: c=c.rotate(ang,expand=True,resample=Image.BICUBIC)
    if shadow:
        sh=Image.new('RGBA',(c.width+U(80),c.height+U(80)),(0,0,0,0)); sh.paste((0,40,100,120),(U(40),U(52)),c.getchannel('A')); sh=sh.filter(ImageFilter.GaussianBlur(U(16)))
        im.paste(sh,(U(x)-U(40),U(y)-U(40)),sh)
    im.paste(c,(U(x),U(y)),c)
def save(im,n,name):
    im=footer(im) if True else im
    im.convert('RGB').save(f'{O}{n:02d}-{name}.jpg',quality=93,subsampling=0)
def canvas(): return Image.new('RGB',(W,H))
CH=H-U(FOOT)
def mask_poly(pts): m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(U(x),U(y)) for x,y in pts],fill=255); return m.filter(ImageFilter.GaussianBlur(1))

