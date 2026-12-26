"""Reel «TRIMESTRE: La película» — parodia de tráiler de cine de acción. Música de tráiler propia (braams, timbales, subidas, tic-tac).
Uso: python3 reel_trailer.py frames 2 5 ...  |  python3 reel_trailer.py video salida.mp4"""
import sys
import numpy as np
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
import reel_motor as M

DUR = 27.0
BRAAMS = [0.15, 8.6, 15.2]
HITS = [4.4, 6.4, 10.6, 11.2, 11.8, 12.4]

CSS = '''
body{background:#000}
.grid,.glow,.brand{display:none}
.bar{position:absolute;left:0;right:0;height:250px;background:#000;z-index:20}
.grain{position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:15;pointer-events:none;mix-blend-mode:screen;opacity:.10}
.flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:14}
.leak{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,#e8a04a55,transparent 65%);z-index:2;opacity:0}
.tr{font-family:'Inter',sans-serif;font-weight:300;letter-spacing:10px;text-transform:uppercase;color:#e9e2d0;font-size:62px;text-align:center;line-height:1.35}
.tr b{font-weight:800;color:#fff}
.slam{font-size:118px;font-weight:900;letter-spacing:2px;color:#fff;text-align:center;line-height:.95}
.num{font-size:210px;font-weight:900;color:#e8c87a;text-align:center;letter-spacing:-4px;font-variant-numeric:tabular-nums}
.lab{font-size:48px;letter-spacing:12px;text-transform:uppercase;color:#cfc6b2;text-align:center;font-weight:600}
.titulo{font-size:158px;font-weight:900;letter-spacing:2px;text-align:center;background:linear-gradient(180deg,#fff6d8 0%,#e8c87a 45%,#8a6a2a 55%,#f3dc9a 100%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 40px #e8c87a55)}
.sub{font-size:52px;letter-spacing:22px;color:#e8c87a;text-align:center;font-weight:600;margin-top:10px}
.small{font-size:38px;letter-spacing:6px;color:#9a90b4;text-align:center;margin-top:40px;text-transform:uppercase}
.ticket{width:300px;height:420px;background:#f3efe7;border-radius:6px;padding:28px;transform:rotate(-8deg);box-shadow:0 30px 80px #000;margin:0 auto}
.ticket i{display:block;height:14px;background:#cfc8b8;border-radius:7px;margin-top:22px}
.phone{width:520px;height:760px;margin:40px auto 0;border-radius:56px;background:#111;border:10px solid #000;box-shadow:0 0 80px #e8c87a33;position:relative;overflow:hidden}
.phone .h{padding:40px 30px 0;color:#e8c87a;font-weight:800;font-size:40px}
.phone .row{margin:22px 26px 0;background:#1e1e28;border-radius:18px;padding:22px;color:#f0ede8;font-size:30px;display:flex;justify-content:space-between}
.phone .ok{color:#7ec47e;font-weight:800}
.cred{font-size:30px;letter-spacing:5px;color:#8c8470;text-align:center;line-height:1.7;text-transform:uppercase}
.center{align-items:center;text-align:center}
'''

ESCENAS = f'''
<div class="leak" id="leak" style="left:-300px;top:400px"></div>
<div class="sc center" data-a="0.3" data-b="2.5"><div class="tr" data-in="0.5" data-fx="pop" data-sfx="none">Este enero…</div></div>
<div class="sc center" data-a="2.5" data-b="4.4"><div class="tr" data-in="2.6" data-fx="pop" data-sfx="none">en un mundo donde<br>las facturas…</div></div>
<div class="sc center" data-a="4.4" data-b="6.4">
  <div class="ticket" data-in="4.4" data-fx="stamp" data-sfx="none"><i style="width:70%"></i><i></i><i style="width:55%"></i><i></i><i style="width:40%"></i><i style="width:80%"></i></div>
  <div class="tr" data-in="4.7" data-fx="pop" data-sfx="none" style="margin-top:60px">…se esconden<br>en la <b>guantera</b></div></div>
<div class="sc center" data-a="6.4" data-b="8.6"><div class="tr" data-in="6.5" data-fx="pop" data-sfx="none">un autónomo…</div></div>
<div class="sc center" data-a="8.6" data-b="10.6"><div class="slam" data-in="8.65" data-fx="stamp" data-sfx="none">TENDRÁ QUE<br>ENCONTRARLAS<br>TODAS</div></div>
<div class="sc center" data-a="10.6" data-b="11.2"><div class="num" id="n1">47</div><div class="lab">tickets arrugados</div></div>
<div class="sc center" data-a="11.2" data-b="11.8"><div class="num">12</div><div class="lab">correos sin abrir</div></div>
<div class="sc center" data-a="11.8" data-b="12.4"><div class="num">1</div><div class="lab">furgoneta llena</div></div>
<div class="sc center" data-a="12.4" data-b="13.4"><div class="num">1</div><div class="lab">gestoría esperando</div></div>
<div class="sc center" data-a="13.6" data-b="15.1"><div class="tr" data-in="13.7" data-fx="pop" data-sfx="none">antes de que<br>acabe el plazo.</div></div>
<div class="sc center" data-a="15.2" data-b="18.4">
  <div class="titulo" data-in="15.25" data-fx="stamp" data-sfx="none">TRIMESTRE</div>
  <div class="sub" data-in="15.8" data-fx="pop" data-sfx="none">LA PELÍCULA</div>
  <div class="small" data-in="16.8" data-fx="pop" data-sfx="none">Basada en hechos reales</div>
  <div class="small" data-in="17.6" data-fx="pop" data-sfx="pop" style="margin-top:10px;color:#e8c87a">(los tuyos)</div></div>
<div class="sc center" data-a="18.6" data-b="23.0">
  <div class="tr" data-in="18.7" data-fx="pop" data-sfx="whoosh">Final alternativo:</div>
  <div class="phone" data-in="19.3" data-fx="up" data-sfx="none"><div class="h">Trim<span style="color:#fff">Gest</span></div>
    <div class="row" data-in="20.0" data-fx="left" data-sfx="ding"><span>Ticket gasoil</span><span class="ok">✓</span></div>
    <div class="row" data-in="20.4" data-fx="left" data-sfx="ding"><span>Factura material</span><span class="ok">✓</span></div>
    <div class="row" data-in="20.8" data-fx="left" data-sfx="ding"><span>Factura del email</span><span class="ok">✓</span></div>
    <div class="row" data-in="21.4" data-fx="pop" data-sfx="chime" style="background:#7ec47e;color:#0f0f13;justify-content:center;font-weight:800">Trimestre listo para la gestoría</div></div></div>
<div class="sc center" data-a="23.0" data-b="99">
  <div data-in="23.1" data-fx="stamp" data-sfx="thud">{M.LOGO_BIG}</div>
  <div class="titulo" data-in="23.5" data-fx="pop" data-sfx="none" style="font-size:120px;margin-top:30px">trimgest.es</div>
  <div class="lab" data-in="24.0" data-fx="pop" data-sfx="none" style="margin-top:20px">Ya disponible · Gratis</div>
  <div class="cred" data-in="24.8" data-fx="pop" data-sfx="none" style="margin-top:50px">No recomendada para<br>gestorías con prisa</div></div>
<div class="flash" id="flash"></div>
<canvas class="grain" id="grain" width="270" height="480"></canvas>
<div class="bar" style="top:0"></div><div class="bar" style="bottom:0"></div>
'''

JS = f'''
const HITS={HITS + BRAAMS};
window.extra=function(t){{
  // destello blanco en cada golpe
  let f=0; for(const h of HITS){{ if(t>=h&&t<h+.25) f=Math.max(f,1-(t-h)/.25); }} document.getElementById('flash').style.opacity=f*.55;
  // grano de película (azar fijo por fotograma)
  const c=document.getElementById('grain'), g=c.getContext('2d'), im=g.createImageData(270,480); let s=Math.floor(t*30)*9301+49297;
  for(let i=0;i<im.data.length;i+=4){{ s=(s*1103515245+12345)&0x7fffffff; const v=(s>>16)&255; im.data[i]=im.data[i+1]=im.data[i+2]=v; im.data[i+3]=255; }}
  g.putImageData(im,0,0);
  const L=document.getElementById('leak'); L.style.opacity=0.6+0.4*Math.sin(t*0.9); L.style.transform=`translate(${{Math.sin(t*.4)*400}}px,${{Math.cos(t*.3)*300}}px)`;
  // temblor de cámara en los golpes
  document.querySelectorAll('.sc').forEach(sc=>{{ if(f>0) sc.style.translate=`${{Math.sin(t*90)*12*f}}px ${{Math.cos(t*80)*12*f}}px`; else sc.style.translate='0 0'; }});
}};
'''

def musica(dur):
    SR = M.SR; n = int(dur * SR); out = np.zeros(n)
    def add(sig, t0):
        s = int(t0 * SR)
        if 0 <= s < n: e = min(n, s + len(sig)); out[s:e] += sig[:e - s]
    def env(m, a, d): tt = np.arange(m) / SR; return np.minimum(1, tt / a) * np.exp(-tt / d)
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def braam(t0, nota=33, d=3.2, amp=.5):
        m = int(d * SR); tt = np.arange(m) / SR; f = hz(nota)
        sig = sum(np.sign(np.sin(2*np.pi*f*k*tt + k)) / k for k in (1, 2, 3)) + 0.6*np.sin(2*np.pi*f/2*tt)
        sig = np.tanh(sig * 1.6) * env(m, .04, d * .45)
        add(amp * sig, t0)
    def timbal(t0, amp=.6):
        m = int(.9 * SR); tt = np.arange(m) / SR; f = 70 * np.exp(-tt * 3) + 45
        add(amp * np.sin(2*np.pi*np.cumsum(f)/SR) * env(m, .002, .25) + 0.15*np.random.default_rng(int(t0*10)).standard_normal(m)*env(m, .001, .03), t0)
    def subida(t0, t1, amp=.18):
        m = int((t1 - t0) * SR); tt = np.linspace(0, 1, m); f = 200 + 2400 * tt**2
        sig = np.sin(2*np.pi*np.cumsum(f)/SR) * 0.5 + np.random.default_rng(3).standard_normal(m) * 0.5 * tt
        add(amp * sig * tt**1.5, t0)
    # pad grave de fondo
    m = int(14.8 * SR); tt = np.arange(m) / SR
    add(0.07 * (np.sin(2*np.pi*hz(33)*tt) + 0.5*np.sin(2*np.pi*hz(40)*tt)) * np.minimum(1, tt / 2), 0.2)
    for b in BRAAMS: braam(b)
    for h in HITS: timbal(h)
    for k in range(10): add(0.12 * np.sin(2*np.pi*2400*np.arange(int(.03*SR))/SR) * env(int(.03*SR), .001, .008), 13.6 + k * 0.16)   # tic-tac
    subida(12.6, 15.15); subida(6.6, 8.55, .12)
    # final alternativo: música alegre en mayor
    tema = [72, 76, 79, 84, 79, 76, 77, 81, 84, 81, 79, 76]
    for i, nt in enumerate(tema):
        t0 = 18.8 + i * .34; mm = int(.5 * SR); tt = np.arange(mm) / SR
        add(0.12 * (np.sin(2*np.pi*hz(nt)*tt) + .3*np.sin(4*np.pi*hz(nt)*tt)) * env(mm, .003, .25), t0)
        if i % 2 == 0: add(0.35 * np.sin(2*np.pi*np.cumsum(110*np.exp(-np.arange(int(.2*SR))/SR*25)+46)/SR) * env(int(.2*SR), .001, .08), t0)
    braam(23.1, 45, 3.5, .35)
    fo = int(1.5 * SR); out[-fo:] *= np.linspace(1, 0, fo)
    return out

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        M.render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS)
    else:
        M.render(ESCENAS, CSS, DUR, sys.argv[2], JS, musica)
