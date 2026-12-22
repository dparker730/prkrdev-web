"""Renders the full-bleed 512 logo PNG for a word under the P (default dev) and its SVG twin.
Usage: python brand/tools/logo_png.py dev|RKR   -> logo-512.png-style file (dev is only written with --force)
Geometry from brand/README.md (64-unit canvas). RKR is bold to match the wordmark; dev is regular."""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageChops
B=os.path.join(os.path.dirname(__file__),'..'); word=sys.argv[1] if len(sys.argv)>1 else 'dev'
S,N=8,512; K=N/64; SS=4                       # supersample
BG=(11,11,15); HAIR=tuple(int(c+(255-c)*.18) for c in BG)
T=(N*SS,N*SS); u=lambda v:v*K*SS
def mask(f):
    m=Image.new('L',T,0); f(ImageDraw.Draw(m)); return m
sx,sy=0,0                                      # rect/bowl coords below are already shifted
def R(x0,y0,x1,y1): return lambda d:d.rectangle([u(x0+sx),u(y0+sy),u(x1+sx),u(y1+sy)],fill=255)
def bowl(d):
    cx,cy=u(32.5+sx),u(26.25+sy)
    for r,v in ((15.5,255),(6.5,0)): d.ellipse([cx-u(r),cy-u(r),cx+u(r),cy+u(r)],fill=v)
    d.rectangle([0,0,cx,T[1]],fill=0)
pm=mask(bowl)
for r in (R(16,10.75,25,53.25),R(16,10.75,32.5,19.75),R(20.5,32.75,32.5,41.75)): pm=ImageChops.lighter(pm,mask(r))
img=Image.new('RGB',T,BG)
img.paste(Image.new('RGB',T,HAIR),mask=mask(lambda d:d.line([(0,u(61.25)),(u(60),u(1.25))],fill=255,width=int(u(1)))))  # hairline x+y=61.25
img.paste((255,255,255),mask=pm)
cut=mask(lambda d:d.line([(u(12),u(49.25)),(u(51),u(10.25))],fill=255,width=int(u(3.5))))
img.paste(BG,mask=ImageChops.multiply(cut,pm))   # gap erases only the P
d=ImageDraw.Draw(img)
fs=12.6*K*SS; font=ImageFont.truetype('C:/Windows/Fonts/'+('consolab' if word!='dev' else 'consola')+'.ttf',int(fs))
x=u(27.2)
for ch in word: d.text((x,u(53.25)),ch,font=font,fill=(255,255,255),anchor='ls'); x+=font.getlength(ch)-.25*K*SS
out=os.path.join(B,'logo-512.png' if word=='dev' else f'logo-{word.lower()}-512.png')
if word=='dev' and '--force' not in sys.argv: out=os.path.join(os.environ.get('TEMP','.'),'logo-dev-check.png')
img.resize((N,N),Image.LANCZOS).save(out); print(out)
