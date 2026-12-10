from PIL import Image, ImageDraw, ImageFont
import os, math
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=(0,158,73); Y=(255,204,0); W=(255,255,255); D=(25,40,30); DG=(0,120,55)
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
def fan(im,cx,cy,r,base):
    S=3; L=Image.new("RGBA",(im.width*S,im.height*S),(0,0,0,0)); d=ImageDraw.Draw(L)
    c=lambda *a:tuple(int(v*S) for v in a)
    d.rounded_rectangle(c(cx-11,cy,cx+11,base),S*8,fill=(225,232,228))
    d.rounded_rectangle(c(cx-95,base-22,cx+95,base+8),S*15,fill=W)
    d.ellipse(c(cx-r,cy-r,cx+r,cy+r),fill=DG,outline=W,width=12*S)
    for k in range(3):
        a=math.radians(k*120-75); bx,by=cx+math.cos(a)*r*.46,cy+math.sin(a)*r*.46
        pts=[]
        for t in range(60):
            u=2*math.pi*t/60; ex=math.cos(u)*r*.40; ey=math.sin(u)*r*.23
            pts.append(c(bx+ex*math.cos(a)-ey*math.sin(a),by+ex*math.sin(a)+ey*math.cos(a)))
        d.polygon(pts,fill=Y)
    d.ellipse(c(cx-r*.16,cy-r*.16,cx+r*.16,cy+r*.16),fill=W)
    L=L.resize(im.size,Image.LANCZOS); im.paste(L,(0,0),L)
def start(h,ly):
    im=Image.new("RGB",(1080,h),G); im.paste(logo,(60,ly)); return im,ImageDraw.Draw(im)
# post
im,d=start(1350,60)
d.text((70,195),"O ventilador no quarto vazio:",font=B(48),fill=Y)
lines(d,70,275,["“Tô aqui,","refrescando","ninguém.”"],B(112),W,1.12)
fan(im,290,850,165,1050); d=ImageDraw.Draw(im)
for k,yy in enumerate((800,850,900)):
    pts=[(490+x,yy+10*math.sin(x/22+k)) for x in range(0,130)]
    d.line(pts,fill=W,width=6)
d.rounded_rectangle((665,745,990,1050),24,outline=W,width=8)
d.text((827,868),"?",font=B(150),fill=Y,anchor="mm")
d.text((827,995),"cadê todo mundo",font=B(29),fill=W,anchor="mm")
d.rounded_rectangle((60,1085,1020,1225),28,fill=Y)
d.text((95,1102),"A dica: saiu do quarto, desligou.",font=B(41),fill=D)
d.text((95,1163),"Vento refresca gente. Quarto vazio só gasta kWh.",font=N(32),fill=D)
d.text((70,1245),"Siga para não rasgar dinheiro na conta de luz",font=B(34),fill=W)
d.text((70,1300),FOOT,font=N(26),fill=W)
im.save(os.path.join(R,"posts/e10_ventilador.jpg"),quality=93)
# stories
for app in (0,1):
    im,d=start(1920,180)
    lines(d,70,320,["Quem aí sai do","quarto e deixa o","ventilador ligado?"],B(80),Y)
    if not app:
        for yy,t in ((760,"Eu, confesso"),(950,"Nunca")):
            d.rounded_rectangle((140,yy,940,yy+150),75,fill=W)
            d.text((540,yy+75),t,font=B(58),fill=G,anchor="mm")
    lines(d,70,1260,["O vento só refresca quem está","no quarto. Saiu? Desligue."],B(46),W,1.3)
    d.rounded_rectangle((70,1440,1010,1600),30,fill=Y)
    lines(d,110,1463,["Siga para não rasgar","dinheiro na conta de luz"],B(46),D,1.25)
    d.text((70,1640),FOOT,font=N(26),fill=W)
    im.save(os.path.join(R,"stories/s_2026-12-10_ventilador%s.jpg"%("_ENQUETE_app" if app else "")),quality=93)
