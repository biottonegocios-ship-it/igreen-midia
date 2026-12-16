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
out = []
# 1 capa
im, d = base()
d.text((70, 240), "METAS DE 2027", font=f(B, 42), fill=Y)
y = txt(d, 70, 320, "5 metas para a sua conta de luz no ano novo", f(B, 88), W, gap=1.12)
box(d, y + 40, ("A meta 5 não exige", "mudar nenhum hábito. Ela está no slide 7."), f(N, 32), Y, D, bold_first=f(B, 38))
d.text((70, 1180), "Salve e arraste", font=f(B, 84), fill=W)
d.text((1010, 1218), "→", font=f(B, 84), fill=Y, anchor="rm")
out.append(im)
# 2 ponto de partida
im, d = base(2)
d.text((70, 240), "ANTES DAS METAS", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Toda virada tem lista de metas. A conta de luz quase nunca entra nela.", f(B, 58), W)
y = txt(d, 70, y + 30, "Comece pelo número: ache o consumo em kWh no histórico da sua fatura. Essa é a sua linha de partida.", f(N, 36), W)
box(d, y + 40, ("A conta que mede cada meta:", "watts × horas de uso no mês ÷ 1.000 = kWh por mês."), f(N, 34), Y, D, bold_first=f(B, 36))
out.append(im)
# 3 meta 1
im, d = base(3)
d.text((70, 240), "META 1 · AR-CONDICIONADO", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Ar em 23° e filtro limpo todo mês", f(B, 64), W)
y = txt(d, 70, y + 30, "No verão, ele costuma ser o maior vilão da casa. Um de 12.000 BTU convencional, 8 horas por noite:", f(N, 36), W)
y = box(d, y + 40, "1.200 W × 240 h ÷ 1.000 ≈ 290 kWh por mês", f(B, 46), Y, D)
txt(d, 70, y + 36, "23° é a temperatura recomendada para conforto e economia. Porta e janela fechadas.", f(N, 34), W)
out.append(im)
# 4 meta 2
im, d = base(4)
d.text((70, 240), "META 2 · ILUMINAÇÃO", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Casa toda em LED até o fim do verão", f(B, 64), W)
y = txt(d, 70, y + 30, "10 lâmpadas acesas 5 horas por dia:", f(N, 38), W)
y = box(d, y + 30, ("Incandescente de 60 W ≈ 90 kWh por mês", "LED de 9 W ≈ 14 kWh por mês"), f(B, 42), Y, D, bold_first=f(B, 42))
txt(d, 70, y + 40, "São uns 76 kWh a menos todo mês, com a mesma luz.", f(B, 40), W)
out.append(im)
# 5 meta 3
im, d = base(5)
d.text((70, 240), "META 3 · CHUVEIRO", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Banho 2 minutos mais curto", f(B, 64), W)
y = txt(d, 70, y + 30, "Chuveiro de 5.500 W, família de 4 pessoas:", f(N, 38), W)
y = box(d, y + 30, ("10 min cada ≈ 110 kWh por mês", "8 min cada ≈ 88 kWh por mês"), f(B, 42), Y, D, bold_first=f(B, 42))
bullets(d, y + 40, ["Posição verão nos dias quentes", "Feche a água para se ensaboar"])
out.append(im)
# 6 meta 4
im, d = base(6)
d.text((70, 240), "META 4 · OS GASTOS ESCONDIDOS", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Tomada livre e geladeira bem cuidada", f(B, 64), W)
y = bullets(d, y + 30, ["Stand-by também gasta: tire TV, som e carregadores da tomada", "Geladeira afastada da parede", "Comida fria antes de guardar", "Teste do papel na borracha da porta"])
box(d, y + 10, "Em reais: multiplique os kWh pelo preço do kWh que aparece na SUA conta.", f(N, 32), Y, D)
out.append(im)
# 7 meta 5 ponte
im, d = base(7)
d.text((70, 240), "META 5 · SEM MUDAR HÁBITO", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Pagar menos sem desligar nada", f(B, 64), W)
y = txt(d, 70, y + 30, "A energia de fazendas solares vira crédito na sua conta. É como a portabilidade do celular, só que da conta de luz.", f(N, 36), W)
y = bullets(d, y + 30, ["Sem obra, sem instalação, sem taxa de adesão", "100% online · Na Bahia, 10% de desconto"])
box(d, y + 10, "A partir de 150 kWh por mês. Não entram Tarifa Social, Tarifa Branca e quem já tem placa solar.", f(N, 30), W, D)
out.append(im)
# 8 CTA
im, d = base(8)
d.text((70, 240), "COMECE 2027 COM A META 5", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Quer saber quanto a sua conta pode economizar?", f(B, 60), W)
y = box(d, y + 50, "Comente ECONOMIA", f(B, 76), Y, D, pad=44)
y = txt(d, 70, y + 36, "Eu te mando o link do simulador no Direct.", f(N, 38), W)
txt(d, 70, y + 50, "Lei 14.300/2022 · mais de 600 mil clientes", f(B, 32), Y)
out.append(im)
for i, im in enumerate(out, 1):
    im.save(os.path.join(R, f"posts/c33_metas_{i:02d}.jpg"), quality=92)

def story(with_poll):
    im, d = base(size=(1080, 1920))
    y = txt(d, 70, 270, "Qual meta da conta de luz você topa em 2027?", f(B, 80), Y, gap=1.18)
    if with_poll:
        d.rounded_rectangle((120, 760, 960, 1180), 40, fill=W)
        d.rounded_rectangle((170, 820, 910, 960), 28, fill=(230, 245, 236))
        d.text((540, 890), "Ar em 23°", font=f(B, 48), fill=G, anchor="mm")
        d.rounded_rectangle((170, 990, 910, 1130), 28, fill=(230, 245, 236))
        d.text((540, 1060), "Casa toda em LED", font=f(B, 48), fill=G, anchor="mm")
    txt(d, 70, 1290, "As 5 metas estão no post de hoje. A 5ª não exige mudar nenhum hábito.", f(B, 44), Y)
    box(d, 1560, "Comente ECONOMIA no carrossel de hoje", f(B, 50), W, DG, pad=40)
    return im
story(True).save(os.path.join(R, "stories/s_2026-12-16_metas.jpg"), quality=92)
story(False).save(os.path.join(R, "stories/s_2026-12-16_metas_ENQUETE_app.jpg"), quality=92)
