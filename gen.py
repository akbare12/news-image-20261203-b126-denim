#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W=H=1024
DENIM=(27,58,95); DENIM2=(38,79,124); YEL=(255,210,31); CREAM=(255,250,235)
INK=(18,18,22); RED=(198,32,39); NAVY=(16,42,78); TEAL=(0,128,128); ORG=(232,119,34)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s): return ImageFont.truetype(FD+n,s)
SER="DejaVuSerif-Bold.ttf"; SERI="DejaVuSerif.ttf"; SAN="DejaVuSans-Bold.ttf"; SANN="DejaVuSans.ttf"
img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)
def rect(x,y,w,h,c,oc=None,wd=1): d.rectangle([x,y,x+w-1,y+h-1],fill=c,outline=oc,width=wd)
def txt(x,y,s,f,c=INK,anchor="la"): d.text((x,y),s,font=f,fill=c,anchor=anchor)
def wrap(s,f,mw):
    words=s.split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if d.textlength(t,font=f)<=mw: cur=t
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    return lines
def para(x,y,s,f,mw,lh,c=INK,maxl=4):
    for i,ln in enumerate(wrap(s,f,mw)[:maxl]): txt(x,y+i*lh,ln,f,c)
    return y+min(len(wrap(s,f,mw)),maxl)*lh

# denim top strip with stitching
rect(0,0,W,26,DENIM)
for x in range(6,W,18): d.line([x,4,x+9,4],fill=YEL,width=2); d.line([x,21,x+9,21],fill=YEL,width=2)
txt(14,6,"THE WORLD IN ONE PAGE",F(SAN,13),YEL)
txt(1010,6,"41 STORIES  •  THURSDAY EDITION",F(SAN,13),(255,255,255),"ra")
# yellow masthead
rect(0,26,W,78,YEL)
txt(512,32,"THURSDAY 3 DECEMBER 2026",F(SER,47),INK,"ma")
txt(512,82,"World news summed up in one image — verified, dated, sourced",F(SANN,13),INK,"ma")
# number strip
rect(0,104,W,36,INK)
nums=[("5,366","Nepal dead"),("$84.72","oil after Hormuz claim"),("-14%","Bitcoin in a day"),("850","India seats"),("20,000+","Gaza tents flooded"),("02:21 UTC","Mackay quake"),("20:14 UTC","Clipper flyby")]
x=12
for v,l in nums:
    txt(x,108,v,F(SAN,17),YEL); w1=d.textlength(v,font=F(SAN,17))
    txt(x,127,l,F(SANN,9),(255,255,255)); x+=max(w1,d.textlength(l,font=F(SANN,9)))+22
    if x<W-8: d.line([x-11,110,x-11,134],fill=(120,120,120),width=1)

# scenes
def scene(n,x,y,w,h):
    sky=[(190,220,240),(210,235,220),(170,220,235),(235,225,200),(250,230,180),(225,225,235),(12,20,60),(255,220,170),(200,215,230),(255,235,200),(200,225,245),(220,235,225),(200,220,235)][n-1]
    rect(x,y,w,h,sky)
    cx,cy=x+w//2,y+h//2
    if n==1:
        rect(x+8,y+h-34,w-40,30,(120,120,130)); 
        for i in range(5): rect(x+14+i*18,y+h-26,11,14,(255,240,180))
        d.polygon([(x+w-18,y+6),(x+w-34,y+26),(x+w-8,y+24)],fill=RED)
        d.line([x+w-14,y+8,cx+10,cy],fill=RED,width=3)
        for i in range(4): d.ellipse([cx-6+i*13,y+8-i*2,cx+16+i*13,y+26-i*2],fill=(90,90,95))
    elif n==2:
        d.polygon([(x+4,y+h-6),(cx-18,y+8),(cx+22,y+h-6)],fill=(240,248,255),outline=NAVY)
        d.polygon([(cx+2,y+h-6),(x+w-24,y+16),(x+w-2,y+h-6)],fill=(170,200,220),outline=NAVY)
        rect(x,y+h-16,w,16,(60,140,210))
        d.polygon([(x+w-42,y+h-16),(x+w-28,y+h-34),(x+w-14,y+h-16)],fill=ORG)
    elif n==3:
        rect(x,y+h-18,w,18,(35,120,180))
        for i in range(6): d.arc([x+6+i*22,y+h-24,x+26+i*22,y+h-8],0,180,fill=(255,255,255),width=2)
        rect(x+14,cy-4,w-52,16,RED); rect(x+w-52,cy-16,24,14,(240,240,240))
        d.ellipse([x+w-34,y+h-30,x+w-16,y+h-12],fill=INK)
        for a in range(0,360,60):
            import math; d.line([x+w-25,y+h-21,x+w-25+13*math.cos(math.radians(a)),y+h-21+13*math.sin(math.radians(a))],fill=INK,width=3)
    elif n==4:
        rect(x+6,cy-8,w-12,20,(45,70,45)); rect(x+6,cy-16,34,10,(30,50,30))
        for i in range(max(2,(w-24)//20)): rect(x+14+i*20,cy-4,12,9,YEL)
        d.line([x,y+h-8,x+w,y+h-8],fill=INK,width=3)
        for i in range(max(2,w//18)): d.line([x+8+i*18,y+h-12,x+8+i*18,y+h-4],fill=INK,width=2)
    elif n==5:
        d.ellipse([x+6,y+8,x+40,y+h-8],fill=(247,147,26),outline=INK)
        txt(x+23,cy,"B",F(SAN,22),(255,255,255),"mm")
        pts=[(x+44,y+10),(x+w-24,y+18),(x+w-16,y+34),(x+w-6,y+h-10)]
        d.line(pts,fill=RED,width=4); d.polygon([(x+w-8,y+h-10),(x+w-20,y+h-12),(x+w-12,y+h-22)],fill=RED)
    elif n==6:
        d.polygon([(x+8,y+18),(cx,y+4),(x+w-8,y+18)],fill=NAVY)
        for i in range(4): rect(x+12+i*((w-24)//4),y+20,7,h-30,(245,245,240))
        rect(x+8,y+h-12,w-16,6,NAVY)
        d.line([x+w-34,y+h-28,x+w-16,y+h-14],fill=(120,70,30),width=5); rect(x+w-42,y+h-36,18,9,(120,70,30))
    elif n==7:
        d.ellipse([x+w-52,y+8,x+w-8,y+h-8],fill=(70,140,220),outline=(255,255,255))
        d.arc([x+6,y+4,x+w-20,y+h+16],200,340,fill=YEL,width=3)
        rect(cx-18,cy-6,30,12,(230,230,230)); rect(cx-42,cy-12,20,22,(80,120,220)); rect(cx+14,cy-12,20,22,(80,120,220))
    elif n==8:
        d.ellipse([x+10,y+6,x+48,y+40],fill=(255,170,0),outline=ORG)
        for r in range(3):
            pts=[(x+6+i*10,y+h-24+r*8+ (4 if i%2 else -4)) for i in range(w//10)]
            d.line(pts,fill=(30,110,190),width=3)
    elif n==9:
        rect(x,y+h-14,w,14,(110,160,200))
        for i in range(4):
            tx=x+8+i*((w-16)//4); d.polygon([(tx,y+h-14),(tx+16,y+14),(tx+32,y+h-14)],fill=(245,240,225),outline=NAVY)
    elif n==10:
        d.pieslice([cx-30,y+6,cx+30,y+52],180,360,fill=(200,120,60),outline=INK)
        rect(x+14,cy+8,w-28,h//2-12,(235,215,190))
        for i in range(4): rect(x+16+i*((w-32)//4),cy+14,6,h//2-20,NAVY)
        d.line([cx,y+4,cx,y+16],fill=INK,width=3)
    elif n==11:
        d.pieslice([x+8,y+2,x+w-8,y+h+8],180,360,fill=RED,outline=INK)
        d.line([cx,y+6,cx,y+h-12],fill=INK,width=3); d.arc([cx,y+h-24,cx+18,y+h-4],0,180,fill=INK,width=3)
        d.ellipse([cx-34,cy+2,cx-6,cy+22],fill=(120,190,120))
    elif n==12:
        d.polygon([(cx,y+4),(x+w-24,y+12),(x+w-28,y+h-16),(cx,y+h-4),(x+28,y+h-16),(x+24,y+12)],fill=NAVY,outline=YEL)
        d.arc([cx-13,cy-16,cx+13,cy+8],180,360,fill=YEL,width=5); rect(cx-15,cy-2,30,22,YEL)
        d.ellipse([cx-4,cy+4,cx+4,cy+12],fill=INK)
    else:
        rect(x,y+h-16,w,16,(35,110,170)); rect(x+12,cy,w-34,14,(90,100,110))
        d.polygon([(x+w-22,cy),(x+w-4,cy+7),(x+w-22,cy+14)],fill=(90,100,110))
        rect(cx-8,cy-18,18,18,(220,220,220)); d.line([x+w-38,y+10,x+w-38,y+h-24],fill=INK,width=3)
        d.arc([x+w-50,y+h-36,x+w-26,y+h-12],20,160,fill=INK,width=3)

leads=[
(1,"UKRAINE · WAR","KYIV MALL HIT: 4 DEAD","Russian missile struck Obolon mall roof Thursday. Wednesday barrage killed 25, hit German embassy + National Opera, 90+ hurt.","WHY IT MATTERS: Kyiv civilians and diplomats hit again.","BBC · Reuters","CONFIRMED"),
(2,"NEPAL · DISASTER","NEPAL TOLL: 5,366 DEAD","3,915 missing declared dead. August glacial flood: 1,370 still missing, 33,000 affected, $4.77bn to rebuild.","WHY IT MATTERS: Himalayan flood risk is now a national scar.","Reuters · AP","OFFICIAL"),
(3,"IRAN · ENERGY","HORMUZ TANKER CLAIM","CLAIM: tanker hit a sea mine; IRGC claims mines laid. US denies any hit, main lane clear. Oil -2.6% to $84.72.","WHY IT MATTERS: a disputed mine can move world oil.","Reuters","CLAIM"),
]
ly=146; lw=(W-24-16)//3
for i,(n,k,hl,body,why,src,badge) in enumerate(leads):
    x=12+i*(lw+8); rect(x,ly,lw,178,(255,255,255),DENIM,2)
    scene(n,x+2,ly+2,lw-4,58)
    d.ellipse([x+6,ly+6,x+30,ly+30],fill=RED); txt(x+18,ly+18,str(n),F(SAN,14),(255,255,255),"mm")
    txt(x+8,ly+64,k,F(SAN,10),RED)
    txt(x+8,ly+76,hl,F(SER,19),INK)
    para(x+8,ly+100,body,F(SANN,11),lw-16,13,INK,3)
    para(x+8,ly+140,why,F(SAN,10),lw-16,12,NAVY,2)
    txt(x+8,ly+164,src,F(SANN,9),(90,90,90))
    bw=d.textlength(badge,font=F(SAN,9))+10; rect(x+lw-bw-6,ly+160,bw,14,RED if badge=="CLAIM" else DENIM)
    txt(x+lw-bw/2-6,ly+167,badge,F(SAN,9),(255,255,255),"mm")

cards=[
(4,"CHINA · NORTH KOREA","Kim leaves China by train","Rare visit ends; tea with Xi in Tianjin, armoured train home.","Yonhap · Reuters","REPORTED"),
(5,"MARKETS · CRYPTO","Bitcoin -14%; crypto <$2tn","NSA warns AI + quantum could break today's encryption.","Reuters · BBC","CONFIRMED"),
(6,"SOUTH KOREA · COURTS","Kim Keon Hee: 5 yrs upheld","Supreme Court confirms Thursday; 9 years in total.","Reuters · AP","CONFIRMED"),
(7,"SPACE · SCIENCE","Clipper past Earth 20:14 UTC","~3,200 km over Atlantic W. of Africa, speed for Jupiter.","NASA JPL · BBC Sky","TODAY"),
(8,"GLOBAL · CLIMATE","Strongest El Niño since 1950","WMO: under way to March; heat + flood risk worldwide.","Reuters · UN","OFFICIAL"),
(9,"GAZA · AID","Storm floods 20,000+ tents","4,902 families, 67 sites; 5 children drowned; 1.4m in tents.","UN OCHA · CARE","REPORTED"),
(10,"INDIA · POLITICS","India: 850-seat delimitation","Passed 177-65; 33% women's quota for 2029.","Hindu BL · ANI","CONFIRMED"),
(11,"EUROPE · DEFENCE","Denmark joins French umbrella","Nuclear pact signed in Paris; no French arms in Denmark.","Reuters · Élysée","OFFICIAL"),
(12,"BRITAIN · CYBER","UK bans ransomware payments","Hospitals + schools must not pay; report attacks in 72h.","Reuters · BBC","OFFICIAL"),
(13,"SAUDI ARABIA · SYRIA","Syrian navy chief dies in Saudi","Training accident, joint probe; sources blame Houthi, 4 hurt.","AP · Reuters","REPORTED"),
]
my=330; leftw=656; cw=(leftw-8)//2; ch=79
for i,(n,k,hl,body,src,badge) in enumerate(cards):
    col=i%2; row=i//2; x=12+col*(cw+8); y=my+row*(ch+4)
    rect(x,y,cw,ch,(255,255,255),(190,180,160),1)
    scene(n,x+2,y+2,72,ch-4)
    d.ellipse([x+4,y+4,x+24,y+24],fill=DENIM); txt(x+14,y+14,str(n),F(SAN,11),(255,255,255),"mm")
    tx=x+80; tw=cw-86
    txt(tx,y+4,k,F(SAN,8),RED)
    yy=para(tx,y+15,hl,F(SER,13),tw,15,INK,2)
    yy=para(tx,yy+1,body,F(SANN,10),tw,12,(40,40,45),2)
    txt(tx,y+ch-13,src,F(SANN,8),(100,100,100))
    bw=d.textlength(badge,font=F(SAN,7))+8; rect(x+cw-bw-4,y+ch-14,bw,11,RED if badge=="CLAIM" else DENIM)
    txt(x+cw-bw/2-4,y+ch-8,badge,F(SAN,7),(255,255,255),"mm")

# map right-middle dot matrix
mx,my2,mw,mh=676,330,336,411
rect(mx,my2,mw,mh,(18,48,86),DENIM,2)
txt(mx+10,my2+7,"WHERE IT HAPPENED  1-13",F(SAN,13),YEL)
txt(mx+10,my2+25,"dot-matrix world · pins at story locations",F(SANN,9),(210,225,245))
polys=[
[(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,62),(-78,58),(-65,50),(-60,46),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,21),(-87,21),(-86,16),(-83,9),(-79,9),(-83,15),(-90,14),(-95,16),(-102,18),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,55),(-150,60),(-165,60)],
[(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-65,-45),(-68,-50),(-68,-55),(-71,-54),(-74,-50),(-74,-40),(-72,-30),(-70,-20),(-75,-15),(-79,-8),(-80,-4),(-77,4)],
[(-10,36),(-9,43),(-2,49),(0,51),(5,58),(10,57),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(80,73),(100,77),(120,73),(140,72),(160,70),(178,66),(178,62),(162,60),(156,52),(142,50),(140,40),(135,35),(129,33),(122,31),(120,25),(110,20),(108,12),(104,6),(100,8),(98,16),(92,16),(89,22),(86,20),(80,13),(77,8),(72,20),(66,25),(61,25),(57,27),(52,29),(48,30),(50,26),(55,24),(59,22),(55,17),(48,14),(43,12),(39,20),(35,28),(36,36),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(8,44),(3,43),(-2,37)],
[(-17,15),(-16,21),(-10,31),(-6,35),(10,37),(11,34),(20,32),(30,31),(32,31),(35,28),(38,22),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-10),(40,-18),(36,-22),(33,-27),(28,-33),(20,-35),(17,-32),(14,-22),(12,-18),(13,-10),(9,-1),(9,4),(-8,4),(-13,8)],
[(113,-22),(122,-17),(132,-11),(142,-11),(146,-19),(153,-27),(150,-37),(140,-38),(130,-32),(118,-35),(114,-28)],
[(-22,70),(-14,66),(-18,63),(-22,64)],
[(130,31),(133,34),(137,35),(140,36),(141,40),(142,44),(140,42),(139,38),(135,34),(131,33)],
]
def inside(lon,lat,poly):
    c=False; j=len(poly)-1
    for i in range(len(poly)):
        xi,yi=poly[i]; xj,yj=poly[j]
        if ((yi>lat)!=(yj>lat)) and (lon < (xj-xi)*(lat-yi)/(yj-yi)+xi): c=not c
        j=i
    return c
gx,gy,gw,gh=mx+8,my2+46,mw-16,mh-58
for row in range(42):
    lat=78-row*(132/41)
    for col in range(64):
        lon=-180+col*(360/63)
        if any(inside(lon,lat,p) for p in polys):
            px=gx+col*(gw/63); py=gy+row*(gh/41)
            d.ellipse([px-2,py-2,px+2,py+2],fill=(150,205,240))
pins=[(1,30,50),(2,85,28),(3,56,26),(4,117,39),(5,-74,40),(6,127,37),(7,-22,8),(8,-150,-2),(9,34,31),(10,78,21),(11,10,56),(12,-2,53),(13,42,19)]
for n,lon,lat in pins:
    px=gx+(lon+180)/360*gw; py=gy+(78-lat)/132*gh
    d.ellipse([px-8,py-8,px+8,py+8],fill=RED,outline=(255,255,255),width=1)
    txt(px,py,str(n),F(SAN,9),(255,255,255),"mm")
txt(mx+10,my2+mh-18,"5 markets=NYC · 7 Clipper=Atlantic · 8 El Niño=Pacific",F(SANN,8),(210,225,245))

# ALSO bottom two columns
ay=749
txt(12,ay,"ALSO TODAY  14-41",F(SAN,15),DENIM)
d.line([12,ay+20,668,ay+20],fill=YEL,width=4)
also=[
"14 El Salvador forces move on gangs — France 24","15 Pope condemns West Bank church arson — AP",
"16 Nvidia's Huang questioned by Senate on AI chips — AP","17 Gaza force named: Morocco, Kosovo, Albania join — Reuters",
"18 Vatican report blames Church on abuse victims — Reuters","19 Yamal out until 2027, hamstring — Reuters",
"20 Nobel peace chair removed, first in 125 years — BBC","21 Sudan: 19m acutely hungry, UN warns — UN",
"22 Japan rejects China East China Sea claim — SCMP","23 Eisenkot coalition talks snag on two rabbis — AP",
"24 Brent settles at $95.53 — Markets","25 Sri Lanka flood toll 355 — Wires",
"26 Chess: Gukesh-Sindarov 4.5-2.5 — Chess Wires","27 Fort Hood execution path cleared — AP",
"28 Mackay M5.3 quake, Queensland, 02:21 UTC — 9 News","29 Haaland 100th home City goal; Leeds 2-0, Arsenal 1-1 — Reuters",
"30 Doncic triple-double 45, Lakers win 129-123 — FLM","31 Hyland 0.6s buzzer-beater, Wolves rally 24 — FLM",
"32 Snooker: Trump 6-2 O'Connor; Wu 6-5 Ding — Sportradar","33 Knight Riders chase 155, beat Giants by 4 wkts — Sportradar",
"34 Dow +322, seventh straight rise — Reuters","35 Gold +1.6% to $3,662/oz — Reuters",
"36 Sensex -263, third session, before RBI — Hindu BL","37 Safran buys Theon control for €3.9bn — Reuters",
"38 Hershey buys BUILT Brands $2.8bn — Reuters","39 Tech Mahindra puts Gemini AI on 50,000 staff — PRN",
"40 Brain-protein ageing + APOE study — Mayo · Neuron","41 Colorado snow warning 5-10in, I-25 — NWS",
]
colw=326
for i,s in enumerate(also):
    col=i//14; row=i%14; x=12+col*(colw+8); y=ay+26+row*16
    # shrink font if needed
    fs=10
    while d.textlength(s,font=F(SANN,fs))>colw and fs>7: fs-=1
    txt(x,y,s,F(SANN,fs),INK)

# DATE CHECK red right-bottom
dx,dy,dw,dh=676,749,336,240
rect(dx,dy,dw,dh,(255,240,240),RED,3)
rect(dx,dy,dw,30,RED); txt(dx+10,dy+6,"✕ DATE CHECK — NOT 3 DEC",F(SAN,14),(255,255,255))
checks=["Mauritania migrant boat sank 30 Nov; toll 1-2 Dec","Copernicus Nov heat record +2.05°C — 2 Dec","Spotify Wrapped / Bad Bunny — 2 Dec","Warren Buffett dies aged 96 — 1 Dec","Michael Caine dies aged 93 — 1 Dec","Kim Jong Un arrived Beijing — 1 Dec (left 3 Dec)","FAO food-price report — 2 Dec"]
y=dy+40
for s in checks:
    txt(dx+10,y,"✕",F(SAN,11),RED)
    y=para(dx+28,y,s,F(SANN,11),dw-38,13,INK,2)+5
txt(dx+10,dy+dh-24,"Left out on purpose: wrong date.",F(SAN,10),RED)

rect(0,1000,W,24,DENIM)
for x in range(6,W,18): d.line([x,1004,x+9,1004],fill=YEL,width=2)
txt(12,1005,"Sources on every card · Timeline: only 02:21 UTC Mackay + 20:14 UTC Clipper are exact times",F(SANN,10),(255,255,255))
txt(1012,1005,"41 stories",F(SAN,10),YEL,"ra")
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out,optimize=True)
print(out, os.path.getsize(out))
