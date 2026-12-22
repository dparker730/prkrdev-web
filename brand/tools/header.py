"""Social/marketing banners: brand/header-x.png (1500x500 @2x) and brand/header-linkedin.png (1584x396 @2x).
Run: python brand/tools/header.py   (needs Pillow and Consolas). Left ~420px stays empty: the profile photo overlaps it."""
from PIL import Image, ImageDraw, ImageFont
import os
OUT=os.path.join(os.path.dirname(__file__),'..')
BG,TXT,MUT=(11,11,15),(245,245,247),(138,145,156)
S=2
def make(W,H,name):
    im=Image.new('RGB',(W*S,H*S),BG)
    ov=Image.new('RGBA',im.size,(0,0,0,0)); od=ImageDraw.Draw(ov)
    for i,a in enumerate((10,10,28,10,10)):          # the "cut", echoed as 45-degree hairlines
        x=W*.62+(i-2)*90
        od.line([((x+H*.55)*S,-20),((x-H*.55)*S,(H+20)*S)],fill=(255,255,255,a),width=2*S)
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im)
    k=H/500
    fb=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',int(140*k*S)); fr=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',int(140*k*S))
    ft=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',int(27*k*S)); fa=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',int(20*k*S))
    wm=[(c,fb if i<4 else fr) for i,c in enumerate('PRKRdev')]
    ww=sum(f.getlength(c) for c,f in wm)-.02*140*k*S*6
    tag='I build small apps, one at a time.'
    apps='Cortana MCC  ·  Detcoins  ·  Sans  ·  prkrdev.com'
    bw=max(ww,ft.getlength(tag),fa.getlength(apps))
    x0=(430*S+(W*S-430*S-bw)/2)                      # centre in the area right of the profile photo
    x=x0
    for c,f in wm: d.text((x,H*.54*S),c,font=f,fill=TXT,anchor='ls'); x+=f.getlength(c)-.02*140*k*S
    d.text((x0,H*.54*S+62*k*S),tag,font=ft,fill=TXT,anchor='ls')
    d.text((x0,H*.54*S+106*k*S),apps,font=fa,fill=MUT,anchor='ls')
    im.save(os.path.join(OUT,name))
make(1500,500,'header-x.png'); make(1584,396,'header-linkedin.png')

# YouTube: 2560x1440, everything inside the centred 1546x423 "all devices" safe area; avatar sits below the banner, so centre the text.
def youtube():
    W,H=2560,1440
    im=Image.new('RGBA',(W,H),BG+(255,)); od=ImageDraw.Draw(im)
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    for i,a in enumerate((10,10,28,10,10)):
        x=W*.5+(i-2)*160
        od.line([(x+H*.5,-20),(x-H*.5,H+20)],fill=(255,255,255,a),width=3)
    im=Image.alpha_composite(im,ov).convert('RGB'); d=ImageDraw.Draw(im)
    fb=ImageFont.truetype('C:/Windows/Fonts/consolab.ttf',190); fr=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',190)
    ft=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',44); fa=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',32)
    wm=[(c,fb if i<4 else fr) for i,c in enumerate('PRKRdev')]; step=lambda f,c:f.getlength(c)-.02*190
    ww=sum(step(f,c) for c,f in wm)
    x=(W-ww)/2; y=H/2-10
    for c,f in wm: d.text((x,y),c,font=f,fill=TXT,anchor='ls'); x+=step(f,c)
    d.text((W/2,y+85),'I build small apps, one at a time.',font=ft,fill=TXT,anchor='ms')
    d.text((W/2,y+145),'Cortana MCC  ·  Detcoins  ·  Sans  ·  prkrdev.com',font=fa,fill=MUT,anchor='ms')
    im.save(os.path.join(OUT,'header-youtube.png'))
youtube()
