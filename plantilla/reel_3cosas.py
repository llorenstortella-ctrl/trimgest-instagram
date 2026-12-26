"""Reel «3 cosas que TrimGest hace por ti (y que igual no sabías)» con PANTALLAS REALES, en tono CLARO (fondo crema).
Capturas de la copia local (captura_3cosas.py, nunca producción): 1) Resumen con el IVA de cada trimestre,
2) etiqueta de cómo pagaste cada factura, 3) enlace con contraseña para la gestoría.
Uso: python3 reel_3cosas.py CARPETA_CAPTURAS salida.mp4   (o «frames» CARPETA t1 t2 … para revisar)"""
import sys, os, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
import reel_motor as M

W, H, FPS = 1080, 1920, 30
INTRO, OUTRO = 2.6, 4.6
SCR_W = 680; SX, SY = 200, 470
CREMA, INK, GOLD, GOLD_D, GRIS = (244, 239, 228), (22, 22, 28), (232, 200, 122), (176, 134, 44), (110, 104, 118)
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
SCRATCH = M.SCRATCH
TEXTOS = {
    '1': ('Tu IVA de cada trimestre,', 'calculado solo', 'Ingresos, gastos e IVA a liquidar'),
    '2': ('Apunta cómo pagaste', 'cada factura', 'Un toque: transferencia, tarjeta, Bizum…'),
    '3': ('El trimestre a tu gestoría', 'con un enlace', 'Y si quieres, con contraseña'),
}
CSS_CLARO = '''body{background:#f4efe4;color:#16161c}
.grid{background-image:linear-gradient(#00000009 1px,transparent 1px),linear-gradient(90deg,#00000009 1px,transparent 1px)}
.glow{background:radial-gradient(circle,#e8c87a55,transparent 65%)}
.brand{color:#16161c} .brand b{color:#b0862c}
h1 .w{color:#16161c} h1 span:not(.w), h1 span:not(.w) .w{color:#b0862c}
.badge{border-color:#2f8a4a;color:#2f8a4a}'''

def fondo():
    im = Image.new('RGB', (W, H), CREMA); d = ImageDraw.Draw(im)
    for i in range(0, H, 60): d.line((0, i, W, i), fill=(234, 228, 216))
    for i in range(0, W, 60): d.line((i, 0, i, H), fill=(234, 228, 216))
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((520, 900, 1700, 2300), fill=120); g = g.filter(ImageFilter.GaussianBlur(180))
    return Image.composite(Image.new('RGB', (W, H), GOLD), im, g)

def montar(cap, destino=None, revisar=None):
    man = json.load(open(cap + '/manifiesto.json')); fr = man['frames']; esc = SCR_W / man['vw']
    SCR_H = round(man['vh'] * esc)
    # lupas: la etiqueta de pago (parte 2, desde el primer toque) 
    tap2 = next((f['tap'] for f in fr if f['paso'].startswith('2') and f.get('tap') and f['tap'][0] > 250 and f['tap'][1] < 650), None)
    if tap2:
        on = False
        for f in fr:
            if f['paso'].startswith('2') and f.get('tap') == tap2: on = True
            if on and f['paso'].startswith('2'): f['zoom'] = [400, tap2[1] + 40, 1.55]   # pegado al borde derecho para que la etiqueta se vea entera
    t, tabla = 0.0, []
    for f in fr: tabla.append([t, t + f['hold'], f, f['paso']]); t += f['hold']
    T_PANT = t; DUR = INTRO + T_PANT + OUTRO
    inicio_paso = {}
    for a, b, f, p in tabla: inicio_paso.setdefault(p[0], a)
    inicio_zoom = {}
    for a, b, f, p in tabla:
        if f.get('zoom'): inicio_zoom.setdefault(p[0], a)
    base = fondo(); imgs = {}
    def img(nombre):
        if nombre not in imgs: imgs[nombre] = Image.open(f'{cap}/{nombre}').convert('RGB')
        return imgs[nombre]
    marco = Image.new('RGBA', (SCR_W + 40, SCR_H + 40), (0, 0, 0, 0))
    ImageDraw.Draw(marco).rounded_rectangle((0, 0, SCR_W + 39, SCR_H + 39), 60, fill=(14, 14, 18, 255))
    mask = Image.new('L', (SCR_W, SCR_H), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, SCR_W - 1, SCR_H - 1), 42, fill=255)
    sombra = Image.new('L', (W, H), 0); ImageDraw.Draw(sombra).rounded_rectangle((SX - 20, SY + 20, SX + SCR_W + 20, SY + SCR_H + 60), 60, fill=110); sombra = sombra.filter(ImageFilter.GaussianBlur(40))
    base = Image.composite(Image.new('RGB', (W, H), (90, 70, 40)), base, sombra)
    base.paste(marco, (SX - 20, SY - 20), marco)

    def cabecera(c, n, p):
        """número + texto del paso; p = 0..1 entrada"""
        e = 1 - (1 - min(1, max(0, p))) ** 3
        capa = Image.new('RGBA', (W, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
        d.ellipse((90, 70, 250, 230), fill=INK); d.text((170, 152), n, font=F('ExtraBold', 104), fill=GOLD, anchor='mm')
        l1, l2, sub = TEXTOS[n]
        d.text((285, 78), l1, font=F('Bold', 54), fill=INK)
        d.text((285, 142), l2, font=F('ExtraBold', 62), fill=GOLD_D)
        d.text((285, 222), sub, font=F('Medium', 36), fill=GRIS)
        for i in range(3):   # puntos de progreso
            col = INK if str(i + 1) <= n else (205, 198, 184)
            d.rounded_rectangle((90 + i * 70, 300, 90 + i * 70 + (52 if str(i + 1) == n else 22), 322), 11, fill=col)
        if e < 1:
            a = capa.split()[3].point(lambda v: int(v * e)); capa.putalpha(a)
        c.paste(capa, (int((1 - e) * 120), 70), capa)

    def dedo(c, xy, a):
        if a <= 0: return
        d = ImageDraw.Draw(c, 'RGBA'); x, y = SX + xy[0] * esc, SY + xy[1] * esc
        d.ellipse((x - 42, y - 42, x + 42, y + 42), fill=(255, 255, 255, int(110 * a)), outline=(232, 200, 122, int(240 * a)), width=6)

    def cuadro(tp):
        k = next((i for i, r in enumerate(tabla) if r[0] <= tp < r[1]), len(tabla) - 1)
        a, b, f, paso = tabla[k]
        c = base.copy(); big = img(f['img']); kk = big.width / SCR_W
        if f.get('zoom'):
            zx, zy, z = f['zoom']; zp = min(1, (tp - inicio_zoom[paso[0]]) / 0.45); z = 1 + (z - 1) * (1 - (1 - zp) ** 3)
            cw, ch = SCR_W / z, SCR_H / z; cx, cy = zx * esc, zy * esc
            x0 = min(max(0, cx - cw / 2), SCR_W - cw); y0 = min(max(0, cy - ch / 2), SCR_H - ch)
            im = big.crop((int(x0 * kk), int(y0 * kk), int((x0 + cw) * kk), int((y0 + ch) * kk))).resize((SCR_W, SCR_H), Image.LANCZOS)
            if f.get('tap'): f = dict(f, tap=[(f['tap'][0] * esc - x0) * z / esc, (f['tap'][1] * esc - y0) * z / esc])
        else:
            im = big.resize((SCR_W, SCR_H), Image.LANCZOS)
        c.paste(im, (SX, SY), mask)
        if f.get('tap'):
            q = (tp - a) / max(.01, (b - a)); dedo(c, f['tap'], min(1, q * 3) * (1 - max(0, (q - .85) / .15)))
        n = paso[0]; cabecera(c, n, (tp - inicio_paso[n]) / 0.35)
        return c

    INTRO_HTML = '''<div class="sc" data-a="0" data-b="9" style="align-items:flex-start">
      <div data-in="0.0" data-fx="stamp" data-sfx="thud" style="font-size:340px;font-weight:900;color:#b0862c;line-height:.9;letter-spacing:-10px">3</div>
      <h1 class="ww" style="font-size:104px">cosas que TrimGest hace por ti <span>(y que igual no sabías)</span></h1>
      <div data-in="1.7" data-fx="up" data-sfx="none" style="font-size:42px;color:#6e6876;margin-top:40px;font-weight:600">Pantallas reales de la app 👇</div></div>'''
    OUTRO_HTML = '''<div class="sc" data-a="0" data-b="1.9" style="align-items:center;text-align:center">
      <h1 data-in="0.05" data-fx="pop" data-sfx="pop" style="font-size:110px">¿Cuál vas a <span>usar primero?</span></h1>
      <div data-in="0.6" data-fx="up" data-sfx="none" style="font-size:54px;margin-top:40px;font-weight:700;color:#6e6876">Dímelo en comentarios: 1, 2 o 3</div></div>
      <div class="sc" data-a="1.9" data-b="99" style="align-items:center;text-align:center">
      <div data-in="2.0" data-fx="stamp" data-sfx="thud">''' + M.LOGO_BIG + '''</div>
      <h1 data-in="2.35" data-fx="pop" style="font-size:110px;margin-top:40px">trim<span>gest.es</span></h1>
      <div class="badge" data-in="2.8" data-fx="pop">Gratis y sin tarjeta</div></div>'''

    if revisar:
        for tt in revisar:
            cuadro(tt).save(f'{SCRATCH}/tres_{tt}.jpg', quality=85)
        M.render(INTRO_HTML, CSS_CLARO, INTRO, [INTRO - .2]); M.render(OUTRO_HTML, CSS_CLARO, OUTRO, [1.2, 4.2])
        print('T_PANT', round(T_PANT, 2), 'DUR', round(DUR, 2), 'pasos', inicio_paso)
        return
    tmp = destino[:-4]
    M.render(INTRO_HTML, CSS_CLARO, INTRO, tmp + '_a.mp4'); M.render(OUTRO_HTML, CSS_CLARO, OUTRO, tmp + '_c.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp + '_b.mp4'], stdin=subprocess.PIPE)
    for i in range(int(round(T_PANT * FPS))):
        ff.stdin.write(cuadro(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    ev = [(0.0, 'thud')] + [(0.25 + k * 0.17, 'pop') for k in range(0, 9, 3)] + [(INTRO - .12, 'whoosh')]
    for n, a in inicio_paso.items():
        if a > 0: ev.append((INTRO + a - .05, 'whoosh'))
    for a, b, f, _ in tabla:
        s = f.get('sfx')
        if s == 'tic': ev.append((INTRO + a, 'pop'))
        elif s: ev.append((INTRO + a + (0.25 if f.get('tap') else 0), s))
    o = INTRO + T_PANT; ev += [(o - .12, 'whoosh'), (o + .05, 'pop'), (o + 1.9, 'whoosh'), (o + 2.0, 'thud'), (o + 2.8, 'sparkle')]
    M.audio(DUR, ev, tmp + '.wav')
    lista = tmp + '_l.txt'; open(lista, 'w').write(''.join(f"file '{os.path.basename(tmp)}_{x}.mp4'\n" for x in 'abc'))
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lista, '-an', '-c:v', 'copy', tmp + '_v.mp4'])
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp + '_v.mp4', '-i', tmp + '.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                           '-af', 'loudnorm=I=-14:TP=-2:LRA=11', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', destino])
    for x in ('_a.mp4', '_b.mp4', '_c.mp4', '_v.mp4', '.wav', '_l.txt'): os.remove(tmp + x)
    print('ok', destino, round(DUR, 1), 's')

if __name__ == '__main__':
    if sys.argv[1] == 'frames': montar(sys.argv[2], revisar=[float(x) for x in sys.argv[3:]])
    else: montar(sys.argv[1], sys.argv[2])
