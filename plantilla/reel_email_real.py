"""Reel «Importar facturas por email» con PANTALLAS REALES de TrimGest (el correo de reenvío es una app de correo genérica). Basado en reel_alta_real.py.
Las capturas salen de una copia local de la web (captura_alta.py, sin tocar producción) y aquí se montan dentro de un móvil,
con cronómetro, etiqueta de cada paso, toques del dedo, el aviso nativo y la notificación del email. Intro y cierre con reel_motor.
Uso: python3 reel_alta_real.py CARPETA_CAPTURAS salida.mp4   (o «frames» CARPETA t1 t2 … para revisar)"""
import sys, os, json, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
import reel_motor as M

W, H, FPS = 1080, 1920, 30
INTRO, OUTRO = 3.3, 5.4
FIN_CRONO = None        # segundos reales de la grabación
SCR_W = 760; SX, SY = 160, 300     # pantalla del móvil
GOLD, CREAM, GREEN, INK = (232, 200, 122), (224, 216, 204), (126, 196, 126), (15, 15, 19)
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
SCRATCH = M.SCRATCH

def fondo():
    im = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(im)
    for i in range(0, H, 60): d.line((0, i, W, i), fill=(22, 22, 27))
    for i in range(0, W, 60): d.line((i, 0, i, H), fill=(22, 22, 27))
    g = Image.new('L', (W, H), 0); ImageDraw.Draw(g).ellipse((560, -520, 1640, 560), fill=60); g = g.filter(ImageFilter.GaussianBlur(160))
    im = Image.composite(Image.new('RGB', (W, H), GOLD), im, g.point(lambda v: v * 0.5))
    return im

def montar(cap, destino=None, revisar=None):
    man = json.load(open(cap + '/manifiesto.json')); fr = man['frames']; esc = SCR_W / man['vw']
    SCR_H = round(man['vh'] * esc)
    t, tabla = 0.0, []
    for f in fr: tabla.append([t, t + f['hold'], f, f['paso']]); t += f['hold']
    # zoom de cámara en la página de «Email verificado» (en el móvil se ve diminuta)
    ver = [f for f in fr if f['paso'].startswith('2') and not f.get('overlay')]
    tapv = next((f['tap'] for f in ver if f.get('tap')), None)
    if tapv:
        if tapv[0] > man['vw']:            # esa página no está adaptada al móvil: se pinta a 980 px de ancho y se ve reducida
            r = man['vw'] / 980; tapv = [tapv[0] * r, tapv[1] * r]
            for f in ver:
                if f.get('tap'): f['tap'] = tapv
        for f in ver: f['zoom'] = [tapv[0], tapv[1] - 15, 2.6]
    T_PANT = t; DUR = INTRO + T_PANT + OUTRO
    base = fondo(); imgs = {}
    def img(nombre):
        if nombre not in imgs: imgs[nombre] = Image.open(f'{cap}/{nombre}').convert('RGB').resize((SCR_W, SCR_H), Image.LANCZOS)
        return imgs[nombre]
    # marco del móvil
    marco = Image.new('RGBA', (SCR_W + 44, SCR_H + 44), (0, 0, 0, 0)); md = ImageDraw.Draw(marco)
    md.rounded_rectangle((0, 0, SCR_W + 43, SCR_H + 43), 64, fill=(0, 0, 0, 255))
    mask = Image.new('L', (SCR_W, SCR_H), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, SCR_W - 1, SCR_H - 1), 44, fill=255)
    sombra = Image.new('L', (W, H), 0); ImageDraw.Draw(sombra).rounded_rectangle((SX - 22, SY - 22 + 30, SX + SCR_W + 22, SY + SCR_H + 22 + 30), 64, fill=140); sombra = sombra.filter(ImageFilter.GaussianBlur(40))
    base = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), base, sombra)
    base.paste(marco, (SX - 22, SY - 22), marco)

    def overlay(c, ov, p):
        d = ImageDraw.Draw(c, 'RGBA')
        if ov['tipo'] == 'alert':
            d.rectangle((SX, SY, SX + SCR_W, SY + SCR_H), fill=(0, 0, 0, int(110 * p)))
            if p <= 0: return
            w, h = 560, 300; x0, y0 = SX + (SCR_W - w) // 2, SY + SCR_H // 2 - h // 2
            s = 0.85 + 0.15 * min(1, p)
            box = Image.new('RGBA', (w, h), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
            bd.rounded_rectangle((0, 0, w - 1, h - 1), 34, fill=(242, 242, 247, 250))
            txt = ov['texto']; lines = ['✅ Cuenta creada.', 'Revisa tu email y verifica tu', 'cuenta antes de entrar.'] if txt.startswith('✅') else [txt]
            bd.text((w // 2, 52), 'trimgest.es', font=F('Bold', 30), fill=(20, 20, 24), anchor='mm')
            for i, l in enumerate(lines): bd.text((w // 2, 108 + i * 40), l.replace('✅ ', ''), font=F('Regular', 28), fill=(20, 20, 24), anchor='mm')
            bd.line((0, h - 80, w, h - 80), fill=(200, 200, 205), width=2); bd.text((w // 2, h - 40), 'Aceptar', font=F('SemiBold', 32), fill=(10, 122, 255), anchor='mm')
            box = box.resize((int(w * s), int(h * s))); c.paste(box, (x0 + (w - box.width) // 2, y0 + (h - box.height) // 2), box)
        elif ov['tipo'] == 'notif':
            y = SY + 24 - int((1 - min(1, p * 2.5)) * 200)
            d.rounded_rectangle((SX + 20, y, SX + SCR_W - 20, y + 150), 32, fill=(245, 243, 238, 245))
            d.rounded_rectangle((SX + 44, y + 34, SX + 124, y + 114), 18, fill=(15, 15, 19, 255))
            ic = M.LOGO  # (logo dibujado a mano abajo)
            for (cx, cy, full) in ((62, 52, 1), (88, 52, 0), (62, 78, 0), (88, 78, 0)):
                xx, yy = SX + cx, y + cy
                if full: d.rounded_rectangle((xx, yy, xx + 20, yy + 20), 5, fill=GOLD + (255,))
                else: d.rounded_rectangle((xx, yy, xx + 20, yy + 20), 5, outline=GOLD + (255,), width=3)
            d.text((SX + 146, y + 46), 'Email · TrimGest', font=F('Bold', 28), fill=(30, 30, 36))
            d.text((SX + 146, y + 88), ov['texto'], font=F('Regular', 28), fill=(60, 60, 70))

    def dedo(c, xy, a):
        if a <= 0: return
        d = ImageDraw.Draw(c, 'RGBA'); x, y = SX + xy[0] * esc, SY + xy[1] * esc
        d.ellipse((x - 44, y - 44, x + 44, y + 44), fill=(255, 255, 255, int(95 * a)), outline=(255, 255, 255, int(220 * a)), width=5)

    def cuadro(tp):
        """fotograma de la parte de pantallas en el instante tp (0..T_PANT)"""
        k = next((i for i, r in enumerate(tabla) if r[0] <= tp < r[1]), len(tabla) - 1)
        a, b, f, _ = tabla[k]
        c = base.copy(); im = img(f['img'])
        if f.get('zoom'):
            zx, zy, z = f['zoom']; zp = min(1, (tp - tabla[next(i for i, r in enumerate(tabla) if r[2].get('zoom'))][0]) / 0.5); z = 1 + (z - 1) * (1 - (1 - zp) ** 3)
            cw, ch = SCR_W / z, SCR_H / z; cx, cy = zx * esc, zy * esc
            x0 = min(max(0, cx - cw / 2), SCR_W - cw); y0 = min(max(0, cy - ch / 2), SCR_H - ch)
            big = Image.open(f'{cap}/{f["img"]}').convert('RGB'); kk = big.width / SCR_W
            im = big.crop((int(x0 * kk), int(y0 * kk), int((x0 + cw) * kk), int((y0 + ch) * kk))).resize((SCR_W, SCR_H), Image.LANCZOS)
            if f.get('tap'): f = dict(f, tap=[(f['tap'][0] * esc - x0) * z / esc, (f['tap'][1] * esc - y0) * z / esc])
        c.paste(im, (SX, SY), mask)
        if f.get('overlay'):
            ov = f['overlay']; p = (tp - a) / 0.25
            if ov['tipo'] == 'alert': overlay(c, ov, min(1, p) if tp < b - 0.15 else max(0, (b - tp) / 0.15))
            else: overlay(c, ov, p)
            if f.get('tap_overlay') and tp > b - 0.45: dedo(c, (195, 60), min(1, (tp - (b - 0.45)) / 0.15))
        if f.get('tap'):
            q = (tp - a) / max(.01, (b - a)); dedo(c, f['tap'], min(1, q * 3) * (1 - max(0, (q - .85) / .15)))
        d = ImageDraw.Draw(c)
        # etiqueta del paso
        lab = tabla[k][3]
        d.rounded_rectangle((90, 150, 90 + int(d.textlength(lab, font=F('Bold', 46))) + 60, 240), 45, fill=(26, 26, 36), outline=(46, 46, 68), width=2)
        d.text((120, 195), lab, font=F('Bold', 46), fill=GOLD, anchor='lm')
        # cronómetro
        s = int(tp); txt = f'{s // 60}:{s % 60:02d}'
        d.rounded_rectangle((W - 300, 150, W - 90, 240), 45, fill=(22, 22, 30), outline=GOLD, width=4)
        d.text((W - 195, 195), txt, font=F('ExtraBold', 54), fill=GOLD, anchor='mm')
        return c

    # ---------- intro y cierre con el motor ----------
    seg_fin = int(T_PANT)
    JS_INTRO = "window.extra=function(t){ const c=document.getElementById('cnt'); if(c) c.textContent=Math.round(1+246*cl((t-1.1)/1.0)); };"
    INTRO_HTML = f'''<div class="sc" data-a="0" data-b="1.0" style="align-items:center;text-align:center;background:#c0392b;left:-90px;right:-90px;top:-200px;bottom:-200px">
      <div data-in="0.0" data-fx="stamp" data-sfx="thud" style="font-size:300px;font-weight:900;color:#fff;letter-spacing:-8px">PARA.</div></div>
      <div class="sc" data-a="1.0" data-b="{INTRO}" style="align-items:center;text-align:center">
      <div data-in="1.0" data-fx="stamp" data-sfx="none" style="position:relative;font-size:200px">📧<div id="cnt" style="position:absolute;top:0;right:-120px;min-width:150px;height:150px;padding:0 24px;border-radius:80px;background:#e0574a;color:#fff;font-size:76px;font-weight:800;display:flex;align-items:center;justify-content:center">1</div></div>
      <h1 class="ww" style="font-size:92px;margin-top:50px">Si todavía descargas las facturas del correo <span>una a una…</span></h1>
      <div data-in="2.6" data-fx="up" data-sfx="whoosh" style="font-size:52px;color:#e8c87a;margin-top:30px;font-weight:700">mira esto 👇</div></div>'''
    OUTRO_HTML = f'''<div class="sc" data-a="0" data-b="2.4" style="align-items:center;text-align:center">
      <h1 data-in="0.05" data-fx="pop" data-sfx="thud" style="font-size:104px">Reenvía <span>y olvídate.</span></h1>
      <h1 data-in="0.6" data-fx="up" data-sfx="none" style="font-size:62px;margin-top:30px;color:#e0d8cc">La IA la lee y la guarda<br>en su trimestre.</h1></div>
      <div class="sc" data-a="2.4" data-b="99" style="align-items:center;text-align:center">
      <div data-in="2.5" data-fx="stamp" data-sfx="thud">{M.LOGO_BIG}</div>
      <h1 data-in="2.9" data-fx="pop" style="font-size:110px;margin-top:40px">trim<span>gest.es</span></h1>
      <div class="badge" data-in="3.4" data-fx="pop">Gratis y sin tarjeta</div></div>'''

    if revisar:
        for tt in revisar:
            cuadro(tt).save(f'{SCRATCH}/email_real_{tt}.jpg', quality=85)
        M.render(INTRO_HTML, '', INTRO, [0.3, 1.6, INTRO - .3], JS_INTRO); M.render(OUTRO_HTML, '', OUTRO, [1.5, 4.8])
        return
    tmp = destino[:-4]
    M.render(INTRO_HTML, '', INTRO, tmp + '_a.mp4', JS_INTRO); M.render(OUTRO_HTML, '', OUTRO, tmp + '_c.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', tmp + '_b.mp4'], stdin=subprocess.PIPE)
    for i in range(int(T_PANT * FPS)):
        ff.stdin.write(cuadro(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()
    # audio: música + efectos a lo largo de todo
    ev = [(0.0, 'thud'), (0.02, 'whoosh'), (1.0, 'pop')] + [(1.1 + i * 0.07, 'pop') for i in range(12)] + [(2.6, 'whoosh'), (INTRO - .12, 'whoosh')]
    for a, b, f, _ in tabla:
        s = f.get('sfx')
        if s == 'tic': ev.append((INTRO + a, 'pop'))
        elif s: ev.append((INTRO + a + (0.3 if f.get('tap') else 0), s))
        if f.get('tap_overlay'): ev.append((INTRO + b - .3, 'pop'))
    o = INTRO + T_PANT; ev += [(o - .12, 'whoosh'), (o + .05, 'thud'), (o + 2.4, 'whoosh'), (o + 2.5, 'thud')]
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
