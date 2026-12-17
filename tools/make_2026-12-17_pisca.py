from PIL import Image, ImageDraw, ImageFont
import os, math
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=(0,158,73); Y=(255,204,0); W=(255,255,255); D=(25,40,30); DG=(0,110,50)
P="/usr/share/fonts/truetype/dejavu/DejaVuSans"
B=lambda s: ImageFont.truetype(P+"-Bold.ttf",s)
N=lambda s: ImageFont.truetype(P+".ttf",s)
logo=Image.open(os.path.join(R,"posts/e1_objecoes.jpg")).crop((60,60,330,160))
FOOT="Aline Sena · Licenciada Autorizada iGreen Energy · ID 83993"
def lines(d,x,y,ls,font,fill,gap=1.2):
    for l in ls:
        assert x+d.textlength(l,font=font)<=1020,l
        d.text((x,y),l,font=font,fill=fill); y+=int(font.size*gap)
    return y
def lights(im,x0,x1,ybase,amp,n):
    S=3; L=Image.new("RGBA",(im.width*S,im.height*S),(0,0,0,0)); d=ImageDraw.Draw(L)
    f=lambda x: ybase+amp*math.sin((x-x0)/(x1-x0)*2*math.pi)
    d.line([(x*S,f(x)*S) for x in range(x0,x1+1,4)],fill=W,width=5*S)
    for i in range(n):
        x=x0+(x1-x0)*(i+.5)/n; y=f(x)
        on=i%2==0; col=Y if on else (230,245,235)
        if on:
            d.ellipse(((x-34)*S,(y+8)*S,(x+34)*S,(y+76)*S),fill=(255,230,90,90))
        d.rounded_rectangle(((x-10)*S,(y-4)*S,(x+10)*S,(y+16)*S),3*S,fill=DG)
        d.ellipse(((x-17)*S,(y+12)*S,(x+17)*S,(y+60)*S),fill=col)
    L=L.resize(im.size,Image.LANCZOS); im.paste(L,(0,0),L)
def start(h,ly):
    im=Image.new("RGB",(1080,h),G); im.paste(logo,(60,ly)); return im,ImageDraw.Draw(im)
# post
im,d=start(1350,60)
d.text((70,195),"O pisca-pisca às 4 da manhã:",font=B(50),fill=Y)
lines(d,70,280,["“A festa","continua!”"],B(126),W,1.1)
# clock
d.ellipse((700,560,960,820),fill=W); d.ellipse((714,574,946,806),outline=DG,width=6)
d.text((830,690),"4:00",font=B(70),fill=DG,anchor="mm")
d.text((830,850),"todo mundo dormindo",font=B(30),fill=W,anchor="mm")
# moon
d.ellipse((90,560,230,700),fill=W); d.ellipse((130,540,270,680),fill=G)
for sx,sy in ((330,600),(420,700),(560,580)):
    d.regular_polygon((sx,sy,14),4,fill=Y)
lights(im,60,1020,950,40,9); d=ImageDraw.Draw(im)
d.rounded_rectangle((60,1080,1020,1225),28,fill=Y)
d.text((95,1097),"A dica: timer na tomada e apagar ao dormir.",font=B(35),fill=D)
d.text((95,1160),"Ex.: 10 W × 6 h × 30 dias ÷ 1.000 = 1,8 kWh/mês",font=N(32),fill=D)
d.text((70,1245),"Siga para não rasgar dinheiro na conta de luz",font=B(34),fill=W)
d.text((70,1300),FOOT,font=N(26),fill=W)
im.save(os.path.join(R,"posts/e11_pisca.jpg"),quality=93)
# stories
for app in (0,1):
    im,d=start(1920,180)
    d.text((70,320),"QUIZ",font=B(56),fill=W)
    lines(d,70,410,["Pisca-pisca de 10 W,","6 horas por dia:","quanto gasta no mês?"],B(76),Y)
    if not app:
        for yy,t in ((730,"1,8 kWh  ✓"),(890,"18 kWh"),(1050,"180 kWh")):
            d.rounded_rectangle((140,yy,940,yy+130),65,fill=W)
            d.text((540,yy+65),t,font=B(56),fill=G,anchor="mm")
    lines(d,70,1240,["10 W × 180 h ÷ 1.000 = 1,8 kWh.","Some todos os enfeites e use timer."],B(44),W,1.3)
    d.rounded_rectangle((70,1440,1010,1600),30,fill=Y)
    lines(d,110,1463,["Siga para não rasgar","dinheiro na conta de luz"],B(46),D,1.25)
    d.text((70,1640),FOOT,font=N(26),fill=W)
    im.save(os.path.join(R,"stories/s_2026-12-17_pisca%s.jpg"%("_QUIZ_app" if app else "")),quality=93)
