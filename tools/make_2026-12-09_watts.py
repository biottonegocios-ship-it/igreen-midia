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
d.text((70, 240), "DECIFRE A ETIQUETA", font=f(B, 42), fill=Y)
y = txt(d, 70, 320, "Watts, volts ou BTU: qual número pesa na sua conta?", f(B, 80), W, gap=1.15)
box(d, y + 40, ("A pegadinha do slide 4 engana quase todo mundo.", "Aprenda a achar o consumo de qualquer aparelho."), f(N, 30), Y, D, bold_first=f(B, 34))
d.text((70, 1180), "Salve e arraste", font=f(B, 84), fill=W)
d.text((1010, 1218), "→", font=f(B, 84), fill=Y, anchor="rm")
out.append(im)
# 2 problema
im, d = base(2)
d.text((70, 240), "O PROBLEMA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "A etiqueta tem um monte de número. Só um ou dois importam.", f(B, 60), W)
y = txt(d, 70, y + 30, "Volts, hertz, ampères, BTU, watts, kWh... A sua conta de luz é cobrada em kWh. Então você precisa de dois números:", f(N, 36), W)
y = bullets(d, y + 30, ["a potência, em watts (W)", "ou o consumo do mês, em kWh, quando a etiqueta já traz"])
out.append(im)
# 3 watts
im, d = base(3)
d.text((70, 240), "1. OS WATTS (W)", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "É a potência: quanto o aparelho puxa ligado", f(B, 62), W)
y = txt(d, 70, y + 30, "Onde procurar:", f(N, 36), W)
y = bullets(d, y + 24, ["Plaqueta atrás ou embaixo do aparelho", "Caixa ou manual", "Etiqueta do chuveiro e do ferro"])
box(d, y + 20, ("Exemplos:", "chuveiro 5.500 W · micro-ondas 1.200 W\nferro 1.000 W · lâmpada LED 9 W"), f(N, 32), Y, D, bold_first=f(B, 34))
out.append(im)
# 4 BTU
im, d = base(4)
d.text((70, 240), "2. A PEGADINHA: BTU", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "12.000 BTU não são 12.000 watts", f(B, 64), W)
y = txt(d, 70, y + 30, "BTU mede a capacidade de gelar do ar-condicionado, não o consumo. Para a conta, procure os watts na etiqueta.", f(N, 36), W)
box(d, y + 40, ("Um ar de 12.000 BTU convencional:", "cerca de 1.200 W em funcionamento. O inverter costuma gastar bem menos."), f(N, 32), Y, D, bold_first=f(B, 34))
out.append(im)
# 5 selo
im, d = base(5)
d.text((70, 240), "3. O ATALHO: A ETIQUETA DE ENERGIA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "A conta já vem pronta", f(B, 64), W)
y = txt(d, 70, y + 30, "Geladeira, freezer e ar-condicionado têm a etiqueta colorida de eficiência (Procel/INMETRO). Nela está escrito o consumo do mês em kWh.", f(N, 36), W)
box(d, y + 40, ("Dica:", "na hora de comprar, compare esse número entre os modelos. Ele se repete todo mês na sua conta."), f(N, 32), Y, D, bold_first=f(B, 34))
out.append(im)
# 6 faça a conta
im, d = base(6)
d.text((70, 240), "4. FAÇA A CONTA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Achou os watts? Agora é calculadora", f(B, 62), W)
y = box(d, y + 40, "Watts × horas no mês ÷ 1.000 = kWh por mês", f(B, 44), Y, D)
y = txt(d, 70, y + 40, "Chuveiro de 5.500 W, família de 4, 10 min cada (20 h no mês):", f(N, 36), W)
y = box(d, y + 24, "5.500 × 20 ÷ 1.000 ≈ 110 kWh/mês", f(B, 42), W, D)
txt(d, 70, y + 30, "Em reais: multiplique pelo preço do kWh da sua conta.", f(N, 34), W)
out.append(im)
# 7 ponte
im, d = base(7)
d.text((70, 240), "NÃO QUER DESLIGAR NADA?", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Dá para pagar menos sem mudar hábito", f(B, 60), W)
y = txt(d, 70, y + 24, "A energia de fazendas solares vira crédito na sua conta. É como a portabilidade do celular, só que da luz.", f(N, 34), W)
y = bullets(d, y + 24, ["Sem obra, sem instalação, sem taxa de adesão, 100% online", "Na Bahia, 10% de desconto", "Entra quem consome a partir de 150 kWh/mês"], f(N, 32))
box(d, y + 10, "Não entram Tarifa Social, Tarifa Branca e quem já tem placa solar.", f(N, 30), W, D)
out.append(im)
# 8 CTA
im, d = base(8)
y = txt(d, 70, 300, "Quer saber quanto a sua conta pode baixar?", f(B, 66), W)
y = box(d, y + 60, "Comente ECONOMIA", f(B, 76), Y, D, pad=44)
y = txt(d, 70, y + 40, "Eu te mando o link do simulador no Direct.", f(N, 38), W)
txt(d, 70, y + 60, "Lei 14.300/2022 · mais de 600 mil clientes", f(B, 32), Y)
out.append(im)
for i, im in enumerate(out, 1):
    im.save(os.path.join(R, f"posts/c29_watts_{i:02d}.jpg"), quality=92)

def story(with_opts):
    im, d = base(size=(1080, 1920))
    txt(d, 70, 270, "Quiz: um ar-condicionado de 12.000 BTU gasta 12.000 watts?", f(B, 70), Y, gap=1.22)
    if with_opts:
        for yy, t in ((820, "Sim"), (1010, "Não ✓")):
            d.rounded_rectangle((140, yy, 940, yy + 150), 75, fill=W)
            d.text((540, yy + 75), t, font=f(B, 60), fill=G, anchor="mm")
    txt(d, 70, 1320, "BTU mede quanto ele gela, não quanto gasta. Onde achar os watts certos está no post de hoje.", f(B, 40), Y)
    box(d, 1560, "Comente ECONOMIA no carrossel de hoje", f(B, 50), W, DG, pad=40)
    return im
story(True).save(os.path.join(R, "stories/s_2026-12-09_watts.jpg"), quality=92)
story(False).save(os.path.join(R, "stories/s_2026-12-09_watts_QUIZ_app.jpg"), quality=92)
