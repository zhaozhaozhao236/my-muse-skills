# 3s vertical card animation: PIL frames -> ffmpeg pipe. Fixed spec, one shot table, fixed seed.
import subprocess, math
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,DUR=540,960,30,3
N=round(DUR*FPS)
SHOTS=[(0.0,1.2,"代码生视频","不用生视频模型"),(1.2,2.2,"先关键帧拼图","验看再整片渲染"),(2.2,3.0,"一次渲完","ffprobe 终检")]
def font(s):
    for p in ["/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc","/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        try: return ImageFont.truetype(p,s)
        except OSError: pass
    return ImageFont.load_default()
def ease(x): return 1-(1-x)**3
p=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),
 "-i","-","-c:v","libx264","-pix_fmt","yuv420p","-movflags","+faststart","examples/demo.mp4"],
 stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
keys=[]
for i in range(N):
    t=i/FPS; img=Image.new("RGB",(W,H),(12,14,28)); d=ImageDraw.Draw(img)
    for k,(t0,t1,title,sub) in enumerate(SHOTS):
        if t0<=t<t1:
            a=ease(min(1,(t-t0)/0.35)); y=int(H*0.42-(1-a)*60)
            d.rounded_rectangle([40,y-90,W-40,y+150],28,fill=(24,30,58),outline=(90,160,255),width=3)
            d.text((W//2,y),title,font=font(54),fill=(255,255,255),anchor="mm")
            d.text((W//2,y+80),sub,font=font(30),fill=(170,200,255),anchor="mm")
            for j in range(3):
                cx=W//2+(j-1)*36; d.ellipse([cx-8,H-90,cx+8,H-74],fill=(90,160,255) if j==k else (70,80,110))
    if i in (15,45,75): keys.append(img.resize((270,480)))
    p.stdin.write(img.tobytes())
p.stdin.close(); p.wait()
sheet=Image.new("RGB",(270*3,480)); [sheet.paste(k,(j*270,0)) for j,k in enumerate(keys)]
sheet.save("examples/contact.jpg",quality=90)
print("frames",N,"rc",p.returncode)
