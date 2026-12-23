"""Motor de reels animados de TrimGest (1080x1920, 30 fps) con música y efectos generados aquí (sin licencias).

Escenas: <div class="sc" data-a="inicio" data-b="fin"> ... </div>
Dentro, cualquier elemento con data-in="seg" aparece con data-fx = pop | left | right | up | drop | stamp | fly.
Titulares <h1 class="ww"> entran palabra a palabra.  data-sfx en un elemento = pop | ding | thud | send | chime | none
(por defecto: stamp->thud, el resto->pop). Cada cambio de escena lleva un whoosh.
Uso desde un script de reel:  from reel_motor import render;  render(ESCENAS, CSS_EXTRA, DUR, 'salida.mp4' | ['frames', 1.5, ...])
"""
import sys, subprocess, os, re, wave
import numpy as np
from playwright.sync_api import sync_playwright

_src = open('/home/claude/trimgest-instagram/plantilla/render.py').read()
LOGO = _src.split("LOGO = '''")[1].split("'''")[0]
LOGO_BIG = LOGO.replace('width="56" height="56"', 'width="200" height="200"')
FPS = 30
SR = 44100
SCRATCH = '/tmp/claude-0/-home-claude/13125a7b-29bb-5959-9bc2-709e7071baac/scratchpad'

CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#0f0f13;color:#f0ede8;font-family:'Inter',sans-serif;position:relative;overflow:hidden}
.grid{position:absolute;inset:0;background-image:linear-gradient(#ffffff08 1px,transparent 1px),linear-gradient(90deg,#ffffff08 1px,transparent 1px);background-size:60px 60px}
.glow{position:absolute;width:1100px;height:1100px;border-radius:50%;background:radial-gradient(circle,#e8c87a1f,transparent 65%);right:-420px;top:-420px}
.brand{position:absolute;top:150px;left:90px;display:flex;align-items:center;gap:18px;font-size:40px;font-weight:600}
.brand b{color:#e8c87a;font-weight:600}
.sc{position:absolute;left:90px;right:90px;top:0;bottom:200px;display:flex;flex-direction:column;justify-content:center;opacity:0}
h1{font-size:112px;line-height:1.04;font-weight:700;letter-spacing:-3.5px;margin-top:20px}
h1 .w{color:#f0ede8} h1 span:not(.w), h1 span:not(.w) .w{color:#e8c87a}
.w{display:inline-block;opacity:0}
.pov{font-size:64px;font-weight:700;color:#e8c87a;letter-spacing:-1px}
.emo{font-size:200px;margin-top:60px}
.badge{margin-top:60px;padding:26px 44px;border:3px solid #7ec47e;border-radius:70px;color:#7ec47e;font-size:40px;font-weight:600}
.row{display:flex;justify-content:space-between;align-items:center;padding:26px 0;border-bottom:2px solid #22223a;font-size:52px}
.row .k{color:#9a90b4} .row .v{font-weight:700;display:flex;align-items:center;gap:26px}
.ck{width:70px;height:70px;border-radius:18px;background:#7ec47e;color:#0f0f13;display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:700}
'''

JS = '''
const cl=(x)=>Math.max(0,Math.min(1,x));
const ease=(x)=>{x=cl(x);return 1-Math.pow(1-x,3)};
const back=(x)=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $$=(s,r=document)=>[...r.querySelectorAll(s)];
$$('.sc').forEach(sc=>{ const a=parseFloat(sc.dataset.a); let k=0;
  $$('h1.ww',sc).forEach(h=>{ const walk=(n)=>{ [...n.childNodes].forEach(c=>{
      if(c.nodeType===3){ const frag=document.createDocumentFragment();
        c.textContent.split(/(\\s+)/).forEach(p=>{ if(!p) return; if(/^\\s+$/.test(p)){frag.appendChild(document.createTextNode(p));return;}
          const s=document.createElement('span'); s.className='w'; s.textContent=p; s.dataset.in=(a+0.25+k*0.17).toFixed(2); s.dataset.fx='word'; s.dataset.sfx='none'; k++; frag.appendChild(s);});
        c.replaceWith(frag);
      } else walk(c); }); }; walk(h); }); });
function fx(el,t){ const a=parseFloat(el.dataset.in), f=el.dataset.fx||'pop'; if(f==='none') return; const p=ease((t-a)/0.4), b=back((t-a)/0.45);
  if(!('base' in el.dataset)) el.dataset.base = el.style.transform || ''; const base = el.dataset.base; let tr='';
  if(f==='word'){ tr=`translateY(${(1-p)*50}px)`; el.style.opacity=p; }
  else if(f==='left'){ tr=`translateX(${(1-p)*-160}px)`; el.style.opacity=p; }
  else if(f==='right'){ tr=`translateX(${(1-p)*160}px)`; el.style.opacity=p; }
  else if(f==='up'){ tr=`translateY(${(1-p)*160}px)`; el.style.opacity=p; }
  else if(f==='drop'){ tr=`translateY(${(1-b)*-500}px)`; el.style.opacity=cl((t-a)/0.15); }
  else if(f==='stamp'){ const s=t<a?0:b; tr=`scale(${0.2+0.8*s}) rotate(${(1-s)*-14}deg)`; el.style.opacity=cl((t-a)/0.12); }
  else if(f==='fly'){ const q=cl((t-a)/0.7); const e=q*q; tr=`translate(${e*900}px,${-e*700}px) rotate(${e*30}deg) scale(${1-0.5*e})`; el.style.opacity=t<a?1:1-cl((q-0.7)/0.3); }
  else { tr=`translateY(${(1-p)*40}px) scale(${0.94+0.06*p})`; el.style.opacity=p; }
  el.style.transform = tr + ' ' + base; }
window.set=function(t){
  $$('.sc').forEach(sc=>{ const a=parseFloat(sc.dataset.a), b=parseFloat(sc.dataset.b);
    const i=ease((t-a)/0.25), o=ease((b-t)/0.25); sc.style.opacity=Math.min(i,o);
    sc.style.transform=`translateY(${(1-i)*40}px) scale(${1-(1-o)*0.06})`;
    if(t>a-0.5 && t<b+0.5) $$('[data-in]',sc).forEach(el=>fx(el,t)); });
  if(window.extra) window.extra(t);
};
window.eventos=function(){ const ev=[];
  $$('.sc').forEach(sc=>{ const a=parseFloat(sc.dataset.a); if(a>0.05) ev.push([a-0.12,'whoosh']);
    $$('[data-in]',sc).forEach(el=>{ let s=el.dataset.sfx; if(!s) s=(el.dataset.fx==='stamp')?'thud':'pop'; if(s!=='none') ev.push([parseFloat(el.dataset.in),s]); }); });
  return ev; };
'''

def html(escenas, css_extra='', js_extra=''):
    return ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + CSS + css_extra + '</style></head><body>'
            '<div class="grid"></div><div class="glow"></div><div class="brand">' + LOGO + '<div>Trim<b>Gest</b></div></div>'
            + escenas + '<script>' + JS + js_extra + '</script></body></html>')

# ---------------- audio ----------------
def _env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def _sfx(kind):
    if kind == 'pop':
        n = int(0.09 * SR); t = np.arange(n) / SR
        f = 900 * np.exp(-t * 18) + 400
        return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.03)
    if kind == 'ding':
        n = int(0.7 * SR); t = np.arange(n) / SR
        return 0.22 * (np.sin(2*np.pi*1568*t) + 0.5*np.sin(2*np.pi*3136*t) + 0.25*np.sin(2*np.pi*4704*t)) * _env(n, 0.002, 0.18)
    if kind == 'chime':
        out = np.zeros(int(0.9 * SR))
        for k, f in enumerate([1046.5, 1318.5]):
            s = int(k * 0.12 * SR); n = len(out) - s; t = np.arange(n) / SR
            out[s:] += 0.2 * (np.sin(2*np.pi*f*t) + 0.4*np.sin(2*np.pi*2*f*t)) * _env(n, 0.002, 0.25)
        return out
    if kind == 'thud':
        n = int(0.35 * SR); t = np.arange(n) / SR
        f = 140 * np.exp(-t * 10) + 45
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.12)
        noise = np.random.default_rng(1).standard_normal(n) * _env(n, 0.001, 0.02) * 0.3
        return 0.7 * body + noise
    if kind == 'sparkle':
        out = np.zeros(int(1.0 * SR))
        for k, f in enumerate([1568, 2093, 2637, 3136]):
            st = int(k * 0.06 * SR); n = len(out) - st; t = np.arange(n) / SR
            out[st:] += 0.09 * np.sin(2*np.pi*f*t) * _env(n, 0.002, 0.2)
        return out
    if kind in ('whoosh', 'send'):
        dur = 0.45 if kind == 'whoosh' else 0.7
        n = int(dur * SR); t = np.arange(n) / SR
        noise = np.random.default_rng(2).standard_normal(n)
        # filtro paso banda que barre de grave a agudo
        out = np.zeros(n); y1 = y2 = 0.0
        fc = 300 + 5000 * (t / dur) ** 1.5
        for i in range(n):
            w = 2 * np.pi * fc[i] / SR; r = 0.97
            y = noise[i] * (1 - r) + 2 * r * np.cos(w) * y1 - r * r * y2
            y2, y1 = y1, y; out[i] = y
        win = np.sin(np.pi * t / dur) ** 2
        out = out / (np.abs(out).max() + 1e-9)
        return (0.28 if kind == 'whoosh' else 0.4) * out * win
    return np.zeros(1)

def _musica(dur, bpm=112):
    n = int(dur * SR); out = np.zeros(n); beat = 60 / bpm
    notas = {'C': 261.63, 'D': 293.66, 'E': 329.63, 'F': 349.23, 'G': 392.0, 'A': 440.0, 'B': 493.88}
    prog = [('C', ['C', 'E', 'G']), ('G', ['G', 'B', 'D']), ('A', ['A', 'C', 'E']), ('F', ['F', 'A', 'C'])]
    def add(sig, start):
        s = int(start * SR)
        if s >= n: return
        e = min(n, s + len(sig)); out[s:e] += sig[:e - s]
    rng = np.random.default_rng(3)
    nb = int(dur / beat) + 1
    for b in range(nb):
        t0 = b * beat
        # kick en cada tiempo
        m = int(0.25 * SR); tt = np.arange(m) / SR
        add(0.55 * np.sin(2*np.pi*np.cumsum(110*np.exp(-tt*25)+45)/SR) * _env(m, 0.001, 0.09), t0)
        # palmada en 2 y 4
        if b % 2 == 1:
            m = int(0.18 * SR); add(0.16 * rng.standard_normal(m) * _env(m, 0.001, 0.04), t0)
        # charles en corcheas
        for h in (0, 0.5):
            m = int(0.05 * SR); hh = rng.standard_normal(m); hh = np.diff(hh, prepend=0)
            add(0.05 * hh * _env(m, 0.001, 0.012), t0 + h * beat)
        # bajo: raíz del acorde, corcheas
        raiz, acorde = prog[(b // 4) % 4]
        for h in (0, 0.5):
            m = int(0.5 * beat * SR); tt = np.arange(m) / SR; f = notas[raiz] / 4
            sq = np.sign(np.sin(2*np.pi*f*tt)) * 0.5 + np.sin(2*np.pi*f*tt) * 0.5
            add(0.12 * sq * _env(m, 0.004, 0.12), t0 + h * beat)
        # acorde tipo "pluck" en cada tiempo (arpegio suave)
        for k, nn in enumerate(acorde):
            m = int(0.6 * SR); tt = np.arange(m) / SR; f = notas[nn] * (2 if k == 0 and b % 2 else 1)
            add(0.045 * (np.sin(2*np.pi*f*tt) + 0.3*np.sin(2*np.pi*2*f*tt)) * _env(m, 0.003, 0.22), t0 + k * beat / 3)
    # fundido de entrada y salida
    fi, fo = int(0.3 * SR), int(1.2 * SR)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    return out

def audio(dur, eventos, ruta, musica=None):
    mus = (musica or _musica)(dur) * 0.8
    fx = np.zeros_like(mus); cache = {}
    for t, k in eventos:
        if k not in cache: cache[k] = _sfx(k)
        s = int(max(0, t) * SR); sig = cache[k]; e = min(len(fx), s + len(sig))
        if s < len(fx): fx[s:e] += sig[:e - s]
    mix = mus + fx
    mix = mix / max(1.0, np.abs(mix).max() / 0.89)
    st = np.stack([mix, mix], 1)
    with wave.open(ruta, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())

# ---------------- render ----------------
def render(escenas, css_extra, dur, destino, js_extra='', musica=None):
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.set_content(html(escenas, css_extra, js_extra)); pg.wait_for_timeout(500)
        if isinstance(destino, list):
            for t in destino:
                pg.evaluate(f'set({t})'); pg.screenshot(path=f'{SCRATCH}/rm_{t}.jpg', type='jpeg', quality=85)
            b.close(); return
        wav = destino[:-4] + '.wav'
        audio(dur, pg.evaluate('eventos()'), wav, musica)
        tmp = destino[:-4] + '.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-i', wav, '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                               '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        for i in range(int(dur * FPS)):
            pg.evaluate(f'set({i / FPS})')
            ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); ok = ff.wait() == 0
        b.close(); os.remove(wav)
        if ok: os.replace(tmp, destino); print('ok', destino)
