"""Renderiza escena.html (three.js) fotograma a fotograma.
  python3 render.py frames 1.5 8 12 ...        -> m3d_XX.jpg en el scratchpad (para revisar)
  python3 render.py video salida.mp4 [ancho]   -> vídeo sin sonido (ancho interno de render, 720 por defecto; sale a 1080x1920)
  python3 render.py tramo a z salida.mp4 ancho  (uso interno: dos procesos en paralelo)
Necesita three en node_modules (npm i three@0.170.0) junto a escena.html."""
import sys, os, base64, subprocess, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
AQUI = os.path.dirname(os.path.abspath(__file__)); FPS = 30
SCRATCH = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'

def servidor():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=AQUI); h.log_message = lambda *a: None
    s = socketserver.TCPServer(('127.0.0.1', 0), h); threading.Thread(target=s.serve_forever, daemon=True).start(); return s

def abrir(p, ancho):
    srv = servidor(); b = p.chromium.launch(args=['--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/escena.html?w={ancho}'); pg.wait_for_function('window.LISTO !== undefined', timeout=60000)
    pg.evaluate('window.LISTO')
    if errs: raise SystemExit(errs)
    return b, pg, srv

def frame(pg, t): return base64.b64decode(pg.evaluate(f"(set({t}), document.getElementById('out').toDataURL('image/jpeg', .93))").split(',')[1])

def tramo(a, z, out, ancho):
    with sync_playwright() as p:
        b, pg, srv = abrir(p, ancho)
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out + '.tmp.mp4'], stdin=subprocess.PIPE)
        for i in range(a, z): ff.stdin.write(frame(pg, i / FPS))
        ff.stdin.close(); assert ff.wait() == 0; b.close(); srv.shutdown(); os.replace(out + '.tmp.mp4', out)

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'frames':
        with sync_playwright() as p:
            b, pg, srv = abrir(p, 720)
            for t in sys.argv[2:]: open(f'{SCRATCH}/m3d_{float(t):05.2f}.jpg', 'wb').write(frame(pg, float(t)))
            b.close(); srv.shutdown()
    elif m == 'tramo': tramo(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]))
    elif m == 'video':
        out = os.path.abspath(sys.argv[2]); ancho = int(sys.argv[3]) if len(sys.argv) > 3 else 720; d = os.path.dirname(out)
        tot = 27 * FPS; h = tot // 2; partes = [f'{d}/_m0.mp4', f'{d}/_m1.mp4']
        ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), 'tramo', str(a), str(z), f, str(ancho)]) for (a, z), f in zip([(0, h), (h, tot)], partes)]
        assert all(p.wait() == 0 for p in ps)
        open(f'{d}/_ml.txt', 'w').write(''.join(f"file '{os.path.basename(f)}'\n" for f in partes))
        subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/_ml.txt', '-c', 'copy', out])
        for f in partes + [f'{d}/_ml.txt']: os.remove(f)
        print('ok', out)
