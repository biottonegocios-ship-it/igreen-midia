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

STEPS = ["Cadastro", "Assinatura", "Titularidade", "1º crédito", "Todo mês"]
def timeline(d, cur, y=1150):
    x0, x1 = 120, 960
    d.line((x0, y, x1, y), fill=DG, width=8)
    for i, s in enumerate(STEPS):
        x = x0 + i * (x1 - x0) // 4
        if i < cur: d.line((x0, y, x, y), fill=Y, width=8)
        r = 22 if i + 1 == cur else 14
        d.ellipse((x - r, y - r, x + r, y + r), fill=Y if i < cur else W)
        d.text((x, y + 40), s, font=f(B if i + 1 == cur else N, 22), fill=Y if i + 1 == cur else W, anchor="ma")

out = []
# 1 capa
im, d = base()
d.text((70, 240), "LINHA DO TEMPO", font=f(B, 42), fill=Y)
y = txt(d, 70, 320, "Do cadastro ao 1º crédito: o que acontece depois que você entra?", f(B, 76), W, gap=1.15)
box(d, y + 40, ("5 etapas, todas sem sair de casa.", "Sem obra, sem fila e sem ir à distribuidora."), f(N, 30), Y, D, bold_first=f(B, 34))
d.text((70, 1180), "Salve e arraste", font=f(B, 84), fill=W)
d.text((1010, 1218), "→", font=f(B, 84), fill=Y, anchor="rm")
out.append(im)
# 2 problema
im, d = base(2)
d.text((70, 240), "A DÚVIDA Nº 1", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "“E depois que eu me cadastro, o que acontece?”", f(B, 62), W)
y = txt(d, 70, y + 30, "Muita gente trava antes de entrar porque não sabe o caminho. Ele é curto e você acompanha tudo pelo celular.", f(N, 36), W)
box(d, y + 40, "Arraste e veja as 5 etapas →", f(B, 44), Y, D)
out.append(im)
# 3 cadastro
im, d = base(3)
d.text((70, 240), "ETAPA 1 · DIA 1", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Cadastro pelo link, no celular", f(B, 64), W)
y = txt(d, 70, y + 26, "Você simula o desconto e envia:", f(N, 36), W)
y = bullets(d, y + 20, ["RG ou CNH, frente e verso", "E-mail e telefone", "Fatura em PDF (dos últimos 3 meses)"])
box(d, y + 10, ("Na Bahia:", "não precisa de login e senha da distribuidora e não tem análise de crédito."), f(N, 32), Y, D, bold_first=f(B, 34))
timeline(d, 1)
out.append(im)
# 4 assinatura
im, d = base(4)
d.text((70, 240), "ETAPA 2 · NO SEU CELULAR", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Assinatura digital no mesmo aparelho", f(B, 64), W)
y = txt(d, 70, y + 30, "O contrato chega no seu celular e você assina ali mesmo. Sem papel, sem cartório.", f(N, 36), W)
box(d, y + 40, ("100% online:", "sem obra, sem instalação e sem taxa de adesão."), f(N, 32), Y, D, bold_first=f(B, 34))
timeline(d, 2)
out.append(im)
# 5 titularidade
im, d = base(5)
d.text((70, 240), "ETAPA 3 · TROCA DE TITULARIDADE", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Quem resolve é a fornecedora, não você", f(B, 62), W)
y = txt(d, 70, y + 30, "Na Bahia, a conta passa para o nome da fornecedora. Ela mesma faz a troca: você não precisa ir à distribuidora.", f(N, 36), W)
box(d, y + 40, ("E a luz?", "a distribuidora continua entregando a energia e cuidando dos fios. Nada muda na sua casa."), f(N, 32), Y, D, bold_first=f(B, 34))
timeline(d, 3)
out.append(im)
# 6 1o credito
im, d = base(6)
d.text((70, 240), "ETAPA 4 · EM ATÉ 90 DIAS", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Chega o 1º crédito de energia solar", f(B, 64), W)
y = txt(d, 70, y + 30, "A energia gerada nas fazendas solares começa a ser injetada na rede e vira crédito na sua conta.", f(N, 36), W)
box(d, y + 40, ("Por isso, calma:", "o desconto não aparece já na conta seguinte. O prazo do 1º crédito é de até 90 dias."), f(N, 32), Y, D, bold_first=f(B, 34))
timeline(d, 4)
out.append(im)
# 7 todo mes
im, d = base(7)
d.text((70, 240), "ETAPA 5 · TODO MÊS", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Um boleto só, já com desconto", f(B, 64), W)
y = bullets(d, y + 30, ["Boleto unificado da iGreen", "Na Bahia, 10% de desconto (até 14% acima de 1.000 kWh/mês)", "Atendimento pós-venda pela iGreen"])
box(d, y + 10, "A taxa mínima da distribuidora continua (30, 50 ou 100 kWh). O desconto vale sobre o que passa dela.", f(N, 30), W, D)
timeline(d, 5)
out.append(im)
# 8 CTA
im, d = base(8)
d.text((70, 240), "QUEM PODE ENTRAR", font=f(B, 40), fill=Y)
y = txt(d, 70, 310, "Consumo a partir de 150 kWh por mês e conta em dia", f(B, 56), W)
y = txt(d, 70, y + 20, "Não entram Tarifa Social, Tarifa Branca e quem já tem placa solar.", f(N, 34), W)
y = box(d, y + 50, "Comente ECONOMIA", f(B, 76), Y, D, pad=44)
y = txt(d, 70, y + 36, "Eu te mando o link do cadastro no Direct.", f(N, 38), W)
txt(d, 70, y + 50, "Lei 14.300/2022 · mais de 600 mil clientes", f(B, 32), Y)
out.append(im)
for i, im in enumerate(out, 1):
    im.save(os.path.join(R, f"posts/c30_linha_tempo_{i:02d}.jpg"), quality=92)

def story(with_box):
    im, d = base(size=(1080, 1920))
    txt(d, 70, 270, "O que falta para você entrar no desconto da conta de luz?", f(B, 70), Y, gap=1.22)
    if with_box:
        d.rounded_rectangle((120, 800, 960, 1160), 40, fill=W)
        d.text((540, 880), "Me conta aqui:", font=f(B, 44), fill=G, anchor="mm")
        d.rounded_rectangle((180, 960, 900, 1100), 24, fill=(230, 245, 236))
        d.text((540, 1030), "dúvida, documento, prazo...", font=f(N, 34), fill=(90, 120, 100), anchor="mm")
    txt(d, 70, 1300, "Do cadastro ao 1º crédito, tudo pelo celular. O caminho completo está no post de hoje.", f(B, 40), Y)
    box(d, 1560, "Comente ECONOMIA no carrossel de hoje", f(B, 50), W, DG, pad=40)
    return im
story(True).save(os.path.join(R, "stories/s_2026-12-12_linha_tempo.jpg"), quality=92)
story(False).save(os.path.join(R, "stories/s_2026-12-12_linha_tempo_CAIXA_app.jpg"), quality=92)
