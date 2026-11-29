"""Render four illustrated proof steps as an animated GIF (Pillow)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SIZE = (880, 480)
BG = "#f1eee6"
INK = "#153831"
ACCENT = "#c75529"
LINE = "#7a8a7c"

def label(draw, xy, value, size=24, fill=INK):
    draw.text(xy, value, fill=fill, font=ImageFont.load_default(size), anchor="mm")

def arrow(draw, a, b):
    from math import atan2, cos, sin
    draw.line((a, b), fill=LINE, width=4)
    angle = atan2(b[1]-a[1], b[0]-a[0])
    tip = [b, (b[0]-14*cos(angle-0.46), b[1]-14*sin(angle-0.46)),
           (b[0]-14*cos(angle+0.46), b[1]-14*sin(angle+0.46))]
    draw.polygon(tip, fill=LINE)

def box(draw, xy, value, secondary=None):
    x,y = xy
    draw.rounded_rectangle((x-106,y-40,x+106,y+40),radius=14,outline=INK,width=3,fill="#ffffff")
    label(draw,(x,y-10 if secondary else y),value,24)
    if secondary:
        label(draw,(x,y+17),secondary,18,ACCENT)

def canvas(title, caption):
    img = Image.new("RGB",SIZE,BG)
    draw = ImageDraw.Draw(img)
    label(draw,(440,54),title,33)
    draw.line((65,92,815,92),fill=LINE,width=1)
    draw.line((65,403,815,403),fill=LINE,width=1)
    label(draw,(440,437),caption,21)
    return img, draw

frames = []
img, d = canvas("The three-state witness", "The first letter selects a low or high branch.")
box(d,(192,245),"Start I")
box(d,(635,171),"State L","a: 1   b: 0")
box(d,(635,322),"State H","a: 2   b: 2")
arrow(d,(299,225),(526,176))
arrow(d,(299,265),(526,317))
label(d,(407,171),"a / 0",20,ACCENT)
label(d,(407,324),"b / 0",20,ACCENT)
frames.append(img)

img, d = canvas("Safety forces agreement below 1", "Once the safe value is at least 1, C must match A below it.")
box(d,(170,250),"Prefix u","starts with a")
box(d,(440,250),"Extend by a's","A = 1")
box(d,(710,250),"Every prefix","B*(u) >= 1")
arrow(d,(277,250),(332,250))
arrow(d,(547,250),(602,250))
label(d,(440,338),"Therefore B is at least 1 on the entire a-cylinder.",23)
frames.append(img)

img, d = canvas("Use a return walk containing b", "Subtract the identities for the concatenation and the return.")
box(d,(170,248),"D","a-only closed walk")
box(d,(440,248),"T","return containing b")
box(d,(710,248),"DT","closed, contains b")
arrow(d,(277,248),(332,248))
arrow(d,(547,248),(602,248))
label(d,(440,339),"W(D) = W(DT) - W(T) = count_a(D).",24,ACCENT)
frames.append(img)

img, d = canvas("A prefix defeats liveness", "For every t > 1, prefix p already rules out t.")
d.line((164,239,720,239),fill=LINE,width=4)
for x,v,caption in [(268,"1","C*(p) and C(p a^infinity)"),(632,"2","Lower bound on sup C")]:
    d.ellipse((x-17,222,x+17,256),fill=ACCENT)
    label(d,(x,181),v,34)
    label(d,(x,296),caption,23)
frames.append(img)

frames[0].save(Path(__file__).with_name("guide.gif"), save_all=True,
               append_images=frames[1:], duration=[2800,3000,3200,3200], loop=0)
