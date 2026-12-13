from PIL import Image, ImageDraw, ImageFont
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = (0, 158, 73); Y = (255, 204, 0); W = (255, 255, 255); D = (25, 40, 30); DG = (10, 60, 35)
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
N = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
f = lambda p, s: ImageFont.truetype(p, s)
logo = Image.open(os.path.join(R, "posts/e1_objecoes.jpg")).crop((60, 60, 330, 160))
FOOT = "Aline Sena · Licenciada Autorizada iGreen Energy · ID 83993"

def wrap(d, text, font, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split():
            t = (line + " " + w).strip()
            if d.textlength(t, font=font) <= maxw: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def txt(d, x, y, text, font, fill, maxw=940, gap=1.18):
    for l in wrap(d, text, font, maxw):
        d.text((x, y), l, font=font, fill=fill); y += int(font.size * gap)
    return y

def box(d, y, text, font, bg, fg, x=70, w=940, pad=36, bold_first=None):
    lines = []
    if bold_first:
        lines += [(l, bold_first) for l in wrap(d, text[0], bold_first, w - 2 * pad)]
        lines += [(l, font) for l in wrap(d, text[1], font, w - 2 * pad)]
    else:
        lines = [(l, font) for l in wrap(d, text, font, w - 2 * pad)]
    h = sum(int(fn.size * 1.25) for _, fn in lines) + 2 * pad - 8
    d.rounded_rectangle((x, y, x + w, y + h), 32, fill=bg)
    yy = y + pad - 4
    for l, fn in lines:
        d.text((x + pad, yy), l, font=fn, fill=fg); yy += int(fn.size * 1.25)
    return y + h

def base(n=None, total=8, size=(1080, 1350)):
    im = Image.new("RGB", size, G); im.paste(logo, (60, 60 if size[1] == 1350 else 70))
    d = ImageDraw.Draw(im)
    if n: d.text((1010, 112), f"{n}/{total}", font=f(B, 26), fill=W, anchor="ra")
    d.text((70, size[1] - 70), FOOT, font=f(N, 24 if size[1] == 1350 else 25), fill=W)
    return im, d

def bullets(d, y, items, font=None, maxw=860):
    font = font or f(N, 36)
    for it in items:
        d.ellipse((75, y + 8, 105, y + 38), fill=Y)
        y = txt(d, 130, y, it, font, W, maxw) + 18
    return y


out = []
# 1 capa
im, d = base()
d.text((70, 240), "CEIA DE FIM DE ANO", font=f(B, 42), fill=Y)
y = txt(d, 70, 320, "Ceia sem susto na conta de luz", f(B, 92), W, gap=1.12)
box(d, y + 40, ("5 cuidados na cozinha", "que você faz enquanto prepara a ceia, sem gastar nada."), f(N, 32), Y, D, bold_first=f(B, 38))
d.text((70, 1180), "Salve e arraste", font=f(B, 84), fill=W)
d.text((1010, 1218), "→", font=f(B, 84), fill=Y, anchor="rm")
out.append(im)
# 2 problema
im, d = base(2)
d.text((70, 240), "O PROBLEMA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Casa cheia, forno ligado, geladeira lotada.", f(B, 62), W)
y = txt(d, 70, y + 30, "E a conta de dezembro só chega em janeiro, quando a festa já passou.", f(N, 38), W)
y = box(d, y + 40, ("A conta que ninguém te ensinou:", "watts × horas de uso no mês ÷ 1.000 = kWh por mês."), f(N, 34), Y, D, bold_first=f(B, 36))
txt(d, 70, y + 30, "Com ela você descobre quanto cada aparelho da ceia pesa.", f(N, 34), W)
out.append(im)
# 3 geladeira
im, d = base(3)
d.text((70, 240), "CUIDADO 1 · GELADEIRA LOTADA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Comida quente não vai direto para a geladeira", f(B, 60), W)
y = bullets(d, y + 30, ["Espere a comida esfriar antes de guardar", "Decida o que vai pegar antes de abrir a porta", "Deixe a geladeira afastada da parede"])
box(d, y + 10, ("Teste do papel:", "feche a porta sobre uma folha. Saiu fácil? A borracha não veda e o motor trabalha mais."), f(N, 32), Y, D, bold_first=f(B, 34))
out.append(im)
# 4 micro-ondas
im, d = base(4)
d.text((70, 240), "CUIDADO 2 · ESQUENTAR AS SOBRAS", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Faça a conta do micro-ondas", f(B, 64), W)
y = txt(d, 70, y + 30, "20 minutos por dia × 30 dias = 10 horas no mês.", f(N, 38), W)
y = box(d, y + 40, "1.200 W × 10 h ÷ 1.000 = 12 kWh por mês", f(B, 50), Y, D)
txt(d, 70, y + 40, "Em reais: multiplique pelo preço do kWh que aparece na SUA conta.", f(N, 36), W)
out.append(im)
# 5 forno e air fryer
im, d = base(5)
d.text((70, 240), "CUIDADO 3 · FORNO E AIR FRYER", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Ache os watts e faça a conta você", f(B, 64), W)
y = txt(d, 70, y + 24, "Os watts estão na plaqueta, na caixa ou no manual.", f(N, 36), W)
y = box(d, y + 30, "___ W × ___ h ÷ 1.000 = ___ kWh", f(B, 44), W, D)
y = bullets(d, y + 40, ["Não abra a porta do forno toda hora", "Asse mais de um prato na mesma fornada"])
out.append(im)
# 6 ar
im, d = base(6)
d.text((70, 240), "CUIDADO 4 E 5 · CASA CHEIA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Ar em 23°, porta fechada e filtro limpo", f(B, 64), W)
y = txt(d, 70, y + 30, "Com a família toda em casa, o ar trabalha mais. Um de 12.000 BTU convencional, 8 horas por noite:", f(N, 36), W)
y = box(d, y + 40, "1.200 W × 240 h ÷ 1.000 ≈ 290 kWh por mês", f(B, 46), Y, D)
txt(d, 70, y + 36, "23° é a temperatura recomendada para conforto e economia.", f(N, 34), W)
out.append(im)
# 7 ponte
im, d = base(7)
d.text((70, 240), "NÃO QUER CONTROLAR NADA NA CEIA?", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Dá para pagar menos sem desligar nada", f(B, 64), W)
y = txt(d, 70, y + 30, "A energia de fazendas solares vira crédito na sua conta. É como a portabilidade do celular, só que da conta de luz.", f(N, 36), W)
y = bullets(d, y + 30, ["Sem obra, sem instalação, sem taxa de adesão", "100% online · Na Bahia, 10% de desconto"])
box(d, y + 10, "A partir de 150 kWh por mês. Não entram Tarifa Social, Tarifa Branca e quem já tem placa solar.", f(N, 30), W, D)
out.append(im)
# 8 CTA
im, d = base(8)
d.text((70, 240), "SALVE PARA A CEIA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Quer saber quanto a sua conta pode economizar?", f(B, 60), W)
y = box(d, y + 50, "Comente ECONOMIA", f(B, 76), Y, D, pad=44)
y = txt(d, 70, y + 36, "Eu te mando o link do simulador no Direct.", f(N, 38), W)
txt(d, 70, y + 50, "Lei 14.300/2022 · mais de 600 mil clientes", f(B, 32), Y)
out.append(im)
for i, im in enumerate(out, 1):
    im.save(os.path.join(R, f"posts/c31_ceia_{i:02d}.jpg"), quality=92)

def story(with_poll):
    im, d = base(size=(1080, 1920))
    y = txt(d, 70, 270, "A ceia aí é em casa?", f(B, 84), Y, gap=1.18)
    txt(d, 70, y + 30, "Casa cheia, forno e geladeira trabalhando dobrado.", f(N, 40), W)
    if with_poll:
        d.rounded_rectangle((120, 700, 960, 1120), 40, fill=W)
        d.rounded_rectangle((170, 760, 910, 900), 28, fill=(230, 245, 236))
        d.text((540, 830), "É sim", font=f(B, 48), fill=G, anchor="mm")
        d.rounded_rectangle((170, 930, 910, 1070), 28, fill=(230, 245, 236))
        d.text((540, 1000), "Vou pra casa de alguém", font=f(B, 44), fill=G, anchor="mm")
    txt(d, 70, 1280, "Os 5 cuidados para a ceia não pesar na conta estão no post de hoje.", f(B, 44), Y)
    box(d, 1560, "Comente ECONOMIA no carrossel de hoje", f(B, 50), W, DG, pad=40)
    return im
story(True).save(os.path.join(R, "stories/s_2026-12-13_ceia.jpg"), quality=92)
story(False).save(os.path.join(R, "stories/s_2026-12-13_ceia_ENQUETE_app.jpg"), quality=92)
