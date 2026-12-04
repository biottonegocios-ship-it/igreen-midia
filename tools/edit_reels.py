#!/usr/bin/env python3
"""Edita o Reels: cenas Veo + legendas sincronizadas pela voz + tarja + cartela final."""
import json, subprocess, sys, re, os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
SC = os.path.dirname(os.path.abspath(__file__))
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
YEL = (255, 204, 0)
GREEN = (0, 158, 73)
cfg = json.load(open(sys.argv[1]))
out = sys.argv[2]
work = os.path.join(SC, "work"); os.makedirs(work, exist_ok=True)
XF = 0.4


def run(c):
    return subprocess.run(c, check=True, capture_output=True, text=True)


def speech_span(path, dur):
    """Trechos de fala via silencedetect."""
    r = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=n=-35dB:d=0.25", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    sil = []
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else dur
        sil.append((s, e))
    segs, t = [], 0.0
    for s, e in sil:
        if s - t > 0.15:
            segs.append((t, s))
        t = e
    if dur - t > 0.15:
        segs.append((t, dur))
    return segs


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t.replace("*", ""), font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def caption_png(text, path):
    """Texto com *destaque* em amarelo, caixa preta 60%."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(B, 64)
    lines = wrap(d, text, f, 900)
    lh = 84
    y0 = 1380 - (len(lines) * lh) // 2
    hl = False
    for i, ln in enumerate(lines):
        plain = ln.replace("*", "")
        tw = d.textlength(plain, font=f)
        x = (W - tw) / 2
        y = y0 + i * lh
        d.rectangle([x - 22, y - 8, x + tw + 22, y + lh - 4], fill=(0, 0, 0, 153))
        for part in re.split(r"(\*)", ln):
            if part == "*":
                hl = not hl; continue
            d.text((x, y), part, font=f, fill=YEL if hl else (255, 255, 255))
            x += d.textlength(part, font=f)
    img.save(path)


def title_png(text, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    sz = 76
    f = ImageFont.truetype(B, sz)
    while d.textlength(text, font=f) > 940:
        sz -= 2; f = ImageFont.truetype(B, sz)
    tw = d.textlength(text, font=f)
    x, y = (W - tw) / 2, 300
    d.rounded_rectangle([x - 30, y - 16, x + tw + 30, y + 100], 18, fill=YEL + (255,))
    d.text((x, y), text, font=f, fill=(20, 20, 20))
    img.save(path)


def header_png(path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for yy in range(0, 230):
        a = int(150 * (1 - yy / 230))
        d.line([(0, yy), (W, yy)], fill=(0, 0, 0, a))
    logo = Image.open(os.path.join(SC, "logo_white.png"))
    logo = logo.resize((int(logo.width * 70 / logo.height), 70))
    img.alpha_composite(logo, (50, 55))
    f = ImageFont.truetype(R, 34)
    d.text((340, 52), "Aline Sena · Licenciada Autorizada", font=f, fill="white")
    d.text((340, 96), "iGreen Energy · ID 83993", font=f, fill="white")
    img.save(path)


def endcard_png(c, path):
    img = Image.new("RGB", (W, H), GREEN)
    d = ImageDraw.Draw(img)
    logo = Image.open(os.path.join(SC, "logo_white.png"))
    logo = logo.resize((int(logo.width * 135 / logo.height), 135))
    img.paste(logo, ((W - logo.width) // 2, 205), logo)
    fb = ImageFont.truetype(B, 62)
    y = 440
    for ln, col in c["lines"]:
        tw = d.textlength(ln, font=fb)
        d.text(((W - tw) / 2, y), ln, font=fb, fill=YEL if col == "y" else "white")
        y += 95
    fbtn = ImageFont.truetype(B, 84)
    t = "Comente " + c["kw"]
    tw = d.textlength(t, font=fbtn)
    bw = max(tw + 80, 900)
    d.rounded_rectangle([(W - bw) / 2, 900, (W + bw) / 2, 1055], 28, fill="white")
    d.text(((W - tw) / 2, 928), t, font=fbtn, fill=GREEN)
    fr = ImageFont.truetype(R, 44)
    t = "no @aline.igreenenergy"
    d.text(((W - d.textlength(t, font=fr)) / 2, 1110), t, font=fr, fill="white")
    fs = ImageFont.truetype(R, 36)
    y = 1235
    for ln in c["small"]:
        d.text(((W - d.textlength(ln, font=fs)) / 2, y), ln, font=fs, fill="white"); y += 56
    t = "Aline Sena · Licenciada Autorizada iGreen Energy · ID 83993"
    fx = ImageFont.truetype(R, 32)
    d.text(((W - d.textlength(t, font=fx)) / 2, 1860), t, font=fx, fill="white")
    img.save(path)


# 1) normaliza cada cena e corta na fala
clips, tl, offset = [], [], 0.0
for i, s in enumerate(cfg["scenes"]):
    src = s["file"]
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).stdout)
    segs = speech_span(src, dur)
    ss = s.get("ss", 0.0)
    end = s.get("to") or min(dur, (segs[-1][1] + 0.45) if segs else dur)
    p = os.path.join(work, f"c{i}.mp4")
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,"
          f"eq=contrast=1.06:saturation=1.10,setsar=1")
    run(["ffmpeg", "-y", "-v", "error", "-ss", str(ss), "-to", str(end), "-i", src, "-vf", vf,
         "-af", "aresample=48000,aformat=channel_layouts=stereo", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "17", "-c:a", "aac", "-b:a", "192k", p])
    cd = end - ss
    sp = [(max(a - ss, 0), b - ss) for a, b in segs if b > ss and a < end]
    clips.append((p, cd))
    tl.append((offset, cd, sp, s))
    print(f"cena {i}: {cd:.2f}s fala={[(round(a,2), round(b,2)) for a,b in sp]}", file=sys.stderr)
    offset += cd - XF

# cartela final (silenciosa + ambiente leve das cenas não: silêncio)
ec = os.path.join(work, "end.png"); endcard_png(cfg["end"], ec)
ecd = cfg["end"].get("dur", 3.0)
ep = os.path.join(work, "end.mp4")
run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-t", str(ecd), "-i", ec, "-f", "lavfi", "-t", str(ecd), "-i",
     "anullsrc=r=48000:cl=stereo", "-vf", "fps=30,format=yuv420p,zoompan=z='min(zoom+0.0006,1.03)':d=1:s=1080x1920:fps=30",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "aac", "-shortest", ep])
clips.append((ep, ecd))

# 2) xfade
inputs, fc, prev, pa = [], [], "0:v", "0:a"
acc = clips[0][1]
for i, (p, d) in enumerate(clips):
    inputs += ["-i", p]
for i in range(1, len(clips)):
    off = acc - XF
    fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[v{i}]")
    fc.append(f"[{pa}][{i}:a]acrossfade=d={XF}[a{i}]")
    prev, pa = f"v{i}", f"a{i}"
    acc += clips[i][1] - XF
total = acc
joined = os.path.join(work, "joined.mp4")
run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(fc), "-map", f"[{prev}]", "-map", f"[{pa}]",
     "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-c:a", "aac", "-b:a", "192k", joined])

# 3) overlays: tarja (até a cartela), títulos, legendas
hp = os.path.join(work, "header.png"); header_png(hp)
ov = [(hp, 0, total - ecd)]
k = 0
for (o, cd, sp, s) in tl:
    if s.get("title"):
        p = os.path.join(work, f"t{k}.png"); title_png(s["title"], p); k += 1
        ov.append((p, o + 0.05, o + min(cd, s.get("title_dur", 2.6))))
    caps = s["caps"]
    if not sp:
        sp = [(0.3, cd - 0.4)]
    a0, a1 = sp[0][0], sp[-1][1]
    if s.get("cap_times"):
        times = [(o + a, o + b) for a, b in s["cap_times"]]
    else:
        # distribui pelo tamanho do texto, dentro do trecho falado
        L = [len(c.replace("*", "")) for c in caps]
        tot, t = sum(L), a0
        times = []
        for ln in L:
            dd = (a1 - a0) * ln / tot
            times.append((o + t, o + t + dd)); t += dd
    for c, (a, b) in zip(caps, times):
        p = os.path.join(work, f"cap{k}.png"); caption_png(c, p); k += 1
        ov.append((p, a, min(b + 0.15, o + cd)))
inp, fc, last = ["-i", joined], [], "0:v"
for i, (p, a, b) in enumerate(ov):
    inp += ["-i", p]
    fc.append(f"[{last}][{i+1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{i}]")
    last = f"o{i}"
fc.append(f"[0:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[aa]")
run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "[aa]",
     "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "30",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
print(json.dumps({"total": round(total, 2), "timeline": [(round(o, 2), round(cd, 2)) for o, cd, _, _ in tl]}))
