"""Builds the wide brand lockup (P tile + PRKRdev) as brand/wordmark.svg and brand/wordmark.png.
Run from anywhere: python brand/tools/wordmark.py   (needs Pillow and Consolas for the PNG)
Geometry matches the site header tile: 200-unit tile, P scale 3, 45-degree cut."""
from PIL import Image, ImageDraw, ImageFont
import math, os
OUT=os.path.join(os.path.dirname(__file__),'..')
BG,LINE,TXT=(11,11,15),(38,38,46),(245,245,247)
W,H,TX,TY=640,240,20,20          # canvas, tile origin
K,PX,PY=3,7,2.75                 # P scale and offset inside the tile
FS=101                           # wordmark font size
CUT=((PX+K*51,PY+K*10.25),(PX+K*12,PY+K*49.25))   # top end -> bottom end
SVG=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#0b0b0f"/><g transform="translate({TX} {TY})"><clipPath id="t"><rect x="1" y="1" width="198" height="198" rx="44"/></clipPath><rect x="1" y="1" width="198" height="198" rx="44" fill="#0b0b0f" stroke="#26262e" stroke-width="2"/><g clip-path="url(#t)"><path d="M193.5 0L0 193.5" stroke="#fff" stroke-opacity=".18" stroke-width="2"/><path transform="translate({PX} {PY}) scale({K})" d="M20.5 53.25V15.25h12a11 11 0 0 1 0 22H20.5" fill="none" stroke="#fff" stroke-width="9"/><path d="M{CUT[0][0]} {CUT[0][1]}L{CUT[1][0]} {CUT[1][1]}" stroke="#0b0b0f" stroke-width="10.5"/></g></g><text x="244" y="152" font-family="Consolas,ui-monospace,Menlo,monospace" font-size="{FS}" letter-spacing="-.02em" fill="#f5f5f7"><tspan font-weight="800">PRKR</tspan><tspan font-weight="300">dev</tspan></text></svg>'''
open(os.path.join(OUT,'wordmark.svg'),'w',encoding='utf-8').write(SVG)

S=4                                # supersample, then downscale
im=Image.new('RGB',(W*S,H*S),BG); d=ImageDraw.Draw(im)
T=(200*S,200*S)
tc=lambda x,y:((PX+K*x)*S,(PY+K*y)*S)      # glyph coords -> tile pixels
def mask(f):
    m=Image.new('L',T,0); f(ImageDraw.Draw(m)); return m
def rect(x0,y0,x1,y1): return lambda dr:dr.rectangle([*tc(x0,y0),*tc(x1,y1)],fill=255)
def bowl(dr):                               # right half of a ring, centre (32.5,26.25), r 6.5..15.5
    cx,cy=tc(32.5,26.25)
    dr.ellipse([cx-K*15.5*S,cy-K*15.5*S,cx+K*15.5*S,cy+K*15.5*S],fill=255)
    dr.ellipse([cx-K*6.5*S,cy-K*6.5*S,cx+K*6.5*S,cy+K*6.5*S],fill=0)
    dr.rectangle([0,0,cx,T[1]],fill=0)
from PIL import ImageChops
pm=mask(bowl)
for r in (rect(16,10.75,25,53.25),rect(16,10.75,32.5,19.75),rect(20.5,32.75,32.5,41.75)): pm=ImageChops.lighter(pm,mask(r))
hair=Image.new('RGB',T,tuple(int(c+(255-c)*.18) for c in BG))
hl=mask(lambda dr:dr.line([(193.5*S,0),(0,193.5*S)],fill=255,width=2*S))
tile=Image.new('RGB',T,BG); tile.paste(hair,mask=hl); tile.paste((255,255,255),mask=pm)
cut=mask(lambda dr:dr.line([tc(*(c/1 for c in ((CUT[0][0]-PX)/K,(CUT[0][1]-PY)/K))),tc((CUT[1][0]-PX)/K,(CUT[1][1]-PY)/K)],fill=255,width=int(10.5*S)))
tile.paste(BG,mask=ImageChops.multiply(cut,pm))   # the gap only erases the P
rm=mask(lambda dr:dr.rounded_rectangle([S,S,199*S,199*S],radius=44*S,fill=255))
im.paste(tile,(TX*S,TY*S),rm)
d.rounded_rectangle([(TX+1)*S,(TY+1)*S,(TX+199)*S,(TY+199)*S],radius=44*S,outline=LINE,width=2*S)
# wordmark
fb=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',FS*S); fr=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',FS*S)
x=244*S
for i,ch in enumerate('PRKRdev'):
    f=fb if i<4 else fr
    d.text((x,152*S),ch,font=f,fill=TXT,anchor='ls'); x+=f.getlength(ch)-.02*FS*S
im.resize((W*2,H*2),Image.LANCZOS).save(os.path.join(OUT,'wordmark.png'))
