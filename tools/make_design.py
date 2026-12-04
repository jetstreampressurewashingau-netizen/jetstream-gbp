"""Usage: python3 tools/make_design.py BEFORE.jpg AFTER.jpg NN slug layout
layout: split | slider | cards | polaroid   (rotate these so consecutive posts differ)
Builds a 3840x2880 branded image into posts/gbp-4k/NN-slug.jpg. Optional: run tools/upscale.py's up4() on the
photos first if they are small (needs torch+spandrel and RealESRGAN_x4plus.pth)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from designlib import *
b,a,n,slug,lay=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],sys.argv[5]
b=Image.open(b).convert('RGB'); a=Image.open(a).convert('RGB')
if lay=='split':
    bb=fit(b,W,CH); aa=fit(a,W,CH); im=canvas()
    m=mask_poly([(790,0),(1280,0),(1280,906),(490,906)]).crop((0,0,W,CH)); im.paste(Image.composite(aa,bb,m),(0,0))
    ImageDraw.Draw(im).line([(U(790),0),(U(490),CH)],fill=WHITE,width=U(9)); chip(im,30,28,250); tagB(im,110,860); tagA(im,1170,860)
elif lay=='slider':
    bb=fit(b,W,CH); aa=fit(a,W,CH); im=canvas(); im.paste(bb,(0,0)); x=U(640); im.paste(aa.crop((x,0,W,CH)),(x,0)); d=ImageDraw.Draw(im)
    d.rectangle((x-U(4),0,x+U(4),CH),fill=WHITE); d.ellipse((x-U(46),CH//2-U(46),x+U(46),CH//2+U(46)),fill=WHITE)
    chip(im,30,28,250); tagB(im,110,860); tagA(im,1170,860)
elif lay=='cards':
    im=bggrad(); im=bubbles(im); wlogo(im,40,26,230); put(im,card(b,520,600),50,200,-3); put(im,card(a,520,600),690,200,3)
    tagB(im,310,820); tagA(im,950,820)
else:
    im=Image.new('RGB',(W,H),LIGHT); clogo(im,40,26,230); put(im,card(b,520,600),80,190,-4); put(im,card(a,520,600),680,190,4)
    tagB(im,340,830); tagA(im,940,830)
save(im,n,slug); print('ok',n,slug)
