"""Makes the RKR variant of the terminal intro GIF from the dev version.
Replaces the typed `dev` (frames 18-31) with `RKR` in the same Consolas size/position.
Usage: python brand/tools/intro_rkr.py   (reads brand/animations/terminal.gif)"""
from PIL import Image,ImageDraw,ImageFont
import numpy as np, os
B=os.path.join(os.path.dirname(__file__),'..'); SRC=os.path.join(B,'animations','terminal.gif'); DST=os.path.join(B,'animations','terminal-rkr.gif')
FS,X0,BASE,LS,BG=100,262,470,-2,(8,8,12)
CELL=FS*.55+LS; WORD='RKR'
im=Image.open(SRC); frames=[];dur=[]
for i in range(im.n_frames):
    im.seek(i); frames.append(im.convert('RGB')); dur.append(im.info['duration'])
cur=np.array(frames[17])[483,295]             # cursor grey in the unfaded frames
# text states by frame: (letters shown, cursor shown)
state={18:(1,1),19:(2,1),20:(3,1),21:(3,0),22:(3,1)}
font=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',FS)
out=[]
for i,f in enumerate(frames):
    a=np.array(f)
    if i<18 or a[395:495,255:480].max()<30: out.append(f); continue   # untouched, or the text has already faded out
    k=a.max()/252.0                              # fade factor of this frame
    a[395:495,255:480]=BG                        # clear the old dev + cursor
    g=Image.fromarray(a); d=ImageDraw.Draw(g)
    n,c=state.get(i,(3,0))
    for j in range(n): d.text((X0+j*CELL,BASE),WORD[j],font=font,fill=tuple(int(252*k) for _ in range(3)),anchor='ls')
    if c: d.rectangle([X0+n*CELL+3,478,X0+n*CELL+48,489],fill=tuple(int(v*k) for v in cur))
    out.append(g)
out[0].save(DST,save_all=True,append_images=out[1:],duration=dur,loop=0,disposal=2,optimize=False)
