"""Reel v2: «¿Me pasas la factura del gasoil de marzo?» → caos → truco de 3 pasos → encontrada en 3 s. Música y efectos, sin voz.
Uso: python3 reel_ordenar2.py frames 2 5 ...  |  python3 reel_ordenar2.py video salida.mp4"""
import sys
sys.path.insert(0, '/home/claude/trimgest-instagram/plantilla')
from reel_motor import render, LOGO_BIG

DUR = 19.0

CAOS = ['IMG_4032.jpg', 'escaneo_final_FINAL.pdf', 'factura??.pdf', 'Nueva carpeta (7)', 'WhatsApp Image 2027…', 'doc_scan_003.pdf',
        'ticket.jpg', 'Descargas', 'sin título.pdf', 'factura (2).pdf', 'copia de copia.pdf', 'IMG_4033.jpg']
chips = ''.join(f'<div class="chaos" id="c{i}">{n}</div>' for i, n in enumerate(CAOS))

CSS = '''
.chat{background:#1d2a24;border-radius:34px 34px 34px 8px;padding:34px 40px;max-width:860px;box-shadow:0 20px 50px #000a}
.chat .h{color:#7ec47e;font-size:40px;font-weight:700}
.chat .m{color:#f0ede8;font-size:68px;font-weight:600;margin-top:10px;line-height:1.2}
.tu{font-size:130px;font-weight:800;margin-top:90px}
.chaos{position:absolute;padding:20px 28px;border-radius:18px;background:#1b1b26;border:2px solid #34344a;color:#d8d2e6;font-size:44px;font-weight:600;white-space:nowrap;opacity:0}
.timer{position:absolute;left:0;right:0;top:400px;text-align:center;font-size:190px;font-weight:800;color:#e0574a;font-variant-numeric:tabular-nums;letter-spacing:-3px}
.stamp{align-self:center;margin-top:50px;border:10px solid #7ec47e;color:#7ec47e;font-size:120px;font-weight:800;padding:20px 50px;border-radius:26px;white-space:nowrap}
.tree{margin-top:60px;font-size:70px;line-height:1.5;font-weight:600}
.tree .s1{padding-left:80px;color:#e0d8cc;font-weight:500}
.tree .s2{padding-left:160px;color:#9a90b4;font-weight:500;font-size:60px}
.fn{margin-top:60px;background:#16161e;border:3px solid #7ec47e;border-radius:24px;padding:40px 34px;font-size:50px;font-weight:700;color:#7ec47e;min-height:122px}
.old{margin-top:50px;font-size:54px;color:#9a90b4}
.old div{margin:14px 0}
.old s{color:#e0574a}
.search{margin-top:70px;background:#f3efe7;border-radius:70px;padding:36px 50px;font-size:64px;color:#2a2a33;font-weight:600;display:flex;gap:24px;align-items:center}
.hit{margin-top:40px;background:#16161e;border:3px solid #e8c87a;border-radius:24px;padding:36px 34px;font-size:50px;font-weight:700;color:#e8c87a}
.t3{margin-top:70px;font-size:180px;font-weight:800;color:#7ec47e;text-align:center}
.cta{align-items:center;text-align:center}
.sc .pov{font-size:60px}
'''

ESCENAS = f'''
<div class="sc" data-a="0" data-b="2.6">
  <div class="chat" data-in="0.05" data-fx="pop" data-sfx="chime"><div class="h">Tu gestoría</div><div class="m">¿Me pasas la factura del gasoil de marzo?</div></div>
  <div class="tu" data-in="1.2" data-fx="stamp" data-sfx="thud">Tú: 😰</div>
</div>

<div class="sc" data-a="2.6" data-b="5.4" style="justify-content:flex-start">
  {chips}
  <div class="timer" id="timer">00:00</div>
  <h1 style="position:absolute;left:0;right:0;top:1420px;text-align:center;font-size:96px" data-in="3.0" data-fx="pop" data-sfx="none">23 minutos <span>buscando…</span></h1>
</div>

<div class="sc" data-a="5.4" data-b="7.0" style="align-items:center;text-align:center">
  <h1 data-in="5.45" data-fx="pop" data-sfx="whoosh" style="font-size:120px">Con este truco:</h1>
  <div class="stamp" data-in="5.9" data-fx="stamp">3 SEGUNDOS</div>
</div>

<div class="sc" data-a="7.0" data-b="9.9">
  <div class="pov" data-in="7.05" data-fx="pop" data-sfx="none">1 · Una carpeta por trimestre</div>
  <div class="tree">
    <div data-in="7.4" data-fx="left">📁 <span style="color:#e8c87a">2027</span></div>
    <div class="s1" data-in="7.7" data-fx="left">📁 1T · ene–mar</div>
    <div class="s2" data-in="8.0" data-fx="left">📤 Emitidas</div>
    <div class="s2" data-in="8.3" data-fx="left">📥 Recibidas</div>
    <div class="s1" data-in="8.6" data-fx="left">📁 2T · 3T · 4T</div>
  </div>
</div>

<div class="sc" data-a="9.9" data-b="13.0">
  <div class="pov" data-in="9.95" data-fx="pop" data-sfx="none">2 · El mismo nombre siempre</div>
  <div class="fn" data-in="10.2" data-fx="pop" data-sfx="none"><span id="fn"></span></div>
  <div class="old">
    <div data-in="11.6" data-fx="left" data-sfx="pop"><s>IMG_4032.jpg</s></div>
    <div data-in="11.9" data-fx="left" data-sfx="pop"><s>escaneo_final_FINAL.pdf</s></div>
    <div data-in="12.2" data-fx="left" data-sfx="pop"><s>factura??.pdf</s></div>
  </div>
</div>

<div class="sc" data-a="13.0" data-b="15.9">
  <div class="pov" data-in="13.05" data-fx="pop" data-sfx="none">3 · Y la encuentras así</div>
  <div class="search" data-in="13.3" data-fx="pop" data-sfx="none">🔍 <span id="q"></span></div>
  <div class="hit" data-in="14.4" data-fx="up" data-sfx="ding">📄 2027-03-12_Gasoil_74,10.pdf</div>
  <div class="t3" data-in="14.8" data-fx="stamp" data-sfx="thud">⏱ 3 s</div>
</div>

<div class="sc cta" data-a="15.9" data-b="99">
  <h1 data-in="16.0" data-fx="pop" data-sfx="whoosh" style="font-size:80px">¿Ni eso te apetece?</h1>
  <h1 data-in="16.6" data-fx="up" data-sfx="none" style="font-size:64px;margin-top:30px;color:#e0d8cc">En TrimGest subes el PDF<br>y se ordena <span>solo.</span></h1>
  <div data-in="17.3" data-fx="stamp" data-sfx="thud" style="margin-top:50px">{LOGO_BIG}</div>
  <div class="badge" data-in="17.8" data-fx="pop">Guárdalo 📌 · trimgest.es</div>
</div>
'''

JS = '''
const CH=[...document.querySelectorAll('.chaos')];
window.extra=function(t){
  // caos: nombres de archivo dando vueltas
  CH.forEach((c,i)=>{ const a=2.7+i*0.12, p=cl((t-a)/0.3); const r=(k)=>{const s=Math.sin(i*91.7+k*17.3)*43758.5;return s-Math.floor(s)};
    const x=r(1)*560+Math.sin(t*(1.6+r(2))+i)*60, y=700+r(3)*640+Math.cos(t*(1.3+r(4))+i)*50;
    c.style.transform=`translate(${x}px,${y}px) rotate(${(r(5)-.5)*24+Math.sin(t*3+i)*6}deg) scale(${0.7+0.3*p})`; c.style.opacity=p; });
  // cronómetro que se dispara
  const tm=document.getElementById('timer'); if(tm){ const s=Math.round(1427*cl((t-2.8)/2.3)); tm.textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');
    tm.style.transform=`scale(${1+0.04*Math.sin(t*30)*cl((t-2.8)/2.3)})`; }
  const f='2027-03-12_Gasoil_74,10.pdf', k=Math.floor(f.length*cl((t-10.4)/1.1)); const fe=document.getElementById('fn'); if(fe) fe.textContent=f.slice(0,k);
  const q='gasoil', kq=Math.floor(q.length*cl((t-13.6)/0.6)); const qe=document.getElementById('q'); if(qe) qe.textContent=q.slice(0,kq)||'Buscar';
};
'''

# tics de tecleo y de reloj
TICS = ''.join(f'<span data-in="{10.4 + i*0.14:.2f}" data-fx="none" data-sfx="pop"></span>' for i in range(8)) + \
       ''.join(f'<span data-in="{13.6 + i*0.1:.2f}" data-fx="none" data-sfx="pop"></span>' for i in range(6))
RELOJ = ''.join(f'<span data-in="{2.8 + i*0.115:.2f}" data-fx="none" data-sfx="pop"></span>' for i in range(20))
ESCENAS = ESCENAS.replace('<div class="timer"', RELOJ + '<div class="timer"', 1).replace('<div class="old">', TICS + '<div class="old">', 1)

if __name__ == '__main__':
    if sys.argv[1] == 'frames':
        render(ESCENAS, CSS, DUR, [float(x) for x in sys.argv[2:]], JS)
    else:
        render(ESCENAS, CSS, DUR, sys.argv[2], JS)
