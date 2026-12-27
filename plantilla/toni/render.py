"""Renderiza un capítulo de Toni (capitulos/NOMBRE.js y, si existe, capitulos/NOMBRE_audio.py con audio(path)).
  python3 render.py NOMBRE frames 2 5.5 ...   -> NOMBRE_02.00.jpg ... en el directorio actual (para revisar antes)
  python3 render.py NOMBRE video salida.mp4   -> 1080x1920, 30 fps, H.264 + AAC (en dos procesos)
  python3 render.py NOMBRE audio salida.wav"""
import sys, os, base64, subprocess, importlib
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); FPS = 30
sys.path[:0] = [AQUI, os.path.join(AQUI, 'capitulos')]
def pantallas(cap):
    """Si existe capitulos/NOMBRE_pantallas/, sus JPG/PNG quedan en window.PANT['archivo'] (Image ya cargada)."""
    d = os.path.join(AQUI, 'capitulos', cap + '_pantallas')
    if not os.path.isdir(d): return ''
    fs = sorted(f for f in os.listdir(d) if f.lower().endswith(('.jpg', '.jpeg', '.png')))
    datos = {f: 'data:image/' + ('png' if f.lower().endswith('png') else 'jpeg') + ';base64,' + base64.b64encode(open(os.path.join(d, f), 'rb').read()).decode() for f in fs}
    import json as _j
    return 'window.PANT={};window.LISTO=Promise.all(Object.entries(' + _j.dumps(datos) + ').map(([k,v])=>new Promise(r=>{const i=new Image();i.onload=()=>{window.PANT[k]=i;r()};i.src=v})));\n'
def pagina(cap):
    js = pantallas(cap) + '\n'.join(open(os.path.join(AQUI, f), encoding='utf-8').read() for f in ('motor.js', 'escenarios.js', 'toni.js', f'capitulos/{cap}.js'))
    return '<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0;background:#000}canvas{display:block}</style><canvas id="c" width="1080" height="1920"></canvas><script>' + js + '</script>'
def abrir(p, cap):
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.set_content(pagina(cap))
    pg.evaluate("Promise.all(['600 40px Poppins','700 40px Poppins','500 40px Inter','600 40px Inter','700 40px Inter'].map(f=>document.fonts.load(f)))")
    pg.evaluate("window.LISTO || null")
    if errs: raise SystemExit(errs)
    return b, pg
def frame(pg, t): return base64.b64decode(pg.evaluate(f"draw({t}),c.toDataURL('image/jpeg',.94)").split(',')[1])
def tramo(cap, a, z, out):
    with sync_playwright() as p:
        b, pg = abrir(p, cap); tmp = out + '.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18',tmp], stdin=subprocess.PIPE)
        for i in range(a, z): ff.stdin.write(frame(pg, i / FPS))
        ff.stdin.close(); assert ff.wait() == 0; b.close(); os.replace(tmp, out)
def tiene_audio(cap): return os.path.exists(os.path.join(AQUI, 'capitulos', cap + '_audio.py'))
def main():
    cap, m = sys.argv[1:3]
    if m == 'frames':
        with sync_playwright() as p:
            b, pg = abrir(p, cap)
            for t in sys.argv[3:]: open(f'{cap}_{float(t):05.2f}.jpg', 'wb').write(frame(pg, float(t)))
            b.close()
    elif m == 'audio': importlib.import_module(cap + '_audio').audio(sys.argv[3])
    elif m == 'tramo': tramo(cap, int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif m == 'video':
        out = os.path.abspath(sys.argv[3]); d = os.path.dirname(out)
        with sync_playwright() as p: b, pg = abrir(p, cap); dur = pg.evaluate('window.DUR'); b.close()
        tot = round(dur * FPS); h = tot // 2; tmp = [f'{d}/_p0.mp4', f'{d}/_p1.mp4', f'{d}/_a.wav', f'{d}/_l.txt']
        ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), cap, 'tramo', str(a), str(z), f]) for (a, z), f in zip([(0, h), (h, tot)], tmp)]
        assert all(p.wait() == 0 for p in ps)
        open(tmp[3], 'w').write("file '_p0.mp4'\nfile '_p1.mp4'\n"); son = []
        if tiene_audio(cap): importlib.import_module(cap + '_audio').audio(tmp[2]); son = ['-i', tmp[2]]
        else: son = ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo']
        subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',tmp[3],*son,'-c:v','copy','-c:a','aac','-b:a','192k','-t',str(dur),'-movflags','+faststart',out])
        [os.remove(f) for f in tmp if os.path.exists(f)]; print('ok', out)
if __name__ == '__main__': main()
