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
d.text((70, 240), "CASA DE VERANEIO NA ORLA", font=f(B, 42), fill=Y)
y = txt(d, 70, 320, "Casa de praia fechada ainda gera conta de luz", f(B, 82), W, gap=1.15)
box(d, y + 40, ("Ninguém em casa e a conta chegando?", "Veja por que e 3 jeitos de pagar menos."), f(N, 30), Y, D, bold_first=f(B, 34))
d.text((70, 1180), "Salve e arraste", font=f(B, 84), fill=W)
d.text((1010, 1218), "→", font=f(B, 84), fill=Y, anchor="rm")
out.append(im)
# 2 problema
im, d = base(2)
d.text((70, 240), "O PROBLEMA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Casa vazia não quer dizer conta zerada.", f(B, 64), W)
y = txt(d, 70, y + 30, "Toda conta tem a taxa mínima da distribuidora, o custo de disponibilidade. Você paga mesmo sem gastar:", f(N, 36), W)
y = bullets(d, y + 30, ["Monofásico: 30 kWh", "Bifásico: 50 kWh", "Trifásico: 100 kWh"])
box(d, y + 20, "Se a conta da casa fechada vem bem acima disso, tem aparelho trabalhando sozinho. Os 3 suspeitos estão nas próximas lâminas.", f(N, 32), W, D)
out.append(im)
# 3 geladeira
im, d = base(3)
d.text((70, 240), "SUSPEITO 1", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "A geladeira guardando duas garrafas d'água", f(B, 64), W)
y = txt(d, 70, y + 30, "Ela fica ligada o mês inteiro, 24 horas por dia, mesmo sem ninguém abrir. O consumo do mês vem escrito na etiqueta.", f(N, 36), W)
box(d, y + 40, ("Antes de fechar a casa:", "esvazie, desligue da tomada e deixe a porta entreaberta para não criar mofo."), f(N, 32), Y, D, bold_first=f(B, 34))
out.append(im)
# 4 stand-by
im, d = base(4)
d.text((70, 240), "SUSPEITO 2", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Os aparelhos em stand-by", f(B, 64), W)
y = txt(d, 70, y + 30, "Luzinha acesa é energia gastando. Na casa fechada, ninguém vai usar:", f(N, 36), W)
y = bullets(d, y + 30, ["TV e aparelho de som", "Micro-ondas com relógio", "Carregadores na tomada", "Ar-condicionado no modo espera"])
box(d, y + 20, ("Antes de fechar a casa:", "tire tudo da tomada. Custa zero."), f(N, 32), Y, D, bold_first=f(B, 34))
out.append(im)
# 5 luz acesa
im, d = base(5)
d.text((70, 240), "SUSPEITO 3", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "A luz acesa \"por segurança\"", f(B, 64), W)
y = txt(d, 70, y + 30, "Uma lâmpada acesa dia e noite, o mês todo, são 720 horas:", f(N, 36), W)
y = box(d, y + 30, "Antiga de 60 W:\n60 × 720 ÷ 1.000 ≈ 43 kWh/mês\n\nLED de 9 W:\n9 × 720 ÷ 1.000 ≈ 6,5 kWh/mês", f(B, 38), W, D)
txt(d, 70, y + 40, "Melhor ainda: LED com timer ou sensor, que acende só à noite.", f(N, 36), W)
out.append(im)
# 6 faça a conta
im, d = base(6)
d.text((70, 240), "FAÇA A CONTA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Descubra o que ficou ligado", f(B, 64), W)
y = box(d, y + 40, "Watts × horas no mês ÷ 1.000 = kWh por mês", f(B, 44), Y, D)
y = txt(d, 70, y + 40, "Os watts estão na etiqueta ou na plaqueta do aparelho. Ligado direto, o mês tem 720 horas.", f(N, 36), W)
txt(d, 70, y + 30, "Para saber em reais, multiplique pelo preço do kWh que aparece na sua conta.", f(N, 36), W)
out.append(im)
# 7 ponte
im, d = base(7)
d.text((70, 240), "E A CASA ONDE VOCÊ MORA?", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Dá para pagar menos sem desligar nada", f(B, 60), W)
y = txt(d, 70, y + 24, "A energia de fazendas solares vira crédito na sua conta. É como a portabilidade do celular, só que da luz.", f(N, 34), W)
y = bullets(d, y + 24, ["Sem obra, sem instalação, sem taxa de adesão, 100% online", "Na Bahia, 10% de desconto", "Entra quem consome a partir de 150 kWh/mês"], f(N, 32))
box(d, y + 10, "Casa de praia fechada quase o ano todo costuma ficar abaixo do mínimo. Não entram Tarifa Social, Tarifa Branca e quem já tem placa solar.", f(N, 29), W, D)
out.append(im)
# 8 CTA
im, d = base(8)
y = txt(d, 70, 300, "Quer saber quanto a sua conta pode baixar?", f(B, 66), W)
y = box(d, y + 60, "Comente ECONOMIA", f(B, 76), Y, D, pad=44)
y = txt(d, 70, y + 40, "Eu te mando o link do simulador no Direct.", f(N, 38), W)
txt(d, 70, y + 60, "Lei 14.300/2022 · mais de 600 mil clientes", f(B, 32), Y)
out.append(im)
for i, im in enumerate(out, 1):
    im.save(os.path.join(R, f"posts/c28_praia_{i:02d}.jpg"), quality=92)

# Stories
def story(with_opts):
    im, d = base(size=(1080, 1920))
    txt(d, 70, 270, "Você tem casa de veraneio na orla?", f(B, 74), Y, gap=1.25)
    if with_opts:
        for yy, t in ((820, "Tenho"), (1010, "Não")):
            d.rounded_rectangle((140, yy, 940, yy + 150), 75, fill=W)
            d.text((540, yy + 75), t, font=f(B, 60), fill=G, anchor="mm")
    txt(d, 70, 1320, "Casa fechada ainda gera conta. Os 3 suspeitos e o que fazer antes de fechar a porta estão no post de hoje.", f(B, 40), Y)
    box(d, 1560, "Comente ECONOMIA no carrossel de hoje", f(B, 50), W, DG, pad=40)
    return im
story(True).save(os.path.join(R, "stories/s_2026-12-06_praia.jpg"), quality=92)
story(False).save(os.path.join(R, "stories/s_2026-12-06_praia_ENQUETE_app.jpg"), quality=92)
