#!/usr/bin/env python3
"""Wordless western standoff: robot vacuum vs one stubborn sock.
Drawn entirely with PIL primitives at 2x, downscaled to 1024x1024.
No text anywhere in the picture.

Composition notes (the joke has to read at thumbnail size):
- The rug is the main street: its trapezoid perspective, receding
  diamonds and fringe pull the eye to the empty ground between the
  two duelists, where a lint tumbleweed does the classic crossing.
- The vacuum (left) is the gunslinger: cowboy hat tilted over a
  lidar-turret visor with narrowed red eyes, side brush splayed like
  fingers hovering over a dustbin holster, grit-teeth grille below.
- The sock (right) refuses to move: upright striped tube, bandana
  knot, arms akimbo, gritted teeth, one spur on its heel, toe cap
  pointed straight at the vacuum.
- High noon is told without words: the wall clock's hands both point
  straight up, hard window light falls centre-frame, and long shadows
  stretch toward the viewer. Sweat drops on both sides sell the wait.
- Everything is vector-ish PIL shapes (ellipses, polygons, rounded
  rectangles) rendered at 2x so edges stay clean after downscaling;
  a fixed random seed keeps the dust motes identical on every run.
"""
import math, os
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = H = 1024 * S
img = Image.new("RGB", (W, H), (246, 201, 138))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v * S
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def pts(p): return [(sc(x),sc(y)) for x,y in p]
def ell(b, **kw): d.ellipse(box(*b), **kw)
def poly(p, **kw): d.polygon(pts(p), **kw)
def line(p, fill, width=4): d.line(pts(p), fill=fill, width=int(sc(width)), joint="curve")
def rrect(b, r, **kw): d.rounded_rectangle(box(*b), radius=sc(r), **kw)

INK=(58,36,28,255)

# ---- room: warm wall, high-noon blinds ----
for y in range(0,620,4):
    t=y/620
    c=(int(252-38*t),int(214-58*t),int(150-52*t),255)
    d.rectangle([0,sc(y),W,sc(y+4)],fill=c)
# window light centre-top
poly([(330,0),(700,0),(820,620),(210,620)],fill=(255,238,175,70))
# tall window behind clock, vertical mullions (no horizontal bars: wordless)
rrect((400,0,632,300),10,fill=(255,240,190,90),outline=(190,130,80,110),width=sc(4))
for x in (458,516,574):
    line([(x,0),(x,300)],(190,130,80,100),4)
# wall clock at noon (hands only, no numerals)
ell((472,52,552,132),fill=(255,250,232,255),outline=INK,width=sc(6))
line([(512,92),(512,64)],INK,7); line([(512,92),(512,78)],INK,10)
ell((505,85,519,99),fill=(190,60,45,255))
# picture frames as saloon signs (blank silhouettes)
rrect((86,90,238,230),8,fill=(146,92,58,255),outline=INK,width=sc(5))
poly([(105,205),(155,130),(190,180),(215,145),(228,205)],fill=(96,130,110,255))
ell((118,112,150,144),fill=(255,205,90,255))
rrect((800,82,940,214),8,fill=(146,92,58,255),outline=INK,width=sc(5))
ell((838,112,902,176),fill=(235,150,95,255)); poly([(812,202),(870,150),(928,202)],fill=(110,90,70,255))

# ---- floor + rug main street ----
d.rectangle(box(0,600,1024,1024),fill=(166,105,64,255))
for i in range(-4,12):
    line([(i*130,1024),(i*130+260,600)],(140,84,50,140),3)
for y in (650,730,830,950):
    line([(0,y),(1024,y)],(140,84,50,110),3)
# rug trapezoid
poly([(120,1024),(250,610),(774,610),(904,1024)],fill=(168,52,48,255),outline=INK)
poly([(165,1024),(282,640),(742,640),(859,1024)],fill=(196,72,58,255))
poly([(215,1024),(318,675),(706,675),(809,1024)],fill=(222,166,102,255))
poly([(270,1024),(355,712),(669,712),(754,1024)],fill=(184,62,54,255))
# rug diamonds receding
for cy,sz in [(735,18),(800,26),(885,36),(985,48)]:
    poly([(512,cy-sz),(512+sz*1.7,cy),(512,cy+sz),(512-sz*1.7,cy)],fill=(246,205,130,220),outline=(120,40,38,255))
# fringe
for x in range(150,890,28):
    line([(x,1018),(x-8,1024)],(246,220,170,255),5)

# sofa / armchair saloon silhouettes flanking street
def sofa(x,flip):
    # back, arms, cushions
    rrect((x,430,x+230,690),34,fill=(88,104,128,255),outline=INK,width=sc(5))
    rrect((x+18,462,x+112,610),24,fill=(104,122,148,255),outline=(52,62,82,255),width=sc(4))
    rrect((x+118,462,x+212,610),24,fill=(104,122,148,255),outline=(52,62,82,255),width=sc(4))
    rrect((x-18,540,x+52,716),28,fill=(72,88,112,255),outline=INK,width=sc(5))
    rrect((x+178,540,x+248,716),28,fill=(72,88,112,255),outline=INK,width=sc(5))
    rrect((x+8,610,x+222,700),20,fill=(96,114,140,255),outline=INK,width=sc(4))
sofa(-55,1); sofa(850,-1)
# floor lamp right-back, plant left-back
line([(908,610),(908,350)],INK,7); poly([(858,355),(958,355),(932,265),(884,265)],fill=(255,220,140,255),outline=INK)
poly([(70,620),(150,620),(138,545),(82,545)],fill=(176,84,52,255),outline=INK)
for ang in range(-70,75,24):
    ex=110+95*math.sin(math.radians(ang)); ey=545-120*math.cos(math.radians(ang))
    line([(110,550),(ex,ey)],(62,128,76,255),9)
    ell((ex-24,ey-14,ex+24,ey+14),fill=(78,150,88,255),outline=(42,96,56,255),width=sc(3))

# long noon shadows toward viewer
poly([(250,735),(455,735),(540,960),(300,960)],fill=(70,30,30,70))
poly([(665,740),(800,740),(860,955),(700,955)],fill=(70,30,30,70))

# ================= ROBOT VACUUM (left gunslinger) =================
# dust puffs behind
for cx,cy,r in [(150,720,42),(105,750,30),(195,755,34),(150,680,26)]:
    ell((cx-r,cy-r*0.62,cx+r,cy+r*0.62),fill=(238,220,190,190),outline=(190,160,120,160),width=sc(3))
# body disc, 3D side wall
ell((185,585,485,790),fill=(42,48,60,255),outline=INK,width=sc(6))
ell((185,545,485,750),fill=(238,242,246,255),outline=INK,width=sc(6))
ell((212,562,458,728),fill=(210,222,232,255),outline=(120,140,160,255),width=sc(4))
ell((252,580,418,700),fill=(248,250,252,255),outline=(150,168,188,255),width=sc(4))
# bumper stripe + sensors
d.arc(box(198,560,472,760),start=18,end=162,fill=(52,64,82,255),width=sc(16))
for cx in (250,335,420):
    ell((cx-13,690,cx+13,716),fill=(40,52,70,255))
    ell((cx-5,695,cx+3,703),fill=(120,220,255,255))
# lidar turret = head
rrect((282,492,392,575),34,fill=(52,64,84,255),outline=INK,width=sc(6))
rrect((296,508,378,548),20,fill=(24,32,46,255))
# narrowed angry eyes in turret visor, big and readable
line([(302,514),(334,526)],(255,214,80,255),9); line([(372,514),(340,526)],(255,214,80,255),9)
ell((312,526,332,550),fill=(255,80,60,255),outline=INK,width=sc(3))
ell((342,526,362,550),fill=(255,80,60,255),outline=INK,width=sc(3))
# cowboy hat tilted, brim above the eyes
poly([(212,492),(458,462),(476,494),(234,528)],fill=(146,92,48,255),outline=INK)
poly([(284,486),(304,408),(374,396),(400,478)],fill=(176,116,60,255),outline=INK)
poly([(294,462),(394,450),(400,478),(284,486)],fill=(112,64,36,255))
ell((334,460,352,478),fill=(255,205,80,255),outline=INK,width=sc(3))  # badge-ish buckle, no letter
# side brush = gun hand hovering at holster (right side, toward sock)
line([(455,665),(525,700)],(52,64,84,255),16)
# holster: dustbin pouch
poly([(468,700),(522,700),(512,772),(478,772)],fill=(120,72,40,255),outline=INK)
ell((478,688,518,716),fill=(80,48,28,255),outline=INK,width=sc(4))
# brush fingers splayed, twitching
for ang in (-42,-21,0,21,42):
    ex=535+66*math.cos(math.radians(ang)); ey=702+66*math.sin(math.radians(ang))
    line([(532,702),(ex,ey)],(255,176,60,255),11)
ell((508,678,556,726),fill=(70,84,106,255),outline=INK,width=sc(5))
# other brush trailing left
for ang in (150,180,210):
    ex=200+52*math.cos(math.radians(ang)); ey=700+52*math.sin(math.radians(ang))
    line([(202,700),(ex,ey)],(255,176,60,255),9)
# sweat drop + grit teeth grille
ell((436,466,468,500),fill=(120,205,255,255),outline=(60,130,190,255),width=sc(3)); poly([(442,474),(452,442),(462,474)],fill=(120,205,255,255))
rrect((292,716,382,746),12,fill=(52,64,84,255),outline=INK,width=sc(4))
for x in range(306,376,14):
    line([(x,720),(x,742)],(240,246,250,255),5)

# ================= SOCK (right, stubborn) =================
# upright sock: leg tube, heel bump, toe foot pointing left at vacuum
sock=[(690,330),(800,330),(806,560),(838,610),(838,700),(812,742),(660,742),(612,720),(612,668),(660,640),(688,600),(684,430)]
poly(sock,fill=(250,246,236,255),outline=INK)
# shading right side
poly([(760,330),(800,330),(806,560),(838,610),(838,700),(812,742),(770,742),(772,560)],fill=(226,218,202,255))
# red stripes at cuff
for i,y in enumerate((352,386,420)):
    poly([(688,y),(802,y),(803,y+20),(687,y+20)],fill=(205,52,52,255) if i!=1 else (52,92,160,255))
# folded cuff
rrect((678,300,812,356),20,fill=(255,252,244,255),outline=INK,width=sc(6))
for x in range(700,800,20):
    line([(x,308),(x,348)],(200,190,170,255),4)
# rounded foot pointing at the vacuum, blue toe cap
rrect((598,648,812,744),44,fill=(250,246,236,255),outline=INK,width=sc(6))
d.pieslice(box(598,648,694,744),start=90,end=270,fill=(52,92,160,255),outline=INK,width=sc(5))
line([(646,650),(646,742)],INK,5)
# re-assert leg front edge over foot join
line([(688,600),(688,660)],INK,5)
# bandana knot on side
poly([(800,455),(862,430),(848,492),(806,500)],fill=(205,52,52,255),outline=INK)
ell((792,452,822,482),fill=(170,38,42,255),outline=INK,width=sc(4))
for cx,cy in [(832,452),(820,472)]:
    ell((cx-5,cy-5,cx+5,cy+5),fill=(255,240,220,255))
# angry face: brows, eyes locked left, gritted mouth
line([(700,492),(738,508)],INK,10); line([(782,492),(746,508)],INK,10)
ell((706,508,736,542),fill=(255,255,255,255),outline=INK,width=sc(4))
ell((750,508,780,542),fill=(255,255,255,255),outline=INK,width=sc(4))
ell((708,518,724,536),fill=INK); ell((752,518,768,536),fill=INK)
rrect((716,562,772,592),8,fill=(255,255,255,255),outline=INK,width=sc(5))
for x in range(728,770,14):
    line([(x,564),(x,590)],INK,4)
line([(718,577),(770,577)],INK,4)
# arms akimbo: lint-fuzz arms, fists on hips
line([(690,545),(628,600),(668,648)],(226,218,202,255),20)
line([(690,545),(628,600),(668,648)],INK,3)
ell((650,630,688,668),fill=(250,246,236,255),outline=INK,width=sc(5))
line([(800,545),(858,595),(822,645)],(226,218,202,255),20)
ell((804,628,842,666),fill=(250,246,236,255),outline=INK,width=sc(5))
# spur on heel
line([(838,705),(878,720)],(150,150,160,255),7)
for ang in range(0,360,45):
    ex=888+20*math.cos(math.radians(ang)); ey=724+20*math.sin(math.radians(ang))
    line([(888,724),(ex,ey)],(190,195,205,255),6)
ell((878,714,898,734),fill=(220,225,232,255),outline=INK,width=sc(3))
# sweat + steam of stubbornness
ell((632,428,662,460),fill=(120,205,255,255),outline=(60,130,190,255),width=sc(3)); poly([(638,436),(647,408),(656,436)],fill=(120,205,255,255))
for cx,cy in [(850,380),(872,340)]:
    d.arc(box(cx-24,cy-24,cx+24,cy+24),start=300,end=140,fill=(160,150,140,200),width=sc(6))

# ---- lint tumbleweed between them ----
cx,cy=520,812
for r in (34,24,15):
    ell((cx-r,cy-r,cx+r,cy+r),outline=(196,170,130,255),width=sc(5))
for ang in range(0,360,30):
    ex=cx+40*math.cos(math.radians(ang)); ey=cy+40*math.sin(math.radians(ang))
    line([(cx,cy),(ex,ey)],(196,170,130,220),4)
line([(445,852),(600,852)],(120,60,50,160),5)
# tension ticks between eyes
for x,y in [(505,500),(545,478),(585,500)]:
    line([(x,y),(x+16,y-22)],(190,60,45,255),7)
# dust motes in light
import random
random.seed(7)
for _ in range(70):
    x=random.randint(240,800); y=random.randint(60,600); r=random.randint(2,5)
    ell((x-r,y-r,x+r,y+r),fill=(255,246,210,130))

# Downscale once at the end: supersampling is what keeps the ink
# outlines smooth; the seeded motes above make the PNG reproducible.
img = img.resize((1024,1024), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
out = "/output/entry.png"
img.save(out, optimize=True)
try: os.chmod(out, 0o644)
except OSError: pass
print(out, img.size, os.path.getsize(out))
