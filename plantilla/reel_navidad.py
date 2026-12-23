"""Corto de Navidad 2026: «El papeleo, envuelto para regalo». Música: arreglo propio de Jingle Bells (melodía de 1857,
dominio público) con campanillas y cascabeles, generado aquí. Sin voz.
Uso: python3 reel_navidad.py frames 2 5 ...  |  python3 reel_navidad.py video salida.mp4"""
import sys
import numpy as np
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
import reel_motor as M

DUR = 26.0

# ---------- árbol con los cuadraditos del logo ----------
filas = [1, 2, 3, 4]
SZ, ST, TOP = 110, 140, 240
arbol = ''; k = 0; pts = []
for r, n in enumerate(filas):
    x0 = 450 - (n * ST - (ST - SZ)) / 2          # 450 = centro del ancho útil (1080 - 2*90) / 2
    for c in range(n):
        x = x0 + c * ST; y = TOP + r * ST
        lleno = (r + c) % 2 == 0
        arbol += f'<div class="{"sq f" if lleno else "sq"}" data-in="{11.4 + k * 0.17:.2f}" data-fx="stamp" data-sfx="pop" style="left:{x:.0f}px;top:{y}px"></div>'
        if not lleno: pts.append((x + SZ / 2 - 15, y + SZ / 2 - 15))
        if c > 0 and r >= 2: pts.append((x - (ST - SZ) / 2 - 15, y + SZ - 10))
        k += 1
arbol += f'<div class="trunk" data-in="13.0" data-fx="up" data-sfx="none" style="left:{450-55}px;top:{TOP + 4 * ST}px"></div>'
arbol += f'<div class="star" data-in="13.3" data-fx="stamp" data-sfx="sparkle" style="left:{450-70}px;top:{TOP - 150}px">⭐</div>'
luces = ''.join(f'<div class="lz" style="left:{x:.0f}px;top:{y:.0f}px"></div>' for x, y in pts)

# ---------- facturas que vuelan a la carpeta ----------
inicio = [(40, 60, -14), (520, 20, 10), (300, 160, -4), (620, 230, 16), (60, 300, 8), (420, 330, -12)]
facturas = ''.join(
    f'<div class="fac" id="f{i}" data-in="{4.1 + i * 0.42:.2f}" data-fx="none" data-sfx="ding" '
    f'data-x="{x}" data-y="{y}" data-r="{r}"><b>FACTURA</b><i></i><i></i><i style="width:50%"></i></div>'
    for i, (x, y, r) in enumerate(inicio))

CSS = '''
.snow{position:absolute;border-radius:50%;background:#fff}
.clock{position:relative;width:240px;height:240px;border-radius:50%;border:12px solid #e8c87a;margin-top:70px}
.clock .hh,.clock .mm{position:absolute;left:50%;bottom:50%;background:#f0ede8;border-radius:8px;transform-origin:50% 100%}
.clock .hh{width:16px;height:64px;margin-left:-8px;transform:rotate(240deg)}
.clock .mm{width:10px;height:92px;margin-left:-5px}
.clock .dot{position:absolute;left:50%;top:50%;width:28px;height:28px;margin:-14px;border-radius:50%;background:#e8c87a}
.sub{font-size:44px;color:#9a90b4;margin-top:24px;font-weight:500}
.stage{position:relative;height:900px;margin-top:40px}
.fac{position:absolute;width:300px;height:380px;background:#f3efe7;border-radius:18px;padding:30px;box-shadow:0 16px 40px #000a;color:#2a2a33}
.fac b{font-size:34px}
.fac i{display:block;height:16px;background:#d9d3c7;border-radius:8px;margin-top:24px}
.folder{position:absolute;left:215px;top:520px;width:470px;height:330px}
.folder .tab{position:absolute;left:0;top:0;width:190px;height:60px;background:#c9a95e;border-radius:18px 18px 0 0}
.folder .body{position:absolute;left:0;top:40px;right:0;bottom:0;background:linear-gradient(160deg,#f0d38c,#d4b064);border-radius:0 24px 24px 24px;display:flex;align-items:center;justify-content:center;box-shadow:0 30px 60px #000a}
.folder .body svg{opacity:.9}
.gift{position:relative;width:520px;height:440px;margin:70px auto 0}
.gift .box{position:absolute;left:30px;right:30px;top:120px;bottom:0;background:linear-gradient(160deg,#f0d38c,#d4b064);border-radius:20px}
.gift .lid{position:absolute;left:0;right:0;top:60px;height:100px;background:#e2c375;border-radius:20px;box-shadow:0 10px 30px #0006}
.gift .rv{position:absolute;left:225px;width:70px;top:60px;bottom:0;background:#c0392b}
.gift .rh{position:absolute;left:30px;right:30px;top:250px;height:60px;background:#c0392b}
.gift .bow{position:absolute;left:0;right:0;top:-60px;text-align:center;font-size:170px}
.tree{position:relative;height:900px}
.sq{position:absolute;width:110px;height:110px;border-radius:24px;border:9px solid #e8c87a}
.sq.f{background:#e8c87a}
.trunk{position:absolute;width:110px;height:90px;border-radius:12px;background:#7a5a2e}
.star{position:absolute;font-size:140px}
.lz{position:absolute;width:30px;height:30px;border-radius:50%;opacity:0}
.big{font-size:150px;text-align:center}
.center{align-items:center;text-align:center}
.sign{font-size:46px;font-weight:600;margin-top:40px;color:#e0d8cc}
'''

ESCENAS = f'''
<div id="snowbox"></div>

<div class="sc" data-a="0" data-b="3.0">
  <h1 class="ww">24 de diciembre. <span>20:00 h.</span></h1>
  <div class="clock" data-in="1.2" data-fx="stamp" data-sfx="pop"><div class="hh"></div><div class="mm" id="mm"></div><div class="dot"></div></div>
</div>

<div class="sc" data-a="3.0" data-b="7.4" style="justify-content:flex-start;padding-top:300px">
  <h1 class="ww" style="font-size:96px">El último papeleo <span>del año…</span></h1>
  <div class="stage">
    <div class="folder" data-in="3.4" data-fx="up" data-sfx="none"><div class="tab"></div><div class="body">{M.LOGO_BIG}</div></div>
    {facturas}
  </div>
</div>

<div class="sc center" data-a="7.4" data-b="11.1">
  <div class="gift" id="gift">
    <div class="box" data-in="7.5" data-fx="pop" data-sfx="none"></div>
    <div class="rv" data-in="8.0" data-fx="up" data-sfx="whoosh"></div>
    <div class="rh" data-in="8.2" data-fx="left" data-sfx="none"></div>
    <div class="lid" data-in="7.7" data-fx="drop" data-sfx="thud"></div>
    <div class="bow" data-in="8.6" data-fx="stamp" data-sfx="sparkle">🎀</div>
  </div>
  <h1 class="ww" style="margin-top:70px">…ya está <span>envuelto.</span></h1>
</div>

<div class="sc" data-a="11.1" data-b="16.4" style="justify-content:flex-start;padding-top:200px">
  <div class="tree">{arbol}{luces}</div>
  <h1 data-in="13.8" data-fx="pop" data-sfx="none" style="font-size:150px;text-align:center;margin-top:20px">Feliz <span>Navidad</span></h1>
</div>

<div class="sc" data-a="16.4" data-b="21.4">
  <h1 class="ww" style="font-size:92px">Gracias por estar al otro lado este año.</h1>
  <h1 data-in="18.6" data-fx="up" data-sfx="none" style="font-size:92px;margin-top:60px">Que en 2027 el trimestre no te robe <span>ni una noche.</span></h1>
</div>

<div class="sc center" data-a="21.4" data-b="99">
  <div data-in="21.5" data-fx="stamp" data-sfx="sparkle">{M.LOGO_BIG}</div>
  <h1 data-in="21.9" data-fx="pop" data-sfx="none" style="font-size:120px;margin-top:40px">trim<span>gest.es</span></h1>
  <div class="badge" data-in="22.5" data-fx="pop">Empieza el año gratis · 10 subidas por trimestre, sin tarjeta</div>
  <div class="sign" data-in="23.2" data-fx="pop" data-sfx="none">Feliz Navidad · Llorenç</div>
</div>
'''

JS = '''
(function(){ const box=document.getElementById('snowbox'); window.FL=[];
  let s=7; const r=()=>{ s=(s*16807)%2147483647; return s/2147483647; };
  for(let i=0;i<80;i++){ const d=document.createElement('div'); d.className='snow'; const z=0.4+r()*0.6;
    const o={el:d,x:r()*1080,y:r()*1920,v:40+90*z,sz:4+9*z,a:0.25+0.55*z,w:0.5+r(),ph:r()*6.28};
    d.style.width=d.style.height=o.sz+'px'; box.appendChild(d); FL.push(o);} })();
const LUZ=['#ff6b5e','#7ec47e','#fff3c4','#6fb6ff'];
window.extra=function(t){
  const sa=cl(t/1.5);
  FL.forEach(o=>{ const y=((o.y+t*o.v)%2000)-40, x=o.x+Math.sin(t*o.w+o.ph)*24;
    o.el.style.transform=`translate(${x}px,${y}px)`; o.el.style.opacity=o.a*sa; });
  const mm=document.getElementById('mm'); if(mm) mm.style.transform=`rotate(${t*140}deg)`;
  // facturas: de su sitio a la carpeta (centro 450,690 dentro de .stage)
  document.querySelectorAll('.fac').forEach(f=>{ const a=parseFloat(f.dataset.in), x0=+f.dataset.x, y0=+f.dataset.y, r0=+f.dataset.r;
    const app=ease((t-3.5-(a-4.1)*0.2)/0.4); const q=cl((t-a)/0.5); const e=q*q*(3-2*q);
    const x=x0+(300-x0)*e, y=y0+(560-y0)*e - Math.sin(Math.PI*q)*120;
    f.style.transform=`translate(${x}px,${y}px) rotate(${r0*(1-e)}deg) scale(${(0.9+0.1*app)*(1-0.55*e)})`;
    f.style.opacity = Math.min(app, 1-cl((q-0.8)/0.2)); });
  // regalo: pequeño bote
  const g=document.getElementById('gift'); if(g){ const k=Math.max(0,Math.sin((t-8.6)*9))*Math.exp(-(t-8.6)*3)*(t>8.6?1:0); g.style.transform=`translateY(${-k*30}px)`; }
  // luces del árbol
  document.querySelectorAll('.lz').forEach((l,i)=>{ const on=cl((t-13.5-i*0.12)/0.2); const tw=0.65+0.35*Math.sin(t*5+i*1.7);
    l.style.background=LUZ[i%4]; l.style.boxShadow=`0 0 26px 8px ${LUZ[i%4]}`; l.style.opacity=on*tw; });
};
'''

# ---------- música: Jingle Bells (estribillo), arreglo propio ----------
def musica(dur):
    SR = M.SR; bpm = 150; b = 60 / bpm; n = int(dur * SR); out = np.zeros(n)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    N = {'C': 72, 'D': 74, 'E': 76, 'F': 77, 'G': 79}
    mel = ('E1 E1 E2 E1 E1 E2 E1 G1 C1.5 D.5 E4 F1 F1 F1.5 F.5 F1 E1 E1 E.5 E.5 E1 D1 D1 E1 D2 G2 '
           'E1 E1 E2 E1 E1 E2 E1 G1 C1.5 D.5 E4 F1 F1 F1.5 F.5 F1 E1 E1 E.5 E.5 G1 G1 F1 D1 C4').split()
    acordes = ['C', 'C', 'C', 'C', 'F', 'C', 'D', 'G', 'C', 'C', 'C', 'C', 'F', 'C', 'G', 'C']
    ACC = {'C': [48, 55, 60, 64], 'F': [41, 48, 57, 60], 'D': [50, 57, 62, 66], 'G': [43, 50, 59, 62]}
    def add(sig, t0):
        s = int(t0 * SR)
        if s >= n: return
        e = min(n, s + len(sig)); out[s:e] += sig[:e - s]
    def env(m, a, d):
        tt = np.arange(m) / SR; return np.minimum(1, tt / a) * np.exp(-tt / d)
    def campana(f, durs, amp):
        m = int((durs + 0.8) * SR); tt = np.arange(m) / SR
        sig = np.sin(2*np.pi*f*tt) + 0.45*np.sin(2*np.pi*2.0*f*tt)*np.exp(-tt*6) + 0.25*np.sin(2*np.pi*3.01*f*tt)*np.exp(-tt*9)
        return amp * sig * env(m, 0.003, 0.35 + durs * 0.25)
    t0 = 0.6
    t = t0
    for tok in mel:
        nota, d = tok[0], float(tok[1:]); add(campana(hz(N[nota]), d * b, 0.16), t); t += d * b
    rng = np.random.default_rng(5)
    for bar, ch in enumerate(acordes):
        tb = t0 + bar * 4 * b
        raiz, quinta = ACC[ch][0], ACC[ch][1]
        for beat in range(4):
            tt0 = tb + beat * b
            # bajo oom-pah
            f = hz(raiz - 12 if beat % 2 == 0 else quinta - 12); m = int(0.9 * b * SR); tt = np.arange(m) / SR
            add(0.2 * np.sin(2*np.pi*f*tt) * env(m, 0.004, 0.18), tt0)
            # acorde en 2 y 4
            if beat % 2 == 1:
                for nn in ACC[ch][2:]:
                    m = int(0.8 * b * SR); tt = np.arange(m) / SR
                    add(0.05 * (np.sin(2*np.pi*hz(nn)*tt) + 0.3*np.sin(4*np.pi*hz(nn)*tt)) * env(m, 0.004, 0.15), tt0)
            # cascabeles en corcheas
            for h in (0, 0.5):
                m = int(0.12 * SR); nz = np.diff(rng.standard_normal(m), prepend=0); nz = np.diff(nz, prepend=0)
                add((0.05 if h == 0 else 0.03) * nz * env(m, 0.001, 0.03), tt0 + h * b)
    fi, fo = int(0.3 * SR), int(1.5 * SR)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    return out

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        M.render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS)
    else:
        M.render(ESCENAS, CSS, DUR, sys.argv[2], JS, musica)
