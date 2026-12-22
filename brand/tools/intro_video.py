"""Renders the intro GIF as Instagram-ready H.264 MP4s: 1080x1920 (Reels/Stories) and 1080x1080 (feed).
Usage: python brand/tools/intro_video.py [terminal|terminal-rkr]   (needs Pillow and ffmpeg on PATH)
The GIF timeline is kept; the final hold is extended so the finished mark is readable, and a silent audio track is added."""
import sys, os, subprocess, tempfile, shutil
from PIL import Image, ImageFilter
B=os.path.join(os.path.dirname(__file__),'..'); name=sys.argv[1] if len(sys.argv)>1 else 'terminal'
FPS=30; LEAD=400; HOLD_FRAME,HOLD_MS=23,2400; BG=(8,8,12)
g=Image.open(os.path.join(B,'animations',name+'.gif')); fr=[];dur=[]
for i in range(g.n_frames):
    g.seek(i); fr.append(g.convert('RGB')); dur.append(g.info['duration'])
dur[HOLD_FRAME]=HOLD_MS; dur[0]+=LEAD
ends=[sum(dur[:i+1]) for i in range(len(dur))]; total=ends[-1]
def up(im):  # 600 -> 1080, light sharpen to keep the slash crisp
    return im.resize((1080,1080),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2,percent=60,threshold=2))
cache={}
for tag,size in (('reel',(1080,1920)),('square',(1080,1080))):
    d=tempfile.mkdtemp(); n=int(total/1000*FPS); j=0
    for k in range(n):
        t=k*1000/FPS
        while ends[j]<=t: j+=1
        if j not in cache: cache[j]=up(fr[j])
        c=Image.new('RGB',size,BG); c.paste(cache[j],((size[0]-1080)//2,(size[1]-1080)//2)); c.save(f'{d}/{k:04d}.png')
    out=os.path.join(B,'animations',f'{name}-{tag}.mp4')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{d}/%04d.png','-f','lavfi','-i','anullsrc=r=44100:cl=stereo',
      '-c:v','libx264','-profile:v','high','-pix_fmt','yuv420p','-crf','12','-preset','slow','-movflags','+faststart','-c:a','aac','-b:a','96k','-shortest',out],check=True)
    shutil.rmtree(d); print(out, n,'frames', round(total/1000,2),'s')
