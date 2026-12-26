#!/usr/bin/env python3
"""Generate NiagaraOS 1280x800 Android bootanimation.zip using Pillow."""
import argparse, math, os, zipfile
from PIL import Image, ImageDraw, ImageFont

def font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def draw_logo(draw, cx, cy, scale=1.0, angle=0):
    # Original NiagaraOS wave mark, drawn from rotated vector strokes.
    r = math.radians(angle)
    def pt(x, y):
        return (cx + (x*math.cos(r)-y*math.sin(r))*scale,
                cy + (x*math.sin(r)+y*math.cos(r))*scale)
    draw.arc((cx-78*scale, cy-78*scale, cx+78*scale, cy+78*scale), 205, 515,
             fill=(17,151,239), width=max(3, int(7*scale)))
    draw.line([pt(-37,-25), pt(-37,33), pt(0,-17), pt(37,33), pt(37,-25)],
              fill=(31,203,255), width=max(5, int(13*scale)), joint="curve")
    draw.arc((cx-59*scale, cy-59*scale, cx+59*scale, cy+59*scale), 30, 150,
             fill=(101,220,255), width=max(2, int(4*scale)))

def background():
    im = Image.new("RGB", (W,H))
    p = im.load()
    for y in range(H):
        t=y/(H-1)
        c=(int(5+3*t), int(10+10*t), int(20+24*t))
        for x in range(W): p[x,y]=c
    return im

def centered(draw, y, text, fnt, fill):
    box=draw.textbbox((0,0), text, font=fnt)
    draw.text(((W-(box[2]-box[0]))/2,y), text, font=fnt, fill=fill)

def bot(draw, x, y, phase=0):
    green=(63,207,126); dark=(7,22,27)
    # Simple flat mascot with a clear walk cycle.
    draw.rounded_rectangle((x-34,y-38,x+34,y+34), radius=15, fill=green)
    draw.line((x-18,y-38,x-29,y-55), fill=green, width=5)
    draw.line((x+18,y-38,x+29,y-55), fill=green, width=5)
    draw.ellipse((x-17,y-12,x-9,y-4), fill=dark)
    draw.ellipse((x+9,y-12,x+17,y-4), fill=dark)
    swing=round(math.sin(phase)*12)
    draw.line((x-18,y+30,x-23+swing,y+58), fill=green, width=13)
    draw.line((x+18,y+30,x+23-swing,y+58), fill=green, width=13)
    draw.line((x-30,y-15,x-44-swing,y+7), fill=green, width=11)
    draw.line((x+30,y-15,x+44+swing,y+7), fill=green, width=11)

def anvil(draw, cx, y, scale=1):
    col=(48,61,78); edge=(155,177,201)
    pts=[(cx-104*scale,y+18*scale),(cx-64*scale,y-15*scale),
         (cx+70*scale,y-15*scale),(cx+112*scale,y+18*scale),
         (cx+90*scale,y+43*scale),(cx-83*scale,y+43*scale)]
    draw.polygon(pts, fill=col, outline=edge)
    draw.polygon([(cx-65*scale,y+43*scale),(cx+72*scale,y+43*scale),
                  (cx+51*scale,y+82*scale),(cx-43*scale,y+82*scale)],
                 fill=(25,37,53), outline=edge)
    draw.line((cx-105*scale,y+18*scale,cx+112*scale,y+18*scale), fill=(203,219,234), width=max(2,int(3*scale)))

def make_frame(stage, frame):
    im=background(); d=ImageDraw.Draw(im)
    small=font(23,True); medium=font(36,True); big=font(54,True)
    cx,cy=W//2,H//2-25
    if stage=="intro":
        draw_logo(d,cx,cy,1.55)
        centered(d,cy+125,"NIAGARAOS",big,(235,245,255))
    elif stage=="walk":
        draw_logo(d,cx+250,cy-30,0.62)
        centered(d,cy+100,"NIAGARAOS",medium,(208,226,244))
        x=int(-50+(W+100)*frame/27)
        bot(d,x,cy+20,frame*0.55)
        d.line((0,cy+95,W,cy+95),fill=(20,48,75),width=2)
    elif stage=="reject":
        draw_logo(d,cx,cy-120,0.75)
        d.rounded_rectangle((cx-205,cy-30,cx+205,cy+100),radius=12,
                            fill=(27,14,25),outline=(239,66,83),width=5)
        centered(d,cy+5,"ACCESS DENIED",medium,(255,93,108))
        bot(d,cx-270,cy+55,frame)
        d.line((cx-230,cy+55,cx-215,cy+55),fill=(239,66,83),width=8)
    elif stage=="impact":
        bot(d,cx,cy+70,0)
        # Cartoon anvil drops, then settles. No injury detail.
        y=int(-130+min(1,frame/9)*(cy-5+130))
        anvil(d,cx,y,0.9)
        if frame>=10:
            d.rounded_rectangle((cx-295,cy+160,cx+295,cy+235),radius=9,
                                fill=(10,21,38),outline=(27,156,231),width=3)
            centered(d,cy+174,"THIS IS NIAGARAOS",small,(235,247,255))
    elif stage=="final":
        ang=frame*18
        draw_logo(d,cx,cy-35,1.45,ang)
        centered(d,cy+125,"NIAGARAOS",big,(235,245,255))
        centered(d,cy+198,"BUILT DIFFERENT.",small,(66,184,245))
    return im

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",required=True)
    ap.add_argument("--width",type=int,default=1280)
    ap.add_argument("--height",type=int,default=800)
    a=ap.parse_args()
    global W,H
    W,H=a.width,a.height
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        parts={"part0":[],"part1":[]}
        sequence=[("intro",12),("walk",28),("reject",12),("impact",18),("final",30)]
        for stage,count in sequence:
            target="part1" if stage=="final" else "part0"
            for i in range(count):
                path=os.path.join(tmp,target,f"{len(parts[target]):03d}.png")
                os.makedirs(os.path.dirname(path),exist_ok=True)
                make_frame(stage,i).save(path,optimize=True)
                parts[target].append(path)
        os.makedirs(os.path.dirname(os.path.abspath(a.output)),exist_ok=True)
        with zipfile.ZipFile(a.output,"w",compression=zipfile.ZIP_STORED) as z:
            z.writestr("desc.txt",f"{W} {H} 30\np 1 0 part0\np 0 0 part1\n")
            for part,files in parts.items():
                for path in files:
                    z.write(path,f"{part}/{os.path.basename(path)}")
    print(f"Created {a.output}: {W}x{H}, 30 FPS, 100 frames")

if __name__=="__main__": main()
