from PIL import Image, ImageDraw, ImageFont
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G=(0,158,73); Y=(255,204,0); W=(255,255,255); D=(25,40,30)
P="/usr/share/fonts/truetype/dejavu/DejaVuSans"
B=lambda s: ImageFont.truetype(P+"-Bold.ttf",s)
N=lambda s: ImageFont.truetype(P+".ttf",s)
logo=Image.open(os.path.join(R,"posts/e1_objecoes.jpg")).crop((60,60,330,160))
FOOT="Aline Sena · Licenciada Autorizada iGreen Energy · ID 83993"
def lines(d,x,y,ls,font,fill,gap=1.2,maxx=1010):
    for l in ls:
        assert x+d.textlength(l,font=font)<=maxx,l
        d.text((x,y),l,font=font,fill=fill); y+=int(font.size*gap)
    return y
im=Image.new("RGB",(1080,1920),G); im.paste(logo,(60,50)); d=ImageDraw.Draw(im)
# balão do cliente
d.rounded_rectangle((70,230,1010,420),40,fill=W)
d.polygon([(170,415),(240,415),(150,490)],fill=W)
d.text((540,325),"“Faz um descontinho?”",font=B(62),fill=G,anchor="mm")
d.text((70,520),"Todo lojista ouve isso em dezembro.",font=N(42),fill=W)
y=lines(d,70,600,["DESCONTO","DE VERDADE"],B(118),Y,1.1)
lines(d,70,y+5,["é na conta de luz da loja."],B(56),W)
d.rounded_rectangle((70,970,1010,1200),36,fill=W)
lines(d,110,1000,["Loja cheia, ar e freezer","trabalhando o dia inteiro?"],B(48),D,1.25,970)
d.text((110,1130),"Dá para pagar menos sem desligar nada.",font=N(38),fill=G)
by=1260
for t in ("Crédito solar na conta da empresa","Sem obra · sem taxa de adesão","Na Bahia, 10% de desconto","Até 14% acima de 1.000 kWh"):
    d.ellipse((80,by+8,120,by+48),fill=Y)
    assert 140+d.textlength(t,font=N(46))<=1010,t
    d.text((140,by),t,font=N(46),fill=W); by+=78
d.rounded_rectangle((70,1590,1010,1790),40,fill=W)
d.text((540,1660),"Comente NEGÓCIO",font=B(78),fill=G,anchor="mm")
d.text((540,1742),"no Reels de hoje do perfil",font=N(42),fill=G,anchor="mm")
d.text((540,1860),FOOT,font=N(29),fill=W,anchor="mm")
im.save(os.path.join(R,"stories/s_2026-12-11_descontinho.jpg"),quality=93)
