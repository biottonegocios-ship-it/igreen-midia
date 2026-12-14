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

out = []
# 1 capa
im, d = base()
d.text((70, 240), "PARA QUEM TEM NEGÓCIO", font=f(B, 42), fill=Y)
y = txt(d, 70, 320, "Clínica, salão e escritório também podem pagar menos na conta de luz", f(B, 72), W, gap=1.15)
box(d, y + 40, ("Sem desligar o ar.", "Sem obra, sem instalação e sem taxa de adesão."), f(N, 30), Y, D, bold_first=f(B, 36))
d.text((70, 1180), "Salve e arraste", font=f(B, 84), fill=W)
d.text((1010, 1218), "→", font=f(B, 84), fill=Y, anchor="rm")
out.append(im)
# 2 problema
im, d = base(2)
d.text((70, 240), "O PROBLEMA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "No seu negócio, o ar não pode desligar", f(B, 64), W)
y = txt(d, 70, y + 26, "Cliente esperando, paciente na sala, equipe no computador: ar e luz ligados o expediente inteiro.", f(N, 36), W)
y = box(d, y + 36, ("Faça a conta de 1 ar só:", "12.000 BTU ≈ 1.200 W\n10 h por dia × 22 dias = 220 h\n1.200 × 220 ÷ 1.000 ≈ 264 kWh por mês"), f(N, 32), Y, D, bold_first=f(B, 34))
txt(d, 70, y + 30, "Em reais: multiplique pelo preço do kWh da sua conta.", f(N, 32), W)
out.append(im)
# 3 clinica
im, d = base(3)
d.text((70, 240), "CLÍNICA E CONSULTÓRIO", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Ar em todas as salas, o dia todo", f(B, 64), W)
y = bullets(d, y + 30, ["Ar em 23°, com a porta da sala fechada", "Filtro do ar limpo todo mês", "Computadores e equipamentos fora da tomada no fim do dia, quando puder"])
box(d, y + 10, ("Para achar o vilão:", "watts da plaqueta × horas de uso no mês ÷ 1.000 = kWh."), f(N, 32), W, D, bold_first=f(B, 34))
out.append(im)
# 4 salao
im, d = base(4)
d.text((70, 240), "SALÃO DE BELEZA", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Secador, chapinha e ar trabalhando juntos", f(B, 64), W)
y = bullets(d, y + 30, ["Chapinha e secador desligados entre um cliente e outro", "LED nos espelhos e na bancada", "Ar em 23° e porta fechada"])
box(d, y + 10, ("Olhe a plaqueta:", "o secador mostra os watts. Faça a conta com as horas reais de uso do salão."), f(N, 32), W, D, bold_first=f(B, 34))
out.append(im)
# 5 escritorio
im, d = base(5)
d.text((70, 240), "ESCRITÓRIO", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Ar, computador, cafeteira e impressora", f(B, 64), W)
y = bullets(d, y + 30, ["Quem sai por último confere: ar, luz e cafeteira", "Tire da tomada o que fica em stand-by", "Aproveite a luz natural perto das janelas"])
box(d, y + 10, ("LED faz diferença:", "lâmpada de 60 W, 5 h por dia ≈ 9 kWh/mês. A LED de 9 W ≈ 1,4 kWh."), f(N, 32), W, D, bold_first=f(B, 34))
out.append(im)
# 6 virada
im, d = base(6)
d.text((70, 240), "E SE NÃO DER PARA DESLIGAR?", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Dá para pagar menos sem desligar nada", f(B, 64), W)
y = txt(d, 70, y + 26, "A energia de fazendas solares vira crédito na conta da empresa. É como a portabilidade do celular, só que da conta de luz.", f(N, 36), W)
y = bullets(d, y + 30, ["Sem obra, sem instalação, sem taxa de adesão", "100% online, no celular", "A distribuidora continua entregando a energia"])
box(d, y + 10, "Na Bahia, 10% de desconto. Acima de 1.000 kWh por mês, até 14%.", f(B, 38), Y, D)
out.append(im)
# 7 filtro
im, d = base(7)
d.text((70, 240), "QUEM PODE ENTRAR", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "O seu negócio passa no filtro?", f(B, 64), W)
y = bullets(d, y + 30, ["CNPJ ativo e conta em nome da empresa", "Consumo a partir de 150 kWh por mês", "Conta em dia: sem débito, aviso de corte ou parcelamento", "Sem placa solar e sem Tarifa Branca"])
box(d, y + 10, ("Empresa em alta tensão?", "o caminho é outro, a Conexão Livre. O Direct te explica."), f(N, 32), W, D, bold_first=f(B, 34))
out.append(im)
# 8 CTA
im, d = base(8)
d.text((70, 240), "PRÓXIMO PASSO", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Quer ver quanto o seu negócio pode pagar a menos?", f(B, 60), W)
y = box(d, y + 50, "Comente NEGÓCIO", f(B, 80), Y, D, pad=44)
y = txt(d, 70, y + 36, "Eu te mando o link do cadastro no Direct.", f(N, 38), W)
txt(d, 70, y + 50, "Lei 14.300/2022 · mais de 600 mil clientes", f(B, 32), Y)
out.append(im)
for i, im in enumerate(out, 1):
    im.save(os.path.join(R, f"posts/c32_negocios_{i:02d}.jpg"), quality=92)

im, d = base(size=(1080, 1920))
d.text((70, 260), "CLÍNICA · SALÃO · ESCRITÓRIO", font=f(B, 40), fill=W)
y = txt(d, 70, 340, "Seu negócio tem ar ligado o dia todo?", f(B, 86), Y, gap=1.18)
y = box(d, y + 60, ("1 ar de 12.000 BTU, 10 h por dia:", "≈ 264 kWh por mês. E é só um aparelho."), f(N, 40), W, DG, pad=40, bold_first=f(B, 42))
txt(d, 70, y + 70, "Dá para pagar menos sem desligar nada: crédito solar na conta da empresa, sem obra. Na Bahia, 10%.", f(B, 44), W)
box(d, 1560, "Comente NEGÓCIO no post de hoje", f(B, 54), Y, D, pad=40)
im.save(os.path.join(R, "stories/s_2026-12-14_negocios.jpg"), quality=92)
